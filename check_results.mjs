import {readFileSync} from 'node:fs';
import assert from 'node:assert/strict';
const lines = p => readFileSync(p+'.jsonl','utf8').trim().split(/\r?\n/).map(x=>JSON.parse(x));
const index = (p,n) => {
  const rows=lines(p), m=new Map(rows.map(r=>[r.instance_id,r]));
  assert.equal(rows.length,n,p); assert.equal(m.size,n,p); return m;
};
const gold=index('audit/ai_reference',12);
const human=index('data/submission/final_annotations',12);
const metrics=JSON.parse(readFileSync('reports/metrics.json','utf8'));
const aliases=JSON.parse(readFileSync('reports/evidence_aliases.json','utf8'));
const agent=index('data/submission/agent_raw',12);
for(const key of ['llm_raw','agent_raw']){
  const pred=index('data/submission/'+key,12);
  let correct=0,hits=0,selected=0,total=0;
  for(const [id,g] of gold){
    const r=pred.get(id);
    correct+=Number(g.verdict===r.verdict);
    const refs=new Set(r.predicted_eids);
    hits+=g.supporting_eids.filter(x=>refs.has(x)).length;
    selected+=refs.size;total+=g.supporting_eids.length;
  }
  const expected=metrics[key].vs_ai;
  assert.equal(correct+'/12',expected.accuracy);
  assert.equal(hits+'/'+selected,expected.precision);
  assert.equal(hits+'/'+total,expected.recall);
  console.log(key,correct+'/12','precision',expected.precision,'recall',expected.recall);
}
for(const key of ['llm_raw','agent_raw']){
  const pred=index('data/submission/'+key,12);
  let correct=0,hits=0,selected=0,total=0;
  for(const [id,g] of human){
    const r=pred.get(id);
    correct+=Number(g.verdict===r.verdict);
    const refs=new Set(r.predicted_eids.map(x=>aliases[x] ?? 'legacy:'+x));
    hits+=g.supporting_eids.filter(x=>refs.has(x)).length;
    selected+=refs.size;total+=g.supporting_eids.length;
  }
  const expected=metrics[key].vs_human;
  assert.equal(correct+'/12',expected.accuracy);
  assert.equal(hits+'/'+selected,expected.precision);
  assert.equal(hits+'/'+total,expected.recall);
  console.log(key,'vs human',correct+'/12','precision',expected.precision,'recall',expected.recall);
}
const reviews=index('data/submission/reviews',12);
for(const [id,g] of human){
  const review=reviews.get(id);
  assert.equal(review.agreed,true,id);
  assert.equal(review.reviewer_id,g.reviewer_id,id);
  assert.notEqual(g.annotator_id,g.reviewer_id,id);
}
const variants=index('data/robustness/predictions',16);
const pairs=lines('data/robustness/manifest');
assert.equal(pairs.length,16);
assert.equal(new Set(pairs.map(p=>p.variant_instance_id)).size,16);
for(const mode of ['article_format','claim_paraphrase']){
  const group=pairs.filter(x=>x.transformation===mode);
  assert.equal(group.length,8);
  let same=0,before=0,after=0,changed=[];
  for(const {source_instance_id:id,variant_instance_id:vid} of group){
    const a=agent.get(id),v=variants.get(vid),g=gold.get(id);
    if(a.verdict!==v.verdict) changed.push(id);
    same+=Number([...a.predicted_eids].sort().join() === [...v.predicted_eids].sort().join());
    before+=Number(a.verdict===g.verdict); after+=Number(v.verdict===g.verdict);
  }
  assert.deepEqual({changed,evidence_same:same,correct_before:before,correct_after:after},metrics[mode]);
  console.log(mode,'stable verdicts',8-changed.length,'of 8, stable evidence',same,'of 8');
}
