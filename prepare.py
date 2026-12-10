from pathlib import Path
import pymupdf as fitz
import json, re, jsonschema

sources=[
 ('P49','SCORE: Systematic COnsistency and Robustness Evaluation for Large Language Models','Grigor Nalbandyan, Rima Shahbazyan, Evelina Bakhturina','2025.naacl-industry.39',15),
 ('P50','Flaw or Artifact? Rethinking Prompt Sensitivity in Evaluating LLMs','Andong Hua, Kenan Tang, Chenhe Gu, Jindong Gu, Eric Wong, Yao Qin','2025.emnlp-main.1006',11)]
# Regions of all tables in these two conference editions: page, column, y start/end.
regions={'P49':[(8,0,340,445),(8,1,65,295),(8,1,470,610),(9,1,100,530),(10,0,97,395),(10,1,100,530),(11,0,100,530),(12,0,110,710),(13,0,90,679),(14,0,90,690)],
         'P50':[(3,1,480,570),(5,0,70,184),(5,1,107,210),(11,0,70,170),(11,0,278,345)]}
sections={'P49':['Abstract','Introduction','Benchmark','Benchmark / Results','Results','Results / Conclusion','Limitations / References','References / A','B / C','D / E','F','G.1','G.2','G.3','H'],
          'P50':['Abstract','Introduction / Method','Method / Results','Results','Results / Discussion','Limitations / References','References','A','A','B / C / D','D / E']}
def encode(obj):
    return json.dumps(obj,ensure_ascii=False)
def validate(kind,obj):
    jsonschema.validate(obj,json.loads(Path('schemas',kind+'.schema.json').read_text()))
def extract(pid,title,n):
    doc=fitz.open('pdf/'+pid+'.pdf')
    assert len(doc)==n
    blocks=[]
    for page in doc:
        p=page.number+1
        section=sections[pid][p-1]
        for x,y,r,b,raw,*_ in page.get_text('blocks'):
            t=raw.strip()
            if not t or (y>779 and t.isdigit()): continue
            label=None
            for i,(pn,col,start,end) in enumerate(regions[pid],1):
                if p==pn and (x>295)==col and start<=y<end:
                    label=f'Table {i}'
                    break
            if label:
                if blocks and blocks[-1].get('label')==label:
                    blocks[-1]['text']+='\n'+t
                    continue
                kind='table'
                t=label+'\n'+t
            elif re.match(r'(Figure|Table) \d+:',t):
                kind='caption'
            elif re.match(r'^(?:[1-9A-H](?:\.\d+)*\n[A-Z]|Abstract$|References$|Limitations$)',t) and len(t)<100:
                section=' '.join(t.split())
                kind='heading'
            elif (pid,p) in [('P49',3),('P49',5),('P49',6),('P49',15),('P50',4)] and len(t)<35 and kind_if_axis(t):
                kind='other'
            else:
                kind='text'
                t=' '.join(re.sub(r'(?<=[a-z])-\n(?=[a-z])','',t).split())
            row=dict(bid=f'b{len(blocks)+1:03}',kind=kind,page=p,section=section,text=t)
            if label: row['label']=label
            blocks.append(row)
    assert {i['page'] for i in blocks}==set(range(1,n+1))
    assert [i['label'] for i in blocks if 'label' in i]==[f'Table {j+1}' for j in range(len(regions[pid]))]
    paper=dict(paper_id=pid,title=title,blocks=blocks)
    validate('paper',paper)
    return paper
def kind_if_axis(t):
    return bool(re.fullmatch(r'[\d. %\n]+',t))
def save(name,rows):
    Path('data/submission',name+'.jsonl').write_text(''.join(encode(i)+'\n' for i in rows),encoding='utf8')
papers={}
meta=[]
inputs=[]
for pid,title,authors,slug,n in sources:
    paper=extract(pid,title,n)
    papers[pid]=paper
    path=f'data/papers/{pid}.json'
    Path(path).write_text(json.dumps(paper,indent=2,ensure_ascii=False),encoding='utf8')
    meta.append(dict(paper_id=pid,title=title,authors=authors.split(', '),year=2025,source='https://aclanthology.org/'+slug+'/',version='ACL Anthology conference PDF',doi='10.18653/v1/'+slug))
    print(pid,len(paper['blocks']))
    lines=Path(pid+'.txt').read_text(encoding='utf8').strip().splitlines()
    assert len(lines)==6
    for j,line in enumerate(lines,1):
        loc,typ,t=line.split('|')
        obj=dict(instance_id=f'{pid}_{j:02}',paper_id=pid,article_path=path,claim=dict(text=t,claim_type=typ,source_location=loc))
        validate('claim_input',obj)
        inputs.append(obj)
save('inputs',inputs)
save('paper_sources',meta)
if Path('form.template').exists():
    Path('START.html').write_text(Path('form.template').read_text(encoding='utf8').replace('__DATA__',encode([papers,inputs]).replace('<',r'\u003c')),encoding='utf8')
