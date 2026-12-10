"""Local helpers. Never infer human decisions from model predictions."""
import argparse
from src.paper_loader import *
from src.validation import check
s=Path('data/submission')
xs=index(rows(s/'inputs.jsonl'))
def collect(mode,paths):
    kind='review' if mode=='reviews' else 'student_annotation'
    data=index([r for p in paths for r in rows(p)])
    if data.keys()!=xs.keys(): raise ValueError('Expected 12 unique records')
    for u,r in data.items():
        check(r,xs[u],kind)
        if kind=='review':
            if r['author_id']==r['reviewer_id'] or not r['source_checked']: raise ValueError(u)
        elif r['method']!=mode:raise ValueError(u)
    dest=s/(('final_annotations' if mode=='final' else mode)+'.jsonl')
    if dest.exists() and dest.stat().st_size:raise FileExistsError(dest)
    save(dest,[data[u] for u in xs])
    print(dest)
def verify_variants():
    path=Path('data/robustness/manifest.jsonl')
    manifest=rows(path)
    vs=index(rows('data/robustness/inputs.jsonl'))
    manual=index(rows(s/'manual.jsonl'))
    students={r['annotator_id'] for r in manual.values()}
    reviewer=input('Reviewer ID: ').strip()
    if reviewer not in students:raise ValueError('Unknown reviewer')
    for m in manifest:
        u=m['source_instance_id']
        if manual[u]['annotator_id']==reviewer or m['semantic_equivalence_checked']:continue
        x=xs[u]
        v=vs[m['variant_instance_id']]
        print(u,m['transformation'],x['claim']['text'],v['claim']['text'],sep='\n')
        if m['transformation']=='article_format':
            if [(b['bid'],b['text'].split()) for b in paper(x)]!=[(b['bid'],b['text'].split()) for b in paper(v)]:raise ValueError(u)
            print('Whitespace-only change verified:',x['article_path'],v['article_path'])
        if input('Have you checked that the meaning is identical? [y/N] ').lower()=='y':
            m.update(checked_by=reviewer,semantic_equivalence_checked=True)
            save(path,manifest)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('mode',choices=['manual','llm_corrected','agent_corrected','reviews','final','variants'])
    p.add_argument('files',nargs='*')
    a=p.parse_args()
    if a.mode=='variants':verify_variants()
    else:collect(a.mode,a.files)
