import argparse,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from src.paper_loader import *
from src.validation import check
p=argparse.ArgumentParser()
p.add_argument('--data-dir',type=Path,default=Path('data/submission'))
root=p.parse_args().data_dir
xs=index(rows(root/'inputs.jsonl'))
assert len(xs)>=12 and len({v['paper_id'] for v in xs.values()})==2
assert {r['paper_id'] for r in rows(root/'paper_sources.jsonl')}=={x['paper_id'] for x in xs.values()}
for x in xs.values(): paper(x)
missing=[]
files={}
for name in 'manual llm_raw llm_corrected agent_raw agent_corrected reviews final_annotations'.split():
    f=root/(name+'.jsonl')
    data=rows(f) if f.exists() else []
    group=files[name]=index(data) if data else {}
    if group.keys()!=xs.keys(): missing.append(f'{name} {len(group)}/{len(xs)}')
    for u,r in group.items():
        kind='prediction' if name.endswith('_raw') else 'review' if name=='reviews' else 'student_annotation'
        check(r,xs[u],kind)
        if kind=='student_annotation':
            assert r['method']==('final' if name=='final_annotations' else name)
            if name=='final_annotations': assert r['review_status'] in ('agreed','resolved') and r['reviewer_id'] and r['reviewer_id']!=r['annotator_id']
        if kind=='review':
            assert r['reviewer_id']!=r['author_id'] and r['source_checked']
            assert files['manual'][u]['annotator_id']==r['author_id']
if missing:sys.exit('Incomplete: '+', '.join(missing))
from collections import Counter
counts=Counter(r['annotator_id'] for r in files['manual'].values())
assert len(counts)==2 and min(counts.values())>=6
for u,r in files['final_annotations'].items():
    assert r['reviewer_id']==files['reviews'][u]['reviewer_id']
    if not files['reviews'][u]['agreed']: assert r['review_status']=='resolved'
print('Submission JSONL OK')
