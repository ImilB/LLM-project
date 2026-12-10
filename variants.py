from src.paper_loader import *
from copy import deepcopy
root=Path('data/robustness')
paraphrases={
'P49_01':'For each model evaluated with varied prompts, consistency was higher on AGIEval than on MMLU-Pro.',
'P49_03':'Across models on MMLU-Pro, changing the order of answer options yielded accuracy ranges spanning 4 to 13.5 percentage points.',
'P49_04':'In the answer-order tests, a more accurate model was not necessarily more consistent.',
'P49_06':'The aggregated accuracy interval on AGIEval was narrower for Llama-3 70B than for Yi-1.5 34B.',
'P50_01':'For open-source models on ARC-Challenge, average rank correlation between prompts was roughly 0.92 with an LLM judge versus 0.30 with heuristics.',
'P50_02':'For SimpleQA the reported Spearman rank correlation across twelve prompt templates is 0.8121.',
'P50_05':'All six datasets had Fleiss’ kappa above 0.6 for human judgments of correctness across prompt templates.',
'P50_06':'Compared to heuristic scoring, LLM-based judging lowered accuracy variance over paraphrased prompts for each of the two older models.'}
variants=[]
manifest=[]
for x in rows('data/submission/inputs.jsonl'):
    uid=x['instance_id']
    if uid not in paraphrases: continue
    for mode in ('claim_paraphrase','article_format'):
        v=deepcopy(x)
        v['instance_id']=uid+'_'+mode
        if mode=='claim_paraphrase':
            v['claim']['text']=paraphrases[uid]
        else:
            obj=read(x['article_path'])
            for b in obj['blocks']:
                original=b['text']
                b['text']=original.replace(' ','  ').replace('\n','\n\n')
                assert original.split()==b['text'].split()
            dest=root/'papers'/(x['paper_id']+'.json')
            dest.write_text(dump(obj),encoding='utf8')
            v['article_path']=dest.as_posix()
        paper(v)
        variants.append(v)
        manifest.append(dict(source_instance_id=uid,variant_instance_id=v['instance_id'],transformation=mode,semantic_equivalence_checked=False,checked_by=None))
if any(r.get('semantic_equivalence_checked') for r in rows(root/'manifest.jsonl')):
    raise ValueError('Preserve reviewed manifest')
save(root/'inputs.jsonl',variants)
save(root/'manifest.jsonl',manifest)
