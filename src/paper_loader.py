import json
from pathlib import Path
from functools import lru_cache
from jsonschema import Draft202012Validator

def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))

def rows(path):
    return [json.loads(s) for s in Path(path).read_text(encoding='utf-8-sig').splitlines() if s.strip()]

def dump(obj):
    return json.dumps(obj,ensure_ascii=False)

def save(path,data):
    p=Path(path)
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(''.join(dump(x)+'\n' for x in data),encoding='utf8')

def index(data):
    out={r['instance_id']:r for r in data}
    if not out or len(data)!=len(out):
        raise ValueError('Empty input or duplicate instance_id')
    return out

@lru_cache(None)
def schema(kind):
    return Draft202012Validator(read('schemas/'+kind+'.schema.json'))

@lru_cache(None)
def load(path):
    obj=read(path)
    schema('paper').validate(obj)
    blocks=obj['blocks']
    if len(set(b['bid'] for b in blocks))!=len(blocks):
        raise ValueError('Duplicate bid')
    return obj

def paper(x):
    schema('claim_input').validate(x)
    obj=load(x['article_path'])
    if obj['paper_id']!=x['paper_id']:
        raise ValueError('Wrong paper')
    return obj['blocks']
