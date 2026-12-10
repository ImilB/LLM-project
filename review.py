"""Collect real participant decisions after independent manual annotation."""
from src.paper_loader import index, rows, paper, save, Path
from src.validation import check
import argparse, math
root=Path('data/submission')
def ask(label):
    while True:
        v=input(label+' > ').strip()
        if v:return v
def choice(label,opts):
    while (v:=ask(label+' ['+' / '.join(opts)+']')) not in opts:print('Проверьте выбор.')
    return v
def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('mode',choices=['llm_corrected','agent_corrected','reviews','final'])
    cli.add_argument('student',choices=['student_01','student_02'])
    a=cli.parse_args()
    xs=index(rows(root/'inputs.jsonl'))
    manual=index(rows(root/'manual.jsonl'))
    if manual.keys()!=xs.keys():raise ValueError('Сначала объедините ручную разметку обоих участников.')
    mode=a.mode
    target=Path(mode+'_'+a.student+'.jsonl')
    done=index(rows(target)) if target.exists() and rows(target) else {}
    if mode.endswith('_corrected'):raw=index(rows(root/mode.replace('_corrected','_raw.jsonl')))
    if mode=='final':reviews=index(rows(root/'reviews.jsonl'))
    for u,x in xs.items():
        author=manual[u]['annotator_id']
        if (author==a.student)==(mode=='reviews') or u in done:continue
        print('\n',u,x['claim']['text'],x['claim']['source_location'])
        print('PDF:', 'pdf/'+x['paper_id']+'.pdf')
        blocks={b['bid']:b for b in paper(x)}
        ref=raw[u] if mode.endswith('_corrected') else manual[u]
        print(ref)
        if mode=='final':print(reviews[u])
        while (bid:=input('ID блока для просмотра или Enter для продолжения > ').strip()):
            print(blocks.get(bid,'Нет такого блока'))
        if choice('Сверено с PDF?', ['y','n'])!='y':return
        if mode=='reviews':
            r=dict(instance_id=u,author_id=author,reviewer_id=a.student,agreed=choice('Согласны с ручной записью?', ['y','n'])=='y',source_checked=True,note=ask('Обоснование проверки, при несогласии укажите исправления'))
            check(r,x,'review')
        else:
            status='draft'
            reviewer=None
            if mode=='final':
                if choice('Оба участника согласовали решение?', ['y','n'])!='y':return
                reviewer=reviews[u]['reviewer_id']
                status='agreed' if reviews[u]['agreed'] else 'resolved'
            verdict=choice('Вердикт',['warranted','contradicted','overclaimed','insufficient'])
            while True:
                ids=input('ID через пробел > ').replace(',',' ').split()
                if (ids or verdict=='insufficient') and set(ids)<=blocks.keys() and len(set(ids))==len(ids):break
                print('Проверьте список блоков.')
            why=ask('Обоснование')
            change=input('Что изменили? Enter, если правок нет > ').strip()
            while True:
                try:minutes=float(ask('Фактическое время в минутах').replace(',','.'))
                except ValueError:continue
                if math.isfinite(minutes) and minutes>=0:break
            r=dict(instance_id=u,method=mode,annotator_id=author,reviewer_id=reviewer,verdict=verdict,supporting_eids=ids,rationale=why,changes_from_raw=[change] if change else [],human_minutes=minutes,review_status=status)
            check(r,x,'student_annotation')
        done[u]=r
        temp=target.with_suffix('.tmp')
        save(temp,done.values())
        temp.replace(target)
        print('Сохранено',target,len(done))
if __name__=='__main__':main()
