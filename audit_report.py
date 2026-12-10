from src.paper_loader import *
from src.retrieval import retrieve,expand
xs=rows('data/submission/inputs.jsonl')
raw=Path('audit/analysis.txt').read_text(encoding='utf8').splitlines()
assert len(raw)==len(xs)
audit=[]
md=['# Проверка 12 утверждений по оригиналам','Черновик ИИ. Не является ручной или согласованной разметкой. Проверяется экспериментальный результат, включая числа, условия и область сравнения. Номера страниц указаны по PDF.','']
for x,line in zip(xs,raw):
    verdict,ids,why=line.split('|')
    ids=ids.split()
    assert all(any(b['bid']==eid for b in paper(x)) for eid in ids)
    audit.append(dict(instance_id=x['instance_id'],supporting_eids=ids,verdict=verdict,rationale=why,origin='AI audit'))
    md.extend(['## '+x['instance_id']+' · '+verdict,'',x['claim']['text'],'',x['claim']['source_location']+' · '+', '.join(ids),'',why,''])
save('audit/ai_reference.jsonl',audit)
Path('audit/verification.md').write_text('\n'.join(md),encoding='utf8')
gold=index(audit)
candidates={}
expanded={}
for x in xs+rows('data/robustness/inputs.jsonl'):
    candidates[x['instance_id']]=[b['bid'] for b in retrieve(paper(x),x['claim']['text'])]
    expanded[x["instance_id"]]=[b["bid"] for b in expand(paper(x),retrieve(paper(x),x["claim"]["text"]))]
Path('outputs/retrieval.json').write_text(dump(candidates),encoding='utf8')
out=['# Проверка BM25 до запуска модели','','Временный ориентир — проверка ИИ. Полное совпадение блока и подписи оценивается по ID. Выдача содержит до 10 блоков.','', '|ID|Найдено|Пропущено|','|---|---|---|']
for group in ('P49','P50',''):
    hits=total=0
    for uid,r in gold.items():
        if not uid.startswith(group): continue
        ids=set(r['supporting_eids'])
        found=ids.intersection(candidates[uid])
        hits+=len(found)
        total+=len(ids)
        if group:out.append(f"|{uid}|{', '.join(sorted(found))}|{', '.join(sorted(ids-found))}|")
    print(group,hits,total)
    if not group:out.append(f'\nПолнота поиска по блокам {hits}/{total}.')
for mode in ('claim_paraphrase','article_format'):
    group=[r for r in rows('data/robustness/manifest.jsonl') if r['transformation']==mode]
    matches=sum(set(candidates[r['source_instance_id']])==set(candidates[r['variant_instance_id']]) for r in group)
    out.append(f'\n{mode} — набор кандидатов сохранился в {matches}/{len(group)} случаях. Это оценка поиска, не вердиктов агента.')
Path('reports/retrieval.md').write_text('\n'.join(out),encoding='utf8')
Path('outputs/expanded.json').write_text(dump(expanded),encoding='utf8')
for tag in ['P49','P50','']:
    ids=[u for u in gold if u.startswith(tag)]
    found=sum(len(set(gold[u]['supporting_eids'])&set(expanded[u])) for u in ids)
    count=sum(len(gold[u]['supporting_eids']) for u in ids)
    complete=sum(set(gold[u]['supporting_eids'])<=set(expanded[u]) for u in ids)
    out.append(f'\n{tag or "Всего"} после перехода по ссылкам на таблицы — {found}/{count} блоков. Все нужные блоки найдены для {complete}/{len(ids)} утверждений.')
Path('reports/retrieval.md').write_text('\n'.join(out),encoding='utf8')
