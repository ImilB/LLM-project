import argparse,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from src.paper_loader import *
from src.validation import check
p=argparse.ArgumentParser()
p.add_argument('--kind',choices=['paper','input','prediction','student_annotation','review'],required=True)
p.add_argument('--path',required=True)
p.add_argument('--inputs',default='data/submission/inputs.jsonl')
a=p.parse_args()
if a.kind=='paper': load(a.path)
elif a.kind=='input':
    for x in index(rows(a.path)).values(): paper(x)
else:
    xs=index(rows(a.inputs))
    for u,r in index(rows(a.path)).items(): check(r,xs[u],a.kind)
print('OK',a.path)
