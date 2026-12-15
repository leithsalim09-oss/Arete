// node tools/checks/econ.cjs [draft.json] validates structure without importing.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const A = {routes:{}};
global.window = {A};
for (const file of ['util','data','mocks','econ-bank/approved','econ-sim']) require('../../'+file+'.js');
A.state = {subjects:A.defaultSubjects(),ctg7:1,exams:[{ctg:'econ-feb',date:'2027-02-09'}]};
A.subject = id => A.state.subjects.find(s => s.id===id);
A.upgradeMocks(A.state);
const e = A.state.exams[0];
assert.equal(e.date,'2027-02-11');
const topics = A.subject('econ').topics.filter(t=>e.topicIds.includes(t.id)).map(t=>t.name);
assert(topics.includes('Elasticity') && topics.includes('The labour market'));
assert(!topics.includes('Market structures') && !topics.includes('Perfect competition and monopoly'));
const edited = {subjects:A.state.subjects,ctg7:1,exams:[{ctg:'econ-feb',date:'2027-02-12'}]};
A.upgradeMocks(edited);
assert.equal(edited.exams[0].date,'2027-02-12');
const sample = require('../../docs/econ-mock-sample.json').map(A.econOption);
assert.deepEqual(A.checkEconSets(sample),[]);
assert.deepEqual(sample.map(o=>o.questions.map(q=>q.marks)),[[2,4,9,25],[15,25]]);
const raw = {type:'exam',subject:'econ',topic:'Fiscal policy',detail:'Mock Section B essay pair (macro)',
  source:'fixture',difficulty:1600,q:'stimulus',parts:[15,25].map(n=>({q:'part',scheme:[...Array(n/5).fill(['5','level']),['','guidance']]}))};
const option = A.econOption(raw);
assert.equal(option.stimulus,raw.q);
assert.deepEqual(A.checkEconSets([option]),[]);
assert(A.checkEconSets([option,option]).length);
assert(A.checkEconSets([{...option,side:'micro'}]).length);
assert(A.checkEconSets([{...option,questions:option.questions.slice(1)}]).length);
assert.deepEqual(A.checkEconSets(A.econSets),[]);
if (process.argv[2]) {
  const sets = JSON.parse(fs.readFileSync(process.argv[2],'utf8')).map(A.econOption);
  assert.deepEqual(A.checkEconSets(sets),[]);
  for (const s of sets) console.log(s.section,s.side,s.questions.map(q=>q.marks));
}
console.log('Economics checks passed');
