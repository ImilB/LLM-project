import unittest,os,tempfile,shutil
from unittest.mock import patch
from run import run
from src.paper_loader import *
from src.validation import check
from src.retrieval import retrieve
from compare import report,canonical_prediction
from scripts.score import score

def fake(payload):
    if not payload['messages'][1]['content'].startswith('{'):
        assert 'b001 ' in payload['messages'][1]['content'] and 'Claim: ' in payload['messages'][1]['content']
        question={}
    else: question=json.loads(payload['messages'][1]['content'].split('\n/no_think')[0])
    assert set(question)<=set(['claim','blocks','previous_answer','task'])
    r=dict(verdict='insufficient',confidence=0.1,issue_tags=[],predicted_eids=[],rationale_short='Fixture for transport testing only.')
    return dict(choices=[dict(message=dict(content=dump(r)))])
class Project(unittest.TestCase):
    def test_invalid_ref(self):
        x=rows('data/submission/inputs.jsonl')[0]
        r=dict(instance_id=x['instance_id'],verdict='warranted',confidence=1,issue_tags=[],predicted_eids=['b9999'],rationale_short='test')
        with self.assertRaises(ValueError): check(r,x)
    def test_robustness(self):
        xs=index(rows('data/submission/inputs.jsonl'))
        vs=index(rows('data/robustness/inputs.jsonl'))
        self.assertEqual(len(vs),16)
        for m in rows('data/robustness/manifest.jsonl'):
            x=xs[m['source_instance_id']]
            v=vs[m['variant_instance_id']]
            if m['transformation']=='article_format':
                self.assertEqual([(b['bid'],b['text'].split()) for b in paper(v)],[(b['bid'],b['text'].split()) for b in paper(x)])
            else:self.assertNotEqual(x['claim']['text'],v['claim']['text'])
    def test_metrics(self):
        g={'a':dict(verdict='warranted',supporting_eids=['b1','b2'])}
        p={'a':dict(verdict='warranted',predicted_eids=['b2'])}
        self.assertEqual(score(g,p)['recall'],'1/2')
    def test_legacy_evidence_aliases(self):
        r=canonical_prediction(dict(verdict='warranted',predicted_eids=['b050','b999']))
        self.assertEqual(r['predicted_eids'],['b071','legacy:b999'])
    def test_pipeline_with_fixture(self):
        old=Path.cwd()
        with tempfile.TemporaryDirectory() as d:
            for sub in ['data','src','schemas','audit']:
                shutil.copytree(sub,Path(d)/sub)
            shutil.copy('run.py',d)
            try:
                os.chdir(d)
                Path('reports').mkdir()
                save('data/robustness/predictions.jsonl',[])
                with patch('src.baseline.request',side_effect=fake) as mock:
                    for name in ('manual','llm_raw','agent_raw','final_annotations','agent_corrected','llm_corrected'):
                        save('data/submission/'+name+'.jsonl',[])
                    for method,folder,name in [('baseline','submission','llm_raw'),('agent','submission','agent_raw'),('agent','robustness','predictions')]:
                        root='data/'+folder+'/'
                        for _ in range(2):run(method,root+'inputs.jsonl',root+name+'.jsonl','fixture')
                    self.assertEqual(mock.call_count,68)
                    report()
                    self.assertIn('8/8',Path('reports/results.md').read_text(encoding='utf8'))
            finally:os.chdir(old)

