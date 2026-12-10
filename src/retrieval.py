import re,math
from collections import Counter

def tokens(text):
    return re.findall(r'[a-z]+|\d+(?:\.\d+)?',text.lower())

def retrieve(blocks,claim,k=10):
    # BM25 across the full paper. Attach captions for ranking tables only.
    docs=[]
    for i,b in enumerate(blocks):
        text=b.get('section','')+' '+b['text']
        if b['kind']=='table' and i+1<len(blocks) and blocks[i+1]['kind']=='caption':
            text+=' '+blocks[i+1]['text']
        docs.append(Counter(tokens(text)))
    freq=Counter(t for d in docs for t in d)
    n=len(docs)
    avg=sum(sum(d.values()) for d in docs)/n or 1
    query=sorted(set(tokens(claim)))
    def score(d):
        norm=1.2*(0.25+0.75*sum(d.values())/avg)
        return sum(math.log((n+1)/(freq[t]+0.5))*d[t]*2.2/(d[t]+norm) for t in query if t in d)
    ranked=sorted(range(n),key=lambda i:-score(docs[i]))
    selected=[]
    for i in ranked:
        group=[i]
        if blocks[i]['kind']=='table' and i+1<n and blocks[i+1]['kind']=='caption':
            group.append(i+1)
        if blocks[i]['kind']=='caption' and i and blocks[i-1]['kind']=='table':
            group.insert(0,i-1)
        for j in group:
            if j not in selected:
                selected.append(j)
        if len(selected)>=k: break
    return [blocks[j] for j in selected[:k]]

def expand(blocks,initial):
    # Resolve cross-references from retrieved paragraphs to tables in the paper.
    labels=set()
    for b in initial:
        labels.update(re.findall(r'Table \d+',b['text']))
    expanded=list(initial)
    for i,b in enumerate(blocks):
        if b.get('label') in labels and b not in expanded:
            expanded.append(b)
            if i+1<len(blocks) and blocks[i+1]['kind']=='caption' and blocks[i+1] not in expanded:
                expanded.append(blocks[i+1])
    return expanded
