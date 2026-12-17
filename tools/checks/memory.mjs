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

// Use the real connector handler with an in-memory row, without a cloud account.
import {briefTitle,connectorCopy} from '../../vault/src/memory.js'
import {makeHandler} from '../../supabase/functions/arete-mcp/index.ts'
state.notes.push(
  {id:'goals',title:'Goals',body:'#core\nGeneral essential'},
  {id:'outline',title:'Plan',body:'Course essential',tutorUse:'core:econ'},
  {id:'past',title:'Archived',body:'#lesson #econ\nWrong version',tutorUse:'superseded'},
  {id:'old',title:'Legacy',body:'Corrected lesson',tutorUse:'lesson:econ',created:now},
  {id:'long',title:'Long example',body:'#lesson #econ\n'+'working '.repeat(200)+'\n**Next check:** Retest surplus',created:now}
)
assert.equal(connectorCopy(A,state).notes.length,state.notes.length)
state.tutorBriefs={econ:{enabled:true,personal:false}}
const before=JSON.stringify(state)
const cloud=connectorCopy(A,state)
assert.equal(before,JSON.stringify(state))
assert.equal(cloud.notes.length,state.notes.length+1)
const view=cloud.notes.at(-1)
assert.equal(view.title,briefTitle(state.subjects[0]))
assert.match(view.body,/Course essential/)
assert.match(view.body,/Corrected lesson/)
assert.match(view.body,/Next check: Retest surplus/)
assert.doesNotMatch(view.body,/Wrong version|General essential|substitution|Likes diagrams|private note/)
const token='disposable'.repeat(4)
const handler=makeHandler({ARETE_TOKEN:token},async url=>Response.json(url.includes('ascent_inbox') ? [] : [{notes:cloud.notes}]))
const resp=await handler(new Request('https://test.invalid/'+token,{method:'POST',body:JSON.stringify({
  jsonrpc:'2.0',id:1,method:'tools/call',params:{name:'read_notes',arguments:{title:'Brain - Economics'}}
})}))
assert.equal((await resp.json()).result.content[0].text,'# Brain - Economics\n\n'+view.body)
state.tutorBriefs.econ.personal=true
assert.match(connectorCopy(A,state).notes.at(-1).body,/General essential/)
state.notes.push({id:'mine',title:'brain - economics',body:'Mine'})
assert.deepEqual(connectorCopy(A,state).notes,state.notes)
console.log('Connector scope, correction, late recap and title collision passed')
