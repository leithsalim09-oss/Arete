// Run with node tools/checks/bounty.cjs. No real saves or browser storage.
const assert = require('node:assert/strict');
const A = { routes: {} };
global.window = { A };
require('../../util.js');
require('../../bounty.js');

const ago = days => new Date(2026, 3, 2 - days, 12).getTime();
const subjects = [
  { id: 'maths', name: 'Maths', topics: [{id:'a'}, {id:'b'}] },
  { id: 'cs', name: 'Comp Sci', topics: [{id:'c'}] }
];
const empty = A.bountyHistory({subjects}, ago(0));
assert.equal(empty.days.at(-1), 0);
assert.equal(empty.topics.length, 3);

const state = {
  subjects,
  papers: [
    { topicId:'a', ts:ago(6), matchIds:['first','second'], got:9, marks:12,
      qres:[{topicId:'a',got:2,marks:3}, {topicId:'b',got:4,marks:6}, {topicId:'a',got:3,marks:3}] },
    { topicId:'b', ts:ago(7), matchId:'old', qres:[{got:6,marks:7}] },
    { topicId:'a', ts:ago(30), got:8, marks:10 }
  ],
  matches: [
    {id:'first',topicId:'a',ts:ago(6),source:'paper',correct:2},
    {id:'second',topicId:'b',ts:ago(6),correct:1},
    {id:'old',topicId:'b',ts:ago(7),correct:1},
    {topicId:'c',ts:ago(0),source:'ranked',correct:3,n:5},
    {topicId:'a',ts:ago(89),source:'manual',correct:2,n:3},
    {topicId:'c',ts:ago(90),correct:7,n:10},
    {topicId:'a',ts:ago(500),correct:9,n:11},
    {topicId:'a',ts:ago(-1),correct:5},
    {topicId:'deleted',ts:ago(0),correct:5}
  ]
};
const copy = structuredClone(state);
const {topics, subjects: results, days} = A.bountyHistory(state, ago(0));
assert.deepEqual(state, copy);
assert.deepEqual(topics.map(t => t.days.at(-1)), [24, 10, 10]);
assert.deepEqual(results.map(s => s.days.at(-1)), [34, 10]);
assert.equal(days.at(-1), 44);
assert.deepEqual([7,30,90].map(n => days.at(-1) - days.at(-1-n)), [12,18,28]);
days.forEach((v, i) => {
  assert.equal(v, topics.reduce((sum,t) => sum + t.days[i], 0));
  assert.equal(v, results.reduce((sum,s) => sum + s.days[i], 0));
});
console.log('Bounty checks passed');
