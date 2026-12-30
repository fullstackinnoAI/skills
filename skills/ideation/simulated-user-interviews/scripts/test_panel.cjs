// Exercises the embedded UI with an offline DOM stub and transport stub.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync(__dirname+'/panel.html','utf8');
const els={};
function el(id){return els[id]??=({id,value:'',hidden:false,checked:false,disabled:false,innerHTML:'',dataset:{},scrollIntoView(){},select(){}})}
for (const [,id] of html.matchAll(/id="(\w+)"/g))el(id);
el('n').value='5';el('mode').value='anchored';
el('qs').value=html.split('id="qs" rows="6">')[1].split('</textarea>')[0];
const document={getElementById(id){assert.ok(els[id],id);return el(id)}};
const ctx=vm.createContext({console,assert,document,crypto:require('node:crypto').webcrypto,location:{},fetch:null,confirm:()=>true});
vm.runInContext(html.split('<script>')[1].split('</script>')[0],ctx);
vm.runInContext(`(async()=>{
assert.equal(n(),5);assert.throws(brief);
$('example').onclick();assert.equal(brief().mode,'synthetic');assert.equal(brief().seats.length,5);
assert.ok($('grok').disabled&&$('local').disabled);
const one=()=>({...schema(),profile:{...schema().profile,role:'虚构角色',income:'每月人民币五千到七千元'}});
accept(one());assert.equal(snapshot().results.length,1);assert.throws(()=>accept(one()));
assert.throws(()=>accept({...one(),batch:'old'}));
assert.throws(()=>accept({...one(),id:'B02',answers:[]}));
assert.throws(()=>accept({...one(),id:'B02',counterexample:'<script>'}));
const old=snapshot();clearRound();assert.equal(snapshot().results.length,0);
$('resumeFile').files=[{size:2048,text:async()=>JSON.stringify(old)}];await $('resumeFile').onchange();
assert.equal(snapshot().results.length,1);assert.equal(snapshot().realInterviews,0);
$('mode').value='anchored';$('n').value='10';layout();clearRound();
seats.forEach((s,i)=>Object.assign(s,{source:'A'+code(i).slice(1),anchor:'独立行为 '+i}));
assert.throws(brief);$('review').checked=true;assert.equal(brief().seats.length,10);
seats[5].source='A01';assert.throws(brief);seats[5].source='A06';seats[5].anchor='独立行为 0';assert.throws(brief);seats[5].anchor='独立行为 5';
config={grok:10,ready:true};await assert.rejects(run(true));
let sent;fetch=async(url,opt)=>{sent=JSON.parse(opt.body);return {ok:true,json:async()=>({batch:'ff0123456789abcd',receipts:sent.seats.map(s=>({id:s.id,status:'accepted'}))})}};
$('consent').checked=true;await run(true);assert.equal(sent.consent,true);assert.equal(sent.reviewed,true);
assert.ok(sent.seats.every(s=>!('source' in s)));assert.equal(snapshot().results.length,0);
assert.equal(batch,'ff0123456789abcd');assert.ok($('grok').disabled);await assert.rejects(run(true));
accept(one());assert.equal(snapshot().results.length,1);
clearRound();$('review').checked=true;
fetch=async(url,opt)=>{sent=JSON.parse(opt.body);return {ok:true,json:async()=>({results:sent.seats.map(s=>({...one(),id:s.id,ok:true}))})}};
await run(false);assert.ok(!('provider' in sent));assert.equal(snapshot().results.length,10);
assert.ok($('interviews').innerHTML.includes('虚构角色'));assert.ok(quote('=1+1').includes("'="));
$('mode').value='synthetic';assert.ok(brief().seats.every(s=>!s.anchor&&!s.source));
console.log('PASS: UI tasks, 5 and 10 seats, review, de-duplication, restore, result validation, consent, isolated source IDs, simulated receipts and local responses')
})()`,ctx).catch(e=>{console.error(e);process.exitCode=1});
