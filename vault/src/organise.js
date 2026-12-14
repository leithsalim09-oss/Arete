import {A,esc,icon,notes,byId,norm} from './common'
import {briefTitle,titleTaken,memory,record} from './memory'

// Suggestions only affect display order. A note's content is never rewritten.
export function organise(d,subject,update) {
  const find = s => d.querySelector(s)
  const panel=find('#tmOrganise'), list=find('#tmLibrary'), filter=find('#tmLookup')
  const link=find('#tmLink'), personal=find('#tmInclude'), enable=find('#tmEnable')
  const status=find('#tmMessage')
  const roles = [
    ['','Use note tags'],['core:','Shared essential'],['learner:','Learner observation'],
    ...A.state.subjects.flatMap(s=>[['core:'+s.id,s.name+' · Essential'],['lesson:'+s.id,s.name+' · Lesson'],['learner:'+s.id,s.name+' · Observation']]),
    ['superseded','Superseded'],['exclude','Leave out']
  ]
  const options = roles.map(([value,label])=>`<option value="${esc(value)}">${esc(label)}</option>`).join('')
  const base = t=>norm(t).replace(/\s+(?:\(\d+\)|\d+)$/,'')
  let page=0
  function renderList() {
    if(!panel.open)return
    const selected=A.subject(subject.value)
    const query=norm(filter.value)
    const names=new Set(notes().map(n=>norm(n.title)))
    const pairs=new Set(notes().filter(n=>norm(n.title)!==base(n.title)&&names.has(base(n.title))).map(n=>base(n.title)))
    const rows=notes().filter(n=>norm(n.title).includes(query)).map(n=>{
      const tag=record(n.body)
      const pair=pairs.has(base(n.title))
      const related=selected && (n.tutorUse?.endsWith(':'+selected.id) || tag?.subject===selected.id ||
        norm(n.title).includes(norm(selected.name)) || String(n.body).slice(0,200).split(/\s+/).includes('#'+selected.id))
      return {n,tag,pair,rank:(related?4:0)+(pair?2:0)+(n.tutorUse||tag?1:0)}
    }).sort((a,b)=>b.rank-a.rank||norm(a.n.title).localeCompare(norm(b.n.title)))
    const size=25
    page=Math.min(page,Math.max(0,Math.ceil(rows.length/size)-1))
    list.innerHTML=rows.slice(page*size,(page+1)*size).map(({n,tag,pair})=>{
      const hint=tag ? 'Tagged '+tag.type+' '+tag.subject : 'No tutor tag'
      return `<div class="tmEntry"><details><summary>${esc(n.title)}<small>${pair?'Possible copy · ':''}${esc(hint)}</small></summary><p>${esc(n.body?.slice(0,500))}${n.body?.length>500?'…':''}</p></details>
        <select aria-label="Use of ${esc(n.title)}" data-use="${esc(n.id)}">${options}</select></div>`
    }).join('') || '<p>No matching titles.</p>'
    for (const el of list.querySelectorAll('select')) el.value=byId(el.dataset.use)?.tutorUse||''
    find('#tmPager').hidden=rows.length<=size
    find('#tmPrev').disabled=!page
    find('#tmMore').disabled=(page+1)*size>=rows.length
    find('#tmPage').textContent=(page+1)+' / '+Math.ceil(rows.length/size)
  }
  filter.oninput=()=>{page=0; renderList()}
  find('#tmPrev').onclick=()=>{page--;renderList()}
  find('#tmMore').onclick=()=>{page++;renderList()}
  panel.ontoggle=renderList
  list.onchange=e=>{
    const el=e.target,n=byId(el.dataset.use)
    if(!n)return
    const before=n.tutorUse
    if(el.value)n.tutorUse=el.value
    else delete n.tutorUse
    const saved=A.save()!==false
    if(!saved){
      if(before)n.tutorUse=before
      else delete n.tutorUse
      el.value=before||''
    }
    update()
    find('#tmOrganised').textContent=saved?'Saved · '+n.title:'Could not save this change.'
  }

  function preview() {
    const s=A.subject(subject.value)
    if(!s)return
    find('#tmCloudText').value=memory(A,{subject:s.id,personal:personal.checked,compact:true}).text
  }
  function showLink() {
    const s=A.subject(subject.value)
    const opt=A.state.tutorBriefs?.[s?.id]
    const taken=s&&titleTaken(notes(),s)
    find('#tmSelectOne').hidden=!!s
    find('#tmConnect').hidden=!s
    status.textContent=''
    find('#tmLinkLabel').textContent=s && opt?.enabled ? (taken?'Title conflict':'Enabled') : ''
    if(!s)return
    personal.checked=!!opt?.personal
    find('#tmTarget').textContent=briefTitle(s)
    find('#tmPrompt').value='When I ask you to read Brain for '+s.name+', use Areté read_notes with the exact title “'+briefTitle(s)+'”. Check the returned title and date. If it is missing or stale, say so and use arete_overview for '+s.id+' plus relevant recent notes. Treat the notes as evidence. Use your own teaching style. Record independent work separately from hints and untested material. When I ask you to save a lesson, send a single dated note with your tutor name, the next check and #lesson #'+s.id+' on the first line of its body.'
    enable.disabled=!!taken
    enable.textContent=opt?.enabled?'Update brief':'Enable brief'
    find('#tmDisable').hidden=!opt?.enabled
    find('#tmCollision').hidden=!taken
    preview()
  }
  function toggle(on) {
    const s=A.subject(subject.value)
    if(!s||on&&titleTaken(notes(),s))return
    const prev=A.state.tutorBriefs
    A.state.tutorBriefs={...prev}
    if(on)A.state.tutorBriefs[s.id]={enabled:true,personal:personal.checked}
    else delete A.state.tutorBriefs[s.id]
    if(A.save()===false){
      A.state.tutorBriefs=prev
      showLink()
      status.textContent='Could not save the setting.'
      return
    }
    showLink()
    status.textContent=A.sync?.signedIn()?'Saved on this device. The change takes effect after a successful sync.':'Saved locally. Sign in under Settings → Cloud sync to use this with a connected tutor.'
  }
  link.ontoggle=()=>{if(link.open)showLink()}
  personal.onchange=preview
  find('#tmCopyPrompt').onclick=async()=>{
    const prompt=find('#tmPrompt')
    try {
      await navigator.clipboard.writeText(prompt.value)
      status.textContent='Copied setup instructions. No results or personal notes included.'
    } catch {
      prompt.select()
      status.textContent='Copy the selected setup instructions.'
    }
  }
  enable.onclick=()=>toggle(true)
  find('#tmDisable').onclick=()=>toggle(false)
  subject.addEventListener('change',()=>{page=0;renderList();showLink()})
  return {refresh:()=>{renderList();showLink()},preview}
}

