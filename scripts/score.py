import argparse,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from src.paper_loader import *
from src.validation import check
from collections import Counter
def score(gold,pred):
    if set(pred)!=set(gold) or not gold: raise ValueError('Incomplete run')
    hits=ng=np=ok=0
    errors=Counter()
    for uid,g in gold.items():
        r=pred[uid]
        a=set(g['supporting_eids'])
        b=set(r['predicted_eids'])
        hits+=len(a&b)
        ng+=len(a)
        np+=len(b)
        if g['verdict']==r['verdict']: ok+=1
        else: errors[g['verdict']]+=1
    return dict(accuracy=f'{ok}/{len(gold)}',precision=f'{hits}/{np}' if np else 'undefined',recall=f'{hits}/{ng}' if ng else 'undefined',errors_by_gold=dict(errors))
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--gold',required=True)
    p.add_argument('--pred',required=True)
    a=p.parse_args()
    xs=index(rows('data/submission/inputs.jsonl'))
    pred=index(rows(a.pred))
    for u,r in pred.items():check(r,xs[u])
    print(dump(score(index(rows(a.gold)),pred)))
