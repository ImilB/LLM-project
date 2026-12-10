"""Offline consistency checks for raw outputs, inputs, prompts and GPU run logs."""
from src.paper_loader import *
from src.validation import check
from scripts.score import score
import hashlib,re
def ensure(ok, message):
    if not ok:raise ValueError(message)
def verify():
    gold=index(rows('audit/ai_reference.jsonl'))
    stats={}
    for name,folder,count in [('llm_raw','submission',1),('agent_raw','submission',2),('predictions','robustness',2)]:
        base=Path('data')/folder
        xs=index(rows(base/'inputs.jsonl'))
        pred=index(rows(base/(name+'.jsonl')))
        ensure(xs.keys()==pred.keys(),name+' missing examples')
        logdir=Path('logs')/name
        cfg=read(logdir/'config.json')
        digest=hashlib.sha256()
        for file in sorted(Path('src').glob('*.py'))+[Path('run.py'),base/'inputs.jsonl']+sorted({Path(x['article_path']) for x in xs.values()}):
            digest.update(file.read_bytes())
        ensure(digest.hexdigest()==cfg['sha256'],name+' changed inputs or source')
        usage=[]
        for u,x in xs.items():
            log=read(logdir/(u+'.json'))
            calls=[e for e in log if 'response' in e]
            ensure(len(calls)==count,u)
            expected=log[count-1]['ids']
            for e in calls:
                q=e['request']
                msg=q['messages'][1]['content']
                ensure(x['claim']['text'] in msg and q['model']=='qwen3-8b',u)
                if count==1:
                    ensure(msg=='\n'.join(b['bid']+' '+b['text'] for b in paper(x))+'\nClaim: '+x['claim']['text']+'\n/no_think',u+' incomplete paper')
                else:
                    context=json.loads(msg.removesuffix('\n/no_think'))
                    ensure([b['bid'] for b in context['blocks']]==expected,u)
                res=e['response']
                usage.append(res['usage'])
                c=res['choices'][0]
                ensure(c['finish_reason']=='stop',u+' truncated')
                r=json.loads(re.sub(r'<think>.*?</think>','',c['message']['content'],flags=re.S).strip())
                r['instance_id']=u
                check(r,x,allowed=expected)
            ensure(r==pred[u],u+' output differs from response')
        stats[name]=dict(calls=len(usage),prompt_tokens=sum(t['prompt_tokens'] for t in usage),
                         max_prompt=max(t['prompt_tokens'] for t in usage),completion_tokens=sum(t['completion_tokens'] for t in usage))
        if count==1 or folder=='submission':stats[name]['vs_ai']=score(gold,pred)
    a=index(rows('data/submission/agent_raw.jsonl'))
    v=index(rows('data/robustness/predictions.jsonl'))
    manifest=rows('data/robustness/manifest.jsonl')
    ensure(len(manifest)==16 and {m['variant_instance_id'] for m in manifest}==v.keys(),'Manifest')
    for mode in ['claim_paraphrase','article_format']:
        pairs=[(m['source_instance_id'],m['variant_instance_id']) for m in manifest if m['transformation']==mode]
        ensure(len(set(u for u,i in pairs))==8,'Pairs')
        stats[mode]=dict(changed=[u for u,i in pairs if a[u]['verdict']!=v[i]['verdict']],
            evidence_same=sum(set(a[u]['predicted_eids'])==set(v[i]['predicted_eids']) for u,i in pairs),
            correct_before=sum(a[u]['verdict']==gold[u]['verdict'] for u,i in pairs),
            correct_after=sum(v[i]['verdict']==gold[u]['verdict'] for u,i in pairs))
    return stats
if __name__=='__main__':
    result=json.dumps(verify(),ensure_ascii=False,indent=2)
    Path('reports/metrics.json').write_text(result,encoding='utf8')
    print(result)
