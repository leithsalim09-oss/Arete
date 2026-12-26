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
    assert.ok(sessions.every(s=>s.size==='quick'));
    if(!cardsDone) assert.ok(sessions.length<=1&&sessions.every(s=>s.size==='quick'));
  }
}
assert.equal(Q.plan({...input,cardsDone:false,topics:[topic('c')]}).sessions.length,1);
assert.equal(Q.plan({...input,papersToday:[{subjectId:'maths'}]}).sessions.length,0);
assert.equal(Q.plan({...input,exams:[{subjectId:'maths',date:'2026-12-14'}]}).sessions.length,0);
assert.equal(Q.plan({...input,topics:[topic('c')]}).sessions[0].size,'quick');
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

// Today, December 2026: new cards a day per subject, exam order, siblings wait for tomorrow, reviews land before exams
{
  const t0 = F.dayStart(now), key = (n) => { const d = new Date(t0 + n * A.DAY); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); };
  A.state.subjects = [{ id: 'cs', name: 'Comp Sci' }, { id: 'econ', name: 'Economics' }, { id: 'maths', name: 'Maths' }];
  A.state.cardPrefs = { newPerDay: 100 };
  const mk = (id, deck, sid, extra) => ({ id, deck, subjectId: sid, topicId: '', queue: 'new', pos: +id.replace(/\D/g, '') || 0, tags: [], ...extra });
  A.state.cards = [];
  for (let i = 0; i < 40; i++) A.state.cards.push(mk('c' + i, 'Comp Sci::Networks', 'cs'), mk('e' + i, 'Economics::Elasticity', 'econ'), mk('m' + i, 'Maths::Surds', 'maths'));
  A.state.revlog = [];
  assert.deepEqual(['Comp Sci', 'Economics', 'Maths'].map((d) => F.counts(d, now).new), [15, 10, 3]);
  assert.equal(F.counts('', now).new, 28);
  assert.equal(F.counts('Maths::Surds', now).new, 3);
  // exam order: the soonest exam's topics, then feb-mock, then the order added
  A.focusExams = () => [{ subjectId: 'maths', date: key(10), topicIds: ['t1'] }, { subjectId: 'maths', date: key(40), topicIds: ['t2'] }];
  const o = F.newOrder([mk('m1', 'Maths::A', 'maths', { topicId: 't3' }), mk('m2', 'Maths::A', 'maths', { topicId: 't3', tags: ['feb-mock'] }), mk('m3', 'Maths::A', 'maths', { topicId: 't2' }), mk('m4', 'Maths::A', 'maths', { topicId: 't1' })], now);
  assert.deepEqual(o.map((c) => c.id), ['m4', 'm3', 'm2', 'm1']);
  // big question cards: one new one a day, before the quick Maths cards, and none after it until tomorrow
  const S = require('node:vm').createContext({ addEventListener() {}, document: { addEventListener() {} }, window: { A: Object.assign({}, A, { PLAY: { cards: [], live: [], files: [], old: {} }, topic() {}, esc: String }) } });
  require('node:vm').runInContext(require('node:fs').readFileSync(require('node:path').join(__dirname, '../../play-cards.js'), 'utf8'), S);
  const big = (n) => mk('play-ma-big-' + n, 'Maths::A', 'maths', { type: 'play', pid: 'ma-big-' + n }), mix = [mk('e1', 'Economics::A', 'econ'), big(1), big(2), mk('q1', 'Maths::A', 'maths'), mk('q2', 'Maths::A', 'maths')], ids = () => Array.from(S.window.A.playCards.spread(mix, now), (c) => c.id);
  assert.deepEqual(ids(), ['e1', 'play-ma-big-1', 'q1', 'q2', 'play-ma-big-2']);
  S.window.A.state.revlog = [{ c: 'play-ma-big-9', t: now - 1000, g: 2, q: 'new' }];
  assert.deepEqual(ids(), ['e1', 'q1', 'q2', 'play-ma-big-1', 'play-ma-big-2']);
  A.state.revlog = [];
  // a review never jumps over its exam
  const rc = { id: 'r', deck: 'Maths::A', subjectId: 'maths', topicId: 't1', queue: 'review', due: t0, ivl: 20, ease: 2.5 };
  for (let g = 1; g <= 3; g++) assert.ok(F.next(rc, g, now, true).ivl >= 21, 'a strong card seen in the last ten days is not asked for again');
  for (let g = 1; g <= 3; g++) assert.equal(F.next({ ...rc, ivl: 5 }, g, now, true).ivl <= 8, true, 'a weaker one comes once more');
  // further out, reviews land 2 to 9 days before the exam and are spread over those days
  A.focusExams = () => [{ subjectId: 'maths', date: key(30), topicIds: ['t1'] }];
  { const n = {}; for (let i = 0; i < 160; i++) { const v = F.next({ ...rc, id: 'play-card-' + i, ivl: 40 }, 2, now, true).ivl; n[v] = (n[v] || 0) + 1; } assert.deepEqual(Object.keys(n).map(Number), [21, 22, 23, 24, 25, 26, 27, 28]); assert.ok(Math.max(...Object.values(n)) < 45, JSON.stringify(n)); }
  // more new cards a day when your own number would not get through them a week before the exam
  { const was = A.state.cards; A.state.cards = Array.from({ length: 115 }, (_, i) => mk('n' + i, 'Maths::A', 'maths', { topicId: 't1' })); assert.equal(F.newLimit('Maths', null, now), 5); A.state.cards.length = 20; assert.equal(F.newLimit('Maths', null, now), 3); A.state.cardPrefs.newBy = { maths: 0 }; assert.equal(F.newLimit('Maths', null, now), 0); delete A.state.cardPrefs.newBy; A.state.cards = was; }
  assert.ok(F.next({ ...rc, topicId: 't3' }, 2, now, true).ivl > 40);
  A.focusExams = () => [{ subjectId: 'maths', date: key(2), topicIds: ['t1'] }];
  assert.ok(F.next(rc, 2, now, true).ivl > 40, 'no cap once the exam is too close');
  delete A.focusExams;
  // siblings: once one side is studied today, the other waits
  A.state.cards = [mk('a1', 'Economics::Elasticity', 'econ', { nid: 'n1' }), mk('a2', 'Economics::Elasticity', 'econ', { nid: 'n1' }), mk('a3', 'Economics::Elasticity', 'econ', { nid: 'n2' })];
  assert.equal(F.counts('Economics', now).new, 3);
  A.state.revlog = [{ c: 'a1', t: now - 1000, g: 2, q: 'new' }]; A.state.cards[0].queue = 'review'; A.state.cards[0].due = t0 + A.DAY;
  assert.equal(F.counts('Economics', now).new, 1);
  assert.equal(F.pick({ deck: '' }, now).id, 'a3');
  assert.equal(F.counts('Economics', now + A.DAY).new, 2, 'back the next day');
  A.state.revlog = [{ c: 'a1', t: now - 1000, g: 2, q: 'cram' }];
  assert.equal(F.counts('Economics', now).new, 2, 'a redo does not bury');
}
console.log('Today checks passed');
