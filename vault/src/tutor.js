import {organise,organiserHTML} from './organise'
import {A,esc,icon,make,notes} from './common'
import {memory,record} from './memory'

export function tutor(root,openNote,refresh,download) {
  const d = document.createElement('dialog')
  d.id = 'tutor'
  d.setAttribute('aria-labelledby','tutorTitle')
  root.append(d)
  const find = s => d.querySelector(s)
  const subjects = A.state.subjects.map(s=>'<option value="'+esc(s.id)+'">'+esc(s.name)+'</option>').join('')
  d.innerHTML = `
    <header><div><small>BRAIN &nbsp; / &nbsp; LEARNING HISTORY</small><h2 id="tutorTitle">Tutor memory</h2></div>
    <button aria-label="Close" id="tmClose">${icon('X')}</button></header>
    <div class="tmBody">
      <div class="tmRow"><select aria-label="Subject" id="tmSubject"><option value="">All subjects</option>${subjects}</select>
      <select aria-label="Brief length" id="tmLength"><option value="brief">Quick brief</option><option value="full">Full history</option></select></div>
      <div id="tmStats"></div>
      <p id="tmLimit"></p>
      <div class="tmRow"><button id="tmCopy">${icon('Copy',15)}Copy for tutor</button><button id="tmDownload">${icon('Download',15)}Download .md</button></div>
      <details id="tmShow"><summary>Review what you’ll share</summary>
      <label><input type="checkbox" id="tmPersonal" checked> Include shared essentials and learner observations</label>
      <textarea readonly id="tmPreview" aria-label="Tutor brief"></textarea></details>
      ${organiserHTML}
      <p id="tmStatus" role="status"></p>
      <div class="tmRow tmSplit"><h3>Your notes</h3><button id="tmAdd">${icon('Plus',15)}Add memory</button></div>
      <form hidden>
        <div class="tmRow"><select id="tmType" aria-label="Note type"><option value="lesson">Lesson</option><option value="learner">Learner note</option><option value="core">Essential</option></select>
        <select id="tmTag" aria-label="Note subject"><option value="">General</option>${subjects}</select></div>
        <input required maxlength="85" id="tmTitle" aria-label="Note title" placeholder="Topic or title">
        <textarea required maxlength="60000" id="tmText" aria-label="Note content"></textarea>
        <p>Use [[links]] to connect this to another note. It saves in Brain and follows your usual sync settings.</p>
        <div class="tmRow"><button type="submit">Save to Brain</button><button id="tmCancel" type="button">Cancel</button></div>
      </form>
      <input type="search" id="tmFind" placeholder="Filter lessons by keyword" aria-label="Filter lessons in the brief">
      <div id="tmList"></div>
      <details><summary>Using ChatGPT or Claude</summary>
      <p>Paste the brief into a new chat or attach the Markdown file. A connected tutor can also use read_notes and arete_overview, then send a lesson with add_note. Open Areté and sync before switching tutors.</p>
      <p>Otherwise paste the tutor’s summary into Add memory. Start a note body with #lesson #econ, #lesson #maths, #lesson #cs or #learner on its own line to include it. Use #core for a shared essential or #core #econ for an Economics essential. Organise existing notes takes priority over tags. Copies already shared stay with the recipient.</p></details>
    </div>`
  const form = find('form'), type = find('#tmType'), tag = find('#tmTag'), title = find('#tmTitle'), body = find('#tmText')
  const subject = find('#tmSubject'), length = find('#tmLength'), personal = find('#tmPersonal'), search = find('#tmFind')
  const status = find('#tmStatus'), preview = find('#tmPreview')
  let changed = false
  const library=organise(d,subject,update)
  function update() {
    const full = length.value === 'full'
    const m = memory(A,{subject:subject.value,full,personal:personal.checked,search:search.value})
    preview.value = m.text
    status.textContent = ''
    find('#tmStats').innerHTML = m.summary.map(s=>`<div><span>${esc(s.name)}</span><strong>${s.score === 'unrated' ? '—' : s.score}</strong><span>${s.rated} / ${s.total} rated</span></div>`).join('')
    find('#tmLimit').textContent = (full ? 'All topics and matching records.' : 'Selected topics, essentials, up to 6 lessons and 3 observations.')+' '+m.text.length.toLocaleString('en-GB')+' characters. Nothing is sent automatically to a chat.'
    library.preview()
    const list = [...m.core,...m.profiles,...m.lessons]
    find('#tmList').innerHTML = list.length ? list.map(({n,info})=>`<button data-note="${esc(n.id)}">${icon(info.type==='core'?'Bookmark':info.type==='learner'?'Brain':'BookOpen',16)}<span>${esc(n.title)}</span>${icon('ChevronRight',15)}</button>`).join('') :
      '<p>'+(search.value ? 'No matching lessons.' : 'Add a learner note about how you think, or save a lesson from a tutor. Other notes stay out of this brief.')+'</p>'
  }
  const draft = () => !form.hidden && (title.value.trim() || body.value.trim())
  const canLeave = () => !draft() || confirm('Discard this unsaved memory?')
  d.oncancel = e=>{if(!canLeave())e.preventDefault()}
  d.onclose = ()=>{d.remove(); if(changed && root.isConnected)refresh()}
  find('#tmClose').onclick = ()=>{if(canLeave())d.close()}
  for (const el of [subject,length,personal,search]) el.oninput = update
  find('#tmCopy').onclick = async()=>{
    try {
      await navigator.clipboard.writeText(preview.value)
      status.textContent = 'Copied. Paste into your tutor chat.'
    } catch {
      find('#tmShow').open = true
      preview.select()
      status.textContent = 'Copy the selected text to share it.'
    }
  }
  find('#tmDownload').onclick = ()=>download('Arete-Brain-'+A.dayKey()+'.md',preview.value)
  find('#tmList').onclick = e=>{
    const el = e.target.closest('[data-note]')
    if (el && canLeave()) { changed=false; d.close(); openNote(el.dataset.note) }
  }
  function hint() {
    body.placeholder = type.value==='core' ? 'A lasting goal, important context or subject priority for future chats.' : type.value === 'learner' ?
      'What matters to you? How do you approach problems? Which explanations or examples help you most?' :
      'Paste your tutor’s summary, or write what you covered, what you did alone, where you needed help and what to check next.'
  }
  function reset() { form.reset(); form.hidden=true; find('#tmAdd').hidden=false }
  find('#tmCancel').onclick = ()=>{if(canLeave())reset()}
  find('#tmAdd').onclick = ()=>{
    find('#tmAdd').hidden=true
    form.hidden=false
    tag.value=subject.value
    hint()
    title.focus()
  }
  type.onchange = ()=>{if(type.value==='learner')tag.value='';hint()}
  form.onsubmit = e=>{
    e.preventDefault()
    const parsed = record(body.value)
    if (parsed) {
      type.value = parsed.type
      if (parsed.subject && A.subject(parsed.subject)) tag.value = parsed.subject
    }
    const content = parsed?.text || body.value.trim()
    if (!title.value.trim() || !content) return
    if ((type.value==='lesson' && !tag.value) || (parsed?.subject && !tag.value)) {
      tag.focus()
      tag.setCustomValidity('Choose a subject for this lesson.')
      tag.reportValidity()
      return
    }
    const text = '#'+type.value+(tag.value?' #'+tag.value:'')+'\n\n'+content
    const duplicate = notes().find(n=>n.body===text)
    if (duplicate && !confirm('This memory already exists. Save another copy?')) return
    const label = type.value==='core'?'Essential':type.value==='learner'?'Learner':'Lesson'
    const note = make(label+' · '+A.dayKey()+' · '+title.value.trim(),text,A.subject(tag.value)?.name || 'Learner')
    if (A.save()===false) {
      notes().splice(notes().indexOf(note),1)
      status.textContent='Could not save. Keep this draft open and free up storage.'
      return
    }
    changed=true
    if(subject.value && tag.value && subject.value!==tag.value)subject.value=tag.value
    search.value=''
    if(type.value!=='lesson')personal.checked=true
    library.refresh()
    reset()
    update()
    status.textContent='Saved to Brain.'
  }
  form.oninput=()=>tag.setCustomValidity('')
  update()
  library.refresh()
  d.showModal()
}
