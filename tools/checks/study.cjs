// Run with node tools/checks/study.cjs. Uses no browser storage or real save.
const assert = require('node:assert/strict');
const Q = require('../../qscheduler.js');
const now = new Date(2026,11,14,12).getTime();
const topic = (id,grade) => ({id, subjectId:'maths', name:id, grade, r:1500, conf:.4, ready:12, bank:35, examDays:5, readiness:.4});
const input = {now,dayMode:'school',topics:[topic('a','B'),topic('b','A'),topic('c'),topic('d','B')]};
for (const cardsDone of [true,false]) {
  for (let done=0; done<=3; done++) {
    const sessionsToday=Array.from({length:done},(_,i)=>({topicId:'past'+i,subjectId:'cs',score:.8,size:'standard'}));
    const {sessions}=Q.plan({...input,sessionsToday,cardsDone});
    assert.ok(sessions.length<=3-done);
    assert.ok(sessions.filter(s=>s.size==='standard').length<=Math.max(0,2-done));
    assert.ok(sessions.every(s=>s.topicId!=='c'||s.size==='standard'));
    if(!cardsDone) assert.ok(sessions.length<=1&&sessions.every(s=>s.size==='quick'));
  }
}
assert.equal(Q.plan({...input,cardsDone:false,topics:[topic('c')]}).sessions.length,0);
assert.equal(Q.plan({...input,papersToday:[{subjectId:'maths'}]}).sessions.length,0);
assert.equal(Q.plan({...input,exams:[{subjectId:'maths',date:'2026-12-14'}]}).sessions.length,0);
assert.equal(Q.plan({...input,topics:[topic('c')]}).sessions[0].size,'standard');
const A = {DAY:86400000, acts:{},routes:{},state:{cards:[],revlog:[]},ui:{}};
global.window={A};
require('../../flashcards.js');
const F=A.fc,day=F.dayStart(now),card={id:'a',deck:'Maths::Pure',queue:'review',due:day,ivl:10,ease:2.5};
for(const ivl of [1,2,3,10,20,90,180,350])for(const ease of [1.3,1.5,2.5])for(let i=0;i<40;i++){
  const [hard,good,easy]=[1,2,3].map(g=>F.next({...card,ivl,ease},g,now,true).ivl);
  assert.ok(ivl<hard&&hard<good&&good<easy,[ivl,hard,good,easy].join('/'));
}
assert.equal(F.next(card,0,now,true).queue,'relearn');
A.state.cards=[{...card,queue:'learn',due:now+3600000}];
assert.equal(F.counts('',now).learn,1);
assert.equal(F.readyCounts('',now).learn,0);
assert.equal(F.pick({deck:''},now),null);
assert.equal(F.readyCounts('',now+45*60000).learn,1);
A.state.cards.push({...card,id:'b'});
assert.equal(F.pick({deck:''},now).id,'b');
assert.equal(F.pick({deck:''},now+3600001).id,'a');
process.env.TZ='Europe/London';
for(const [month,date] of [[2,29],[9,25]]){
 const d=new Date(2026,month,date,4,0);
 assert.equal(F.dayStart(+d),+d);
 assert.equal(new Date(F.dayStart(+d-1)).getDate(),date-1);
}
console.log('Study checks passed');
