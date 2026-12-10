"""Retry a rejected draft with a nonempty evidence array. Preserve failed logs."""
from pathlib import Path
from src import baseline
from src.paper_loader import read,rows
import runpy
original=baseline.request
def guarded(payload):
    if 'previous_answer' not in payload['messages'][1]['content']:
        payload['response_format']['json_schema']['schema']['properties']['predicted_eids']['minItems']=1
    return original(payload)
if __name__=='__main__':
    dest=Path('data/robustness/predictions.jsonl')
    done={r['instance_id'] for r in rows(dest)}
    pending=[x for x in rows('data/robustness/inputs.jsonl') if x['instance_id'] not in done]
    if pending:
        path=Path('logs/predictions')/(pending[0]['instance_id']+'.json')
        if path.exists() and 'Invalid evidence' in read(path)[-1].get('error',''):
            def once(payload):
                baseline.request=original
                return guarded(payload)
            baseline.request=once
    runpy.run_path('pilot.py',run_name='__main__')