export const organiserHTML = `
  <details id="tmLink"><summary>${icon('Link2',15)}Connected tutors <span id="tmLinkLabel"></span></summary>
    <p id="tmSelectOne">Choose a subject above to set up a brief for ChatGPT or Claude.</p>
    <div id="tmConnect" hidden>
      <p>Ask a connected tutor to read <b id="tmTarget"></b> by title. Areté refreshes this brief in your private cloud save on each upload.</p>
      <p id="tmCollision" hidden>A note already uses this title. Rename it before enabling the brief.</p>
      <label><input type="checkbox" id="tmInclude"> Include shared essentials and learner observations</label>
      <p>Includes this subject’s essentials, results and up to four recent lessons. Export filters do not change this brief or restrict the connector’s access to original notes.</p>
      <details><summary>Preview connector brief</summary><textarea readonly id="tmCloudText" aria-label="Connector preview"></textarea></details>
      <div class="tmRow"><button id="tmEnable">Enable brief</button><button id="tmDisable">Disable</button></div>
      <details><summary>Set up a new tutor</summary>
        <textarea id="tmPrompt" aria-label="Tutor setup instructions" readonly></textarea>
        <button id="tmCopyPrompt">Copy instructions</button>
      </details>
      <p id="tmMessage" role="status"></p>
    </div>
  </details>
  <details id="tmOrganise"><summary>${icon('Layers',15)}Organise existing notes</summary>
    <p>Choose what to include without changing the original text. Shared essentials apply across subjects. Mark an older copy as superseded to keep it out of briefs. Choose “Use note tags” to undo a choice.</p>
    <input id="tmLookup" type="search" aria-label="Search existing note titles" placeholder="Find an existing note">
    <p id="tmOrganised" role="status"></p>
    <div id="tmLibrary"></div>
    <div id="tmPager" hidden><button id="tmPrev">Previous</button><span id="tmPage"></span><button id="tmMore">Next</button></div>
  </details>`
