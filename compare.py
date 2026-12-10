from src.paper_loader import *
from src.validation import check
from scripts.score import score
from statistics import mean
s=Path('data/submission')
rob=Path('data/robustness')
alias_path=Path('reports/evidence_aliases.json')
evidence_aliases=read(alias_path) if alias_path.exists() else {}

def canonical_prediction(r):
    out=dict(r)
    out['predicted_eids']=[evidence_aliases.get(eid,'legacy:'+eid) for eid in r['predicted_eids']]
    return out

def report():
    xs=index(rows(s/'inputs.jsonl'))
    final=rows(s/'final_annotations.jsonl')
    if final:
        gold=index(final)
        for u,r in gold.items():
            check(r,xs[u],'student_annotation')
            if r['method']!='final' or r['review_status'] not in ('agreed','resolved') or not r['reviewer_id'] or r['reviewer_id']==r['annotator_id']:
                raise ValueError('Unresolved final annotation')
        label='Файл итоговых меток команды'
    else:
        gold=index(rows('audit/ai_reference.jsonl'))
        label='Предварительное сравнение с проверкой ИИ. Независимая оценка отсутствует.'
    assert set(gold)==set(xs)
    lines=['# Результаты','',label,'']
    manual=rows(s/'manual.jsonl')
    if manual:
        human=index(manual)
        if human.keys()!=xs.keys(): raise ValueError('Incomplete manual annotations')
        for u,r in human.items():check(r,xs[u],'student_annotation')
        predictions={u:dict(verdict=r['verdict'],predicted_eids=r['supporting_eids']) for u,r in human.items()}
        lines.extend(['## Ручная разметка',dump(score(gold,predictions)),f'Среднее время {mean(r["human_minutes"] for r in manual):.2f} мин.'])
    models={}
    scored_models={}
    for method in ('llm','agent'):
        pred=models[method]=index(rows(s/(method+'_raw.jsonl')))
        for u,r in pred.items():check(r,xs[u])
        scored=scored_models[method]={u:canonical_prediction(r) for u,r in pred.items()}
        lines.append('## '+method)
        lines.append(dump(score(gold,scored)))
        for pid in ('P49','P50'):
            sub={u:g for u,g in gold.items() if xs[u]['paper_id']==pid}
            lines.append('\n'+pid+' '+dump(score(sub,{u:scored[u] for u in sub})))
        corrected=rows(s/(method+'_corrected.jsonl'))
        if corrected:
            c=index(corrected)
            assert c.keys()==pred.keys()
            for u,r in c.items():check(r,xs[u],'student_annotation')
            v=sum(c[u]['verdict']!=r['verdict'] for u,r in pred.items())
            e=sum(set(c[u]['supporting_eids'])!=set(scored[u]['predicted_eids']) for u in pred)
            lines.append(f'\nИзменены вердикты {v}/{len(c)}, наборы ссылок {e}/{len(c)}. Среднее время {mean(r["human_minutes"] for r in c.values()):.2f} мин.')
    if evidence_aliases:
        lines.append('\nСсылки raw-запусков приведены к текущей нумерации по reports/evidence_aliases.json; неизвестные старые ID не считаются совпадениями.')
    lines.append('\n## Расхождения')
    for u,g in gold.items():
        if all(r[u]['verdict']==g['verdict'] and set(r[u]['predicted_eids'])==set(g['supporting_eids']) for r in models.values()):continue
        lines.extend(['\n### '+u,xs[u]['claim']['text'],dump(g)])
        for name,pred in models.items():lines.append('\n'+name+' '+dump(pred[u]))
    if rows(rob/'predictions.jsonl') and len(rows(rob/'predictions.jsonl'))!=len(rows(rob/'inputs.jsonl')):
        lines.append('Проверка устойчивости ещё не завершена.')
    elif rows(rob/'predictions.jsonl'):
        if not all(m['semantic_equivalence_checked'] and m['checked_by'] for m in rows(rob/'manifest.jsonl')):
            lines.append('Варианты проверены предварительно. Подтверждения участников отсутствуют.')
        variants=index(rows(rob/'predictions.jsonl'))
        vs=index(rows(rob/'inputs.jsonl'))
        assert vs.keys()==variants.keys()
        for u,r in variants.items():check(r,vs[u])
        for mode in ('claim_paraphrase','article_format'):
            pairs=[r for r in rows(rob/'manifest.jsonl') if r['transformation']==mode]
            n=len(pairs)
            assert n>=8
            ok=ev=before=after=0
            details=[]
            for item in pairs:
                u=item['source_instance_id']
                a=models['agent'][u]
                b=variants[item['variant_instance_id']]
                ok+=a['verdict']==b['verdict']
                ev+=set(a['predicted_eids'])==set(b['predicted_eids'])
                before+=a['verdict']==gold[u]['verdict']
                after+=b['verdict']==gold[u]['verdict']
                details.append('\n'+u+'\n\n'+dump(a)+'\n\n'+dump(b))
            lines.extend(['\n## '+mode,f'Стабильные вердикты {ok}/{n}, наборы ссылок {ev}/{n}. Accuracy до {before}/{n}, после {after}/{n}.',*details])
    Path('reports/results.md').write_text('\n'.join(lines),encoding='utf8')
if __name__=='__main__':report()
