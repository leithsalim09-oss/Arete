import assert from 'node:assert/strict'
import vm from 'node:vm'
import {readFileSync} from 'node:fs'
import {makeHandler} from '../../supabase/functions/arete-mcp/index.ts'

const token = 'test'.repeat(8)
let queue = [{id:7,kind:'note',payload:{title:'Reply',body:'new'}}]
const saved = {notes:[{title:'Reply',body:'old'}]}
const handler = makeHandler({ARETE_TOKEN:token,ARETE_USER_ID:'student'}, async url => {
  assert.match(url,/user_id=eq.student/)
  if (url.includes('ascent_inbox')) {
    assert.match(url,/kind=eq.note/)
    return Response.json(queue)
  }
  assert.match(url,/select=notes:data->notes,seen:data->inboxSeen/)
  return Response.json([saved])
})
async function read(title) {
  const res = await handler(new Request('https://example.invalid/'+token,{method:'POST',body:JSON.stringify({
    jsonrpc:'2.0',id:1,method:'tools/call',params:{name:'read_notes',arguments:{title}}
  })}))
  return (await res.json()).result.content[0].text
}
assert.equal(await read('Reply 2'),'# Reply 2\n\nnew')
let tick, saves=0, syncs=0, probes=0
const document={hidden:true}
const A={state:{},acts:{},brain:{create(){ }},save(){saves++},toast(){},
  sync:{signedIn:()=>true,syncedThisRun:true,s:{dirty:false},sync(){syncs++},
    async req(path, opt){
      if(opt?.method==='DELETE') queue=[]
      if(path.includes('kind=eq.note')) probes++
      return {ok:true,body:queue}
    }}}
vm.runInNewContext(readFileSync(new URL('../../inbox.js',import.meta.url),'utf8'),{
  window:{A},document,navigator:{onLine:true},location:{hash:''},
  setInterval(fn,ms){assert.equal(ms,5000);tick=fn}
})
await tick()
assert.equal(probes,0)
document.hidden=false
await tick()
assert.equal(syncs,1)
await A.inbox.pull()
await A.inbox.pull()
assert.equal(queue.length,1)
assert.equal(saves,1)
saved.seen=A.state.inboxSeen
saved.notes.push({title:'Reply 2',body:'new'})
assert.equal(await read(),'- Reply\n- Reply 2')
await A.inbox.pull(new Set(saved.seen))
assert.equal(queue.length,0)
assert.equal(await read('Reply 2'),'# Reply 2\n\nnew')
await tick()
assert.equal(syncs,1)
console.log('Brain queue, visibility, naming and acknowledgement checks passed')
