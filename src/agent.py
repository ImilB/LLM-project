from .baseline import infer
from .retrieval import expand,tokens

def agent(x,paper,candidates,model,log):
    blocks=expand(paper,candidates)
    log.append(dict(stage='cross_references',ids=[b['bid'] for b in blocks]))
    first=infer(x,blocks,model,'verification',log)
    values={t for t in tokens(x['claim']['text']) if t[0].isdigit()}
    seen={t for b in blocks if b['bid'] in first['predicted_eids'] for t in tokens(b['text'])}
    audit={'draft':first,'claim_numbers_not_literal_in_evidence':sorted(values-seen),
           'note':'Missing literal values may reflect rounding or derived quantities.'}
    log.append(dict(stage='number_check',**audit))
    return infer(x,blocks,model,'self_check',log,audit)
