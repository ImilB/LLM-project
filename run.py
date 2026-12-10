import argparse,hashlib
from src.paper_loader import *
from src.retrieval import retrieve
from src.baseline import baseline,model_id,SETTINGS
from src.agent import agent
from src.validation import check

def run(method,source,target,model):
    data=index(rows(source))
    dest=Path(target)
    dest.parent.mkdir(parents=True,exist_ok=True)
    folder=Path('logs')/dest.stem
    folder.mkdir(parents=True,exist_ok=True)
    state=folder/'config.json'
    digest=hashlib.sha256()
    for file in sorted(Path('src').glob('*.py'))+[Path('run.py'),Path(source)]+sorted({Path(x['article_path']) for x in data.values()}):
        digest.update(file.read_bytes())
    config=dict(model=model,method=method,settings=SETTINGS,sha256=digest.hexdigest())
    done=rows(dest) if dest.exists() else []
    if done:
        if not state.exists() or read(state)!=config: raise ValueError('Config changed. Choose a fresh output path.')
        for uid,r in index(done).items(): check(r,data[uid])
    state.write_text(dump(config),encoding='utf8')
    skip={r['instance_id'] for r in done}
    for uid,x in data.items():
        if uid in skip: continue
        print(method,uid,flush=True)
        blocks=paper(x)
        selected=blocks if method=='baseline' else retrieve(blocks,x['claim']['text'])
        log=[dict(stage='retrieval',ids=[b['bid'] for b in selected],total=len(blocks))]
        path=folder/(uid+'.json')
        if path.exists(): path.rename(folder/(uid+'_'+str(path.stat().st_mtime_ns)+'.json'))
        try:
            r=baseline(x,selected,model,log) if method=='baseline' else agent(x,blocks,selected,model,log)
        except Exception as exc:
            log.append({'error':str(exc)})
            raise
        finally:
            path.write_text(dump(log),encoding='utf8')
        with dest.open('a',encoding='utf8') as f: f.write(dump(r)+'\n')

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--method',choices=['baseline','agent'],required=True)
    p.add_argument('--input',required=True)
    p.add_argument('--output',required=True)
    args=p.parse_args()
    run(args.method,args.input,args.output,model_id())
