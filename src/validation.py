from .paper_loader import schema,paper

def check(r,x,kind='prediction',allowed=None):
    schema(kind).validate(r)
    if r['instance_id']!=x['instance_id']:
        raise ValueError('Wrong instance')
    valid={b['bid'] for b in paper(x)}
    if allowed is not None:
        valid.intersection_update(allowed)
    for key in ('supporting_eids','predicted_eids','suggested_eids'):
        if key in r and (not set(r[key])<=valid or
            (key!='suggested_eids' and not r[key] and r['verdict']!='insufficient')):
            raise ValueError('Invalid evidence '+str(r))
