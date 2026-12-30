const plan = require('./route.cjs');
const c = require('../catalog.json');
const assert = require('node:assert/strict');
for(const s of c.skills){
  assert.deepEqual(plan(c,s.id,[],true).steps.map(i=>i.id),[s.id]);
  for(const i of s.options) assert.ok(plan(c,s.id,[i]).steps.some(t=>t.idx===i));
}
for(const f of c.flows){
  const x=plan(c,f.key);
  assert.equal(x.steps[0].idx,1);
  assert.equal(x.steps.length,new Set(x.steps.map(s=>s.id)).size);
  assert.equal(x.skipped.length,f.calls.length-f.on.length);
  for(const n of f.on) assert.ok(x.steps.some(s=>s.idx===n));
}
assert.throws(()=>plan(c,'risk',[23,26]));
assert.throws(()=>plan(c,'missing'));
assert.throws(()=>plan(c,'offer',[55]));
assert.deepEqual(plan(c,'hardware').steps.map(s=>s.idx),[1,39,50,36,53]);
assert.deepEqual(plan(c,'pitch',[77]).steps.map(s=>s.idx),[1,56,65,77]);
assert.deepEqual(plan(c,'offer',[]).steps.map(s=>s.idx),[1,29,37]);
assert.equal(plan(c,'content').owner,'content-monetization');
assert.deepEqual(plan(c,'panel').steps.map(s=>s.idx),[1,10,84,16,4]);
assert.deepEqual(plan(c,'panel',[],true).steps.map(s=>s.idx),[84]);
assert.ok(!plan(c,'idea').steps.some(s=>s.idx===84));
assert.ok(!plan(c,'panel').steps.some(s=>s.idx===22));
console.log('PASS',c.skills.length,'entries,',c.flows.length,'scenarios and negative tests');
