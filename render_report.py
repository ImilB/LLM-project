from pathlib import Path
import markdown,html,json
from src.paper_loader import rows,index
def h(s):return html.escape(str(s))
report=Path('reports/report.md').read_text(encoding='utf-8-sig')
body=markdown.markdown(report,extensions=['tables'])
styles="""
*{box-sizing:border-box}body{margin:0;background:#edf2f4;color:#182f42;font:17px/1.6 'Segoe UI',sans-serif}
main{max-width:1060px;margin:32px auto;padding:5% 6%;background:white;border-top:7px solid #08766e}
header{letter-spacing:.12em;font-size:13px;font-weight:bold;color:#08766e}h1,h2{line-height:1.16;letter-spacing:-.03em}h1{font-size:clamp(32px,5vw,51px);margin:.55em 0}h2{margin:1.6em 0 .7em;font-size:28px}
p,li{max-width:83ch}li{margin:.7em 0}blockquote{margin:22px 0;background:#fff4df;padding:3px 20px;border-left:4px solid #da9f35}
a{color:#056960}table{width:100%;border-collapse:collapse;font-size:15px}td,th{text-align:left;padding:10px;border-bottom:1px solid #d7e2e6}th{background:#17384b;color:white}tr:nth-child(even){background:#f1f7f6}
details{border-top:1px solid #c9d9dd;padding:11px 0}summary{cursor:pointer;font-weight:600;color:#00675e}small{color:#4d6172}section{overflow-x:auto}summary:hover{text-decoration:underline}
@media(max-width:700px){main{margin:0;padding:5%}body{font-size:16px}table{min-width:620px}}@media print{main{margin:0;padding:0}body{background:white;font-size:11pt}h2,h1{break-after:avoid}table,blockquote,tr{break-inside:avoid}th{color:#123;background:white}details{display:none}}
"""
out=['<!doctype html><html lang="ru"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>SciAudit · Qwen3-8B</title><style>'+styles+'</style><main><header>SCIAUDIT &nbsp; / &nbsp; 10.12.2026 &nbsp; / &nbsp; ПРЕДВАРИТЕЛЬНЫЙ ОТЧЁТ</header>',body.replace('<table>','<section><table>').replace('</table>','</table></section>'),'<h2>Все 12 решений</h2><p>Раскройте строку, чтобы прочитать утверждение, обоснования и ссылки на блоки статьи.</p>']
g=index(rows('audit/ai_reference.jsonl'))
b=index(rows('data/submission/llm_raw.jsonl'))
a=index(rows('data/submission/agent_raw.jsonl'))
for x in rows('data/submission/inputs.jsonl'):
 u=x['instance_id']
 out.append(f'<details><summary>{u} &nbsp; · &nbsp; Один вызов — {b[u]["verdict"]} &nbsp; · &nbsp; Агент — {a[u]["verdict"]}</summary><p><b>{h(x["claim"]["text"])}</b></p>')
 for name,r in [('Проверка ИИ',g[u]),('Один вызов',b[u]),('Агент',a[u])]:
  ids=', '.join(r.get('predicted_eids',r.get('supporting_eids',[]))) or 'нет ссылок'
  out.append(f'<p><strong>{name} · {h(r["verdict"])}</strong><br><small>{h(ids)}</small><br>{h(r.get("rationale",r.get("rationale_short")))}</p>')
 out.append('</details>')
Path('reports/report.html').write_text(''.join(out)+'</main></html>',encoding='utf8')
