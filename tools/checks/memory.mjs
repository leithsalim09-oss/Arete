import assert from 'node:assert/strict'
import {memory,record} from '../../vault/src/memory.js'

const now = Date.now()
const state = {
  subjects:[{id:'econ',name:'Economics',topics:[{id:'a',name:'Supply'},{id:'b',name:'Trade'}]},
            {id:'maths',name:'Maths',topics:[{id:'c',name:'Integration'}]}],
  notes:[
    {title:'Secret',body:'A private note about #lesson #econ'},
    {title:'Learner',body:'#learner\nLikes diagrams'},
    {title:'Lesson · Econ',body:'#lesson #econ\r\nCheck subsidy incidence'},
    {title:'Lesson · Maths',body:'#lesson #maths\nNeeds practice with substitution'}
  ],
  matches:[{ts:now,topicId:'a',n:4,sessionScore:0.625,source:'ranked'}],
  papers:[{ts:now,qres:[{topicId:'a',got:1,marks:4},{topicId:'c',got:6,marks:6}]}],
  cards:[{id:'card',topicId:'a'}],
  revlog:[{c:'card',t:now,g:0},{c:'card',t:now-30*86400000,g:3},{c:'card',t:now,q:'cram',g:1}]
}
const A = {state,DAY:86400000,dayKey:()=> 'today',subjectRating:()=>null,
  topicNow:id=>id==='a'?{n:3,r:1460.8,rd:87,last:now}:{n:0,r:1200}}
const snapshot = JSON.stringify(state)
const brief = memory(A,{subject:'econ',full:true,personal:false}).text
assert.match(brief,/1461.*63%.*1\/4 marks.*Again 1\/1/)
assert.match(brief,/Trade · unrated/)
assert.match(brief,/Check subsidy incidence/)
assert.doesNotMatch(brief,/Secret|diagrams|substitution|6\/6 marks/)
assert.equal(JSON.stringify(state),snapshot)
assert.equal(record('Title\n#lesson #econ\nTest'),null)
assert.match(memory(A,{search:'SUBSIDY'}).text,/Likes diagrams/)
assert.doesNotMatch(memory(A,{search:'SUBSIDY'}).text,/substitution/)
state.notes.push(...Array.from({length:10},(_,i)=>({title:'Log '+i,body:'#lesson #econ\nEntry',created:i+1})))
assert.match(memory(A).text,/Log 9/)
assert.doesNotMatch(memory(A).text,/Log 1 /)
assert.match(memory(A,{full:true}).text,/Log 1 /)
console.log('Brain memory checks passed')
