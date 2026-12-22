// Run with node tools/checks/papers-s.cjs. Checks the S paper (papers.js): A* questions only, every sub-topic covered.
const assert = require('node:assert/strict');
const subs = ['Chain rule', 'Product rule', 'Quotient rule', 'Mixed and proving'];
let n = 0;
const mk = (topicId, subtopic, r, marks) => ({ id: 'q' + (++n), subjectId: 'maths', topicId, subtopic, r, marks, type: 'exam' });
const questions = [];
subs.forEach((s, i) => { for (let k = 0; k < 6; k++) questions.push(mk('t1', s, i === 3 ? 1800 + k : 1900 + k * 40, 5)); });
for (let k = 0; k < 10; k++) questions.push(mk('t1', 'Chain rule', 1500 + k * 20, 5));
questions.push(mk('t1', 'Chain rule', 2300, 5)); // beyond-spec stretch, never in S
const A = { routes: {}, acts: {}, ui: {}, state: { questions, prefs: {} }, esc: (s) => String(s),
  qx: { rowMarks: () => 1, notReady: () => 0 }, qRating: (q) => q.r, qMarks: (q) => q.marks, fmtOf: () => 'exam',
  qPool: (f) => questions.filter((q) => q.subjectId === f.subjectId && (!f.topicId || q.topicId === f.topicId) && (!f.sub || q.subtopic === f.sub)),
  topic: (id) => ({ topic: { name: id === 't1' ? '1.7.3 Product, quotient and chain rules' : '1.2.0 Something' }, subject: { id: 'maths' } }),
  subtopicsFor: (name) => (/^1\.7\.3/.test(name) ? subs : null), topicCap: (id) => (id === 't1' ? 'S' : 'A'),
  gradeFor: (r) => (r >= 1900 ? 'A*' : 'A'), topicNow: () => ({ r: 1500 }) };
global.window = { A };
global.localStorage = { getItem: () => null, setItem() {}, removeItem() {} };
require('../../papers.js');

for (let i = 0; i < 30; i++) {
  const p = A.paperPlan({ subjectId: 'maths', topicIds: ['t1'], marks: 50, grade: 'S' });
  assert.equal(p.rank, 'S');
  assert.deepEqual([...new Set(p.qs.map((q) => q.subtopic))].sort(), subs.slice().sort(), 'every sub-topic is in the paper');
  assert.ok(p.qs.every((q) => q.r < 2250), 'no beyond-spec questions');
  assert.ok(p.qs.every((q) => q.r >= 1900 || q.subtopic === 'Mixed and proving'), 'only A* questions, except a sub-topic with none');
  assert.equal(p.qs.filter((q) => q.subtopic === 'Mixed and proving').length, 1, 'a stand-in is used once, not to pad');
  assert.deepEqual(p.sCover.missing, ['Mixed and proving']);
  assert.ok(p.marks >= 48 && p.marks <= 52, 'full length: ' + p.marks);
}
// short of A* marks: shorter paper, never padded with easier questions
const short = A.paperPlan({ subjectId: 'maths', topicIds: ['t1'], marks: 100, grade: 'S' });
assert.ok(short.qs.every((q) => q.r >= 1900 || q.subtopic === 'Mixed and proving'));
assert.ok(short.marks < 100);
// a mixed pick with a topic capped at A: only the uncapped topic has to be covered
questions.push(mk('t2', 'Other thing', 1600, 5));
const mixed = A.paperPlan({ subjectId: 'maths', topicIds: ['t1', 't2'], marks: 25, grade: 'S' });
assert.ok(mixed.qs.every((q) => q.topicId === 't1'));
// other grades are unchanged: an A* paper still uses its ladder
const astar = A.paperPlan({ subjectId: 'maths', topicIds: ['t1'], marks: 25, grade: 'A*' });
assert.equal(astar.sCover, null);
console.log('papers-s ok');
