import {constellation} from './atlas'
let releaseMap=null,visual=''
import {A,esc,$,all,norm,icon,btn,notes,byId,byTitle,linksOf,targets,tagsOf,backlinksOf,allTags,color,make,edited,unique,short,uncode} from './common'

import {editor,reading,wrap} from './edit'
import {graph} from './map'
import {zipSync,strToU8} from 'fflate'

let companion='',peekTimer,peekTarget
let root,cm,tabs=[],current,tabMode='live',left='files',right='back',collapsed=new Set(),query='',view='note',group='',searchGraph,saveTimer,updateTimer,dirty=false
let v,trail=[],pointer=-1,foldL=false,foldR=false,mobile='',focus=false,resizeT
const historyStates=new Map()
const db=()=>A.state.brainWorkspace||(A.state.brainWorkspace={folders:[],trash:[],stars:[]})
const star=n=>db().stars.includes(n.id),folders=()=>[...new Set([...notes().map(n=>n.folder),...db().folders].filter(Boolean))].sort()
const toast=s=>A.toast(s)
const isPhone=()=>innerWidth<1010
function persist(){
 clearTimeout(saveTimer)
 if(!dirty)return
 const ok=A.save()!==false
 dirty=!ok
 const el=$('#vsave')
 if(el)el.innerHTML=ok?icon('Check',14)+' Saved locally':'Unable to save'
}
function save(n){
 if(n)edited(n)
 dirty=true
 clearTimeout(saveTimer)
 saveTimer=setTimeout(persist,350)
 const el=$('#vsave')
 if(el)el.textContent='Saving…'
}
window.addEventListener('pagehide',persist)
document.addEventListener('visibilitychange',()=>{if(document.hidden)persist()})
function tidy(){
 releaseMap?.();releaseMap=null
 const tools=$('#vformat')
 if(tools)tools.hidden=true
 hidePeek()
 clearTimeout(updateTimer)
 if(cm){if(current&&byId(current.id))historyStates.set(current.id,{state:cm.state,mode:tabMode,body:cm.state.doc.toString(),top:$('#vscroll')?.scrollTop||0});cm.destroy();cm=null}
}
function close(){
 if(!root)return
 hidePeek();tidy();persist();root=null;companion='';historyStates.clear()
 $('#vdialog')?.close()
}

A.vaultView={render(){A.prepareNotes();return '<div id="vault"></div>'},mount(q,args){
  visual=q.view||'';root=$('#vault');v=db();tabs=(v.tabs||[]).filter(byId);collapsed=new Set(v.collapsed||[])
  const id=args[0]==='graph'?args[1]:args[0]
  const n=byId(id)||byId(v.last)||notes()[0]
  mobile='';focus=false
  foldL=args[0]==='graph'
  trail=[];pointer=-1
  root.innerHTML=`<header class="vtop"><div class="vbrand"><a href="#/" title="Back to Areté" aria-label="Areté home"></a><span>/</span><b>Brain</b></div><div id="vtabs"></div><div class="vtools">${btn('Search','switch','Quick switcher (Ctrl O)')}${btn('Command','commands','Command palette (Ctrl P)')}${btn('PanelRight','right','Toggle connections')}</div></header>
  <div class="vdesk"><div class="vscrim" data-v="dismiss"></div><aside id="vleft"></aside><div class="vgrip" data-resize="L"></div><section class="vcenter"></section><div class="vgrip" data-resize="R"></div><aside id="vright"></aside></div>
  <div class="vstatus"></div>
  <div id="vformat" hidden><button title="Bold" data-format="**"><strong>B</strong></button><button title="Italic" data-format="*"><i>I</i></button><button title="Strikethrough" data-format="~~"><s>S</s></button><button title="Inline code" data-format="&#96;">${icon('CodeXml',16)}</button><button title="Link selection" data-format="link">${icon('Link2',16)}</button><button title="Move selection to a new linked note" data-format="extract">${icon('SquarePen',15)} Extract note</button></div><input id="vimport" hidden type="file" multiple accept=".md,.markdown,.txt">
  `
  logo();enhancements();root.onclick=click
  root.onkeydown=ev=>{if(ev.key==='Enter'&&ev.target.matches('[role=link][data-v]')){ev.preventDefault();ev.target.click()}}
  root.oncontextmenu=ev=>{const hit=ev.target.closest('[data-folderrow],[data-file]');if(hit){ev.preventDefault();const n=byId(hit.dataset.file);if(n){open(n.id);actions()}else folderMenu(hit.dataset.folderrow)}}
  $('#vimport').onchange=importNotes
  open(n?.id,args[0]==='graph'?'graph':'note',true,false)
  if(q.focus==='title')rename()
}}
A.closeVault=close
function logo(){
 $('.vbrand a').innerHTML='<svg width="26" height="26" viewBox="0 0 40 40">'+Array.from({length:12},(_,i)=>'<path fill="currentColor" d="M18 1h4l-1 14h-2z" transform="rotate('+i*30+' 20 20)"/>').join('')+'</svg>Areté'
 requestAnimationFrame(()=>{if(root){layout();drawMap();cm?.requestMeasure()}})
}
function layout(){
 const width=innerWidth
 if(!byId(companion)||current?.id===companion||view==='graph')companion=''
 if(!isPhone()){
   const l=Math.round(Math.min(width*.285,Math.max(218,v.L||Math.min(322,Math.max(238,width*.193)))))
   const r=Math.round(Math.min(width-(foldL?0:l)-395,Math.max(252,companion?(v.compare||((width-l)*.46)):(v.R||Math.min(355,Math.max(268,width*.215))))))
   root.style.setProperty('--vl',l+'px');root.style.setProperty('--vr',r+'px')
 }else{root.style.removeProperty('--vl');root.style.removeProperty('--vr')}

 root.className=[foldL||focus?'noLeft':'',foldR||focus||view==='graph'?'noRight':'',mobile?'pop'+mobile:''].join(' ')
}
function open(id,mode='note',push=true,url=true){
 tidy()
 current=byId(id)||null
 if(current){
  if(!tabs.includes(id))tabs.push(id)
  v.last=id
  if(push&&(trail[pointer]?.id!==id||trail[pointer]?.mode!==mode)){trail.splice(pointer+1);trail.push({id,mode});pointer=trail.length-1}
  if(current.folder)collapsed.delete(current.folder)
 }
 if(view==='graph'&&mode==='note'&&!isPhone())foldL=false
 if(view!=='graph'&&mode==='graph')foldL=true
 v.tabs=tabs;view=mode;mobile=''
 if(url)history.replaceState(null,'','#/brain'+(view==='graph'?'/graph':'')+(current?'/'+encodeURIComponent(id):'')+(visual&&view==='graph'?'?view='+visual:''))
 layout();renderTabs();renderLeft();renderCenter();renderRight();status();save()
}
function renderTabs(){
 $('#vtabs').innerHTML='<div class="vtablist">'+tabs.map(id=>byId(id)).filter(Boolean).map(n=>`<div class="vtab ${current===n&&view==='note'?'chosen':''}"><button data-v="open" data-id="${esc(n.id)}">${icon('FileText',15)}<span>${esc(n.title)}</span></button>${btn('X','close','Close '+n.title,'data-id="'+esc(n.id)+'"')}</div>`).join('')+(view==='graph'?`<div class="vtab chosen"><button data-v="graph">${icon('Network',15)}Graph view</button>${btn('X','ungraph','Close graph')}</div>`:'')+'</div>'+btn('Plus','new','New note (Ctrl N)')
 $('.vtab.chosen')?.scrollIntoView({block:'nearest',inline:'nearest'})
}
function status(){
 const words=(current?.body.trim().match(/\S+/g)||[]).length
 $('.vstatus').innerHTML=`<span>${icon('Layers',14)} ${notes().length} notes</span><span class="vspacer"></span>${view==='note'&&current?`<span>${backlinksOf(current).length} backlinks</span><span>${words} words</span><span>${current.body.length} characters</span>`:''}<span id="vsave">${dirty?'Saving…':icon('Check',14)+' Saved locally'}</span>`
}
function file(n,excerpt=''){
 return `<button class="vfile ${n===current?'vselected':''}" draggable="true" data-file="${esc(n.id)}" data-id="${esc(n.id)}" data-v="open" title="${esc(n.title)}">${icon('FileText',15)}<span>${esc(n.title)}${excerpt?'<small>'+esc(excerpt)+'</small>':''}</span>${star(n)?icon('Bookmark',13):''}</button>`
}
function matches(q){
 const words=norm(q).split(/\s+/).filter(Boolean)
 return notes().filter(n=>words.every(w=>w.startsWith('#')?tagsOf(n).includes(w.slice(1)):norm([n.title,n.body,n.folder].join(' ')).includes(w))).sort((a,b)=>Number(norm(b.title).includes(norm(q)))-Number(norm(a.title).includes(norm(q)))||b.updated-a.updated)
}
function files(){
 const list=$('#vfiles')
 if(!list)return
 const sorted=notes().slice().sort((a,b)=>a.title.localeCompare(b.title))
 if(left==='search'){
 const res=matches(query)
 list.innerHTML=`<div class="vcaps">${res.length} results</div>`+res.map(n=>file(n,short(n.body.split('\n').find(l=>query&&norm(l).includes(norm(query)))||n.folder||'Notes').slice(0,90))).join('')
 }else if(left==='stars')list.innerHTML=sorted.filter(star).map(n=>file(n)).join('')||'<p class="vempty">Bookmark a note to keep it here.</p>'
 else if(left==='tags')list.innerHTML=allTags().map(([t,c])=>`<button class="vrow" data-v="tag" data-tag="${esc(t)}">${icon('Hash',15)}${esc(t)}<small>${c}</small></button>`).join('')||'<p class="vempty">Type # followed by a tag in any note.</p>'
 else{
 list.innerHTML=folders().map(f=>{
 const ns=sorted.filter(n=>n.folder===f),shut=collapsed.has(f)
 return `<div data-drop="${esc(f)}" style="--fc:${color(f)}"><button class="vrow vfolder" data-folderrow="${esc(f)}" data-v="folder">${icon(shut?'ChevronRight':'ChevronDown',14)}${icon(shut?'Folder':'FolderOpen',17)}<span>${esc(f)}</span><small>${ns.length}</small></button>${shut?'':'<div class="vbranch">'+(ns.map(n=>file(n)).join('')||'<button data-v="inside" data-f="'+esc(f)+'">+ New note</button>')+'</div>'}</div>`
 }).join('')+sorted.filter(n=>!n.folder).map(n=>file(n)).join('')
 }
 list.ondragstart=e=>{const el=e.target.closest('[data-file]');if(el)e.dataTransfer.setData('application/x-arete-note',el.dataset.file)}
 list.ondragover=e=>{if(e.dataTransfer.types.includes('application/x-arete-note')){e.preventDefault();all('.vtarget').forEach(d=>d.classList.remove('vtarget'));e.target.closest('[data-drop]')?.classList.add('vtarget')}}
 list.ondragend=()=>all('.vtarget').forEach(d=>d.classList.remove('vtarget'))
 list.ondrop=e=>{e.preventDefault();const n=byId(e.dataTransfer.getData('application/x-arete-note'));if(n)move(n,e.target.closest('[data-drop]')?.dataset.drop||'')}
}
function renderLeft(){
 const modes=[['files','Files','Files'],['search','Search','Search notes'],['stars','Bookmark','Bookmarks'],['tags','Hash','Tags']]
 $('#vleft').innerHTML=`<div class="vrail">${modes.map(([key,i,t])=>btn(i,'section',t,`data-left="${key}" aria-pressed="${key===left}"`)).join('')}<span class="vspacer"></span>${btn('PanelLeft','left','Toggle files')}</div>
 <div class="vtreehead"><strong>${modes.find(x=>x[0]===left)[2]}</strong><i class="vspacer"></i>${btn('FilePlus2','new','New note')}${btn('FolderPlus','folderNew','New folder')}</div>
 ${left==='search'?'<input class="vinput" type="search" id="vq" aria-label="Search notes" placeholder="Search titles, text, #tags" value="'+esc(query)+'">':''}
 <div id="vfiles"></div>
 <div class="vsidebottom"><a class="atswitch" href="#/brain/graph?view=neural">${icon('Brain')}Neural view ${icon('ArrowUpRight',13)}</a><button class="vrow ${view==='graph'?'vselected':''}" data-v="graph">${icon('Network')}Graph view<small>⌘ G</small></button><button class="vrow" data-v="daily">${icon('CalendarDays')}Daily note</button></div>
 <div class="vvault"><button data-v="vault">${icon('Layers',18)} ${'Areté vault'} ${icon('ChevronsUpDown',14)}</button>${btn('Settings2','vault','Vault options')}</div>`
 files()
 if($('#vq'))$('#vq').oninput=e=>{query=e.target.value;files()}
}
function renderCenter(){
 const n=current,graphing=view==='graph'
 const title=graphing?'Graph view':n?.title||'Brain'
 $('.vcenter').innerHTML=`<div class="vnav">${btn('PanelLeft','left','Show files','data-showleft')}${btn('ArrowLeft','prev','Previous note',pointer<=0?'disabled':'')}${btn('ArrowRight','next','Next note',pointer>=trail.length-1?'disabled':'')}
 <div class="vpath">${!graphing&&n?.folder?'<span>'+esc(n.folder)+'</span>'+icon('ChevronRight',13):''}<b>${esc(title)}</b>${graphing?'<span class="atcount"></span>':''}</div>
 ${!graphing&&n?btn('Bookmark','star',star(n)?'Remove bookmark':'Bookmark note','aria-pressed="'+star(n)+'"')+btn(tabMode==='read'?'PenLine':'BookOpen','read',tabMode==='read'?'Edit note':'Reading view (Ctrl E)'):''}
 ${btn(focus?'Minimize2':'Maximize2','focus','Toggle focus mode')}${btn('Ellipsis','more','More options')}</div><div id="vscroll"></div>`
 const pane=$('#vscroll')
 if(graphing&&!notes().length){
 pane.innerHTML='<div class="vzero"><h1>Brain</h1><p>Create a note to start your graph.</p><button data-v="new">Create note</button></div>';return
 }
 if(graphing && visual!=='links'){
 pane.className='vglobal';pane.innerHTML='<div id="atlasmap"></div>'
 return
 }
 if(graphing){
 pane.className='vglobal';pane.innerHTML=`<div class="vfilters"><input class="vinput" type="search" placeholder="Find in graph" aria-label="Find in graph"><select aria-label="Filter graph by folder"><option value="">All folders</option>${folders().map(f=>'<option '+(f===group?'selected':'')+'>'+esc(f)+'</option>').join('')}</select><a class="atlaunch" aria-label="Explore sample vault" title="Explore sample vault" href="?atlas#/brain/graph">${icon('Network',15)} <span>Explore sample vault</span></a></div><div id="vmap"></div>`
 $('.vfilters input').oninput=e=>searchGraph?.(norm(e.target.value))
 $('.vfilters select').onchange=e=>{group=e.target.value;drawMap()}
 return
 }
 if(!n){pane.innerHTML='<div class="vzero"><h1>Brain</h1><button data-v="new">Create a note</button><button data-v="switch">Open a note</button><button data-v="import">Import Markdown</button></div>';return}
 pane.innerHTML=`<article class="vpage"><input aria-label="Note title" id="vtitle" value="${esc(n.title)}" placeholder="Untitled"><div id="vbody" class="${tabMode}"></div></article>`
 const titleEl=$('#vtitle')
 titleEl.onblur=()=>commitTitle(n,titleEl)
 titleEl.onkeydown=e=>{if(e.key==='Escape'){titleEl.value=n.title;titleEl.blur()}else if(e.key==='Enter'){e.preventDefault();titleEl.blur();cm?.focus()}}
 if(tabMode==='read')$('#vbody').innerHTML=reading(n.body)
 else{
  cm=editor($('#vbody'),n,tabMode==='source',body=>{
    n.body=body;save(n)
    clearTimeout(updateTimer)
    updateTimer=setTimeout(()=>{if(root&&n===current){renderRight();status();if(left!=='files')files()}},240)
  })
  const last=historyStates.get(n.id)
  if(last&&last.mode===tabMode&&last.body===n.body){cm.setState(last.state);pane.scrollTop=last.top}
 }
}
function drawMap(){
 if(!root)return
 if($('#atlasmap')&&!releaseMap)releaseMap=constellation($('#atlasmap'),current?.id,id=>open(id),visual)
 if($('#vmap'))searchGraph=graph($('#vmap'),current?.id,false,id=>open(id),norm($('.vfilters input').value),group)
 if($('#vlocal')&&current)graph($('#vlocal'),current.id,true,id=>open(id))
}
function renderRight(){
 const el=$('#vright'),n=current
 if(companion&&byId(companion)&&view==='note'&&n)return renderCompanion(el,byId(companion))
 delete el.dataset.open
 if(!n||view==='graph'){el.innerHTML='';drawMap();return}
 const back=backlinksOf(n),out=targets(n)
 const tabs=[['back','Link2','Backlinks'],['out','ArrowUpRight','Outgoing'],['outline','List','Outline']]
 const refs=right==='back'?back:out
 const lines=n.body.split('\n')
 let content
 if(right==='outline'){
 content=lines.map((l,i)=>{const h=l.match(/^(#{1,6})\s+(.+)/);return h?`<button data-v="jump" data-line="${i+1}" style="padding-left:${(h[1].length-1)*10+8}px" class="vrow">${esc(short(h[2]))}</button>`:''}).join('')||'<p class="vempty">Add headings with ## to build an outline.</p>'
 }else{
 content=refs.map(o=>{
 const from=right==='back'?o:n,to=right==='back'?n:o
 const l=from.body.split('\n').find(a=>norm(a).includes('[['+norm(to.title)))||''
 return `<button class="vref" data-v="open" data-id="${esc(o.id)}"><strong>${icon('FileText',14)}${esc(o.title)}</strong><span>${esc(short(l).slice(0,132))}</span></button>`
 }).join('')
 if(right==='out')content+=linksOf(n).filter(t=>!byTitle(t)).map(t=>'<button class="vrow" data-v="wiki" data-target="'+esc(t)+'">+ '+esc(t)+'</button>').join('')
 if(!content)content='<p class="vempty">'+(right==='back'?'Notes linking here will appear here.':'Type [[ to link another note.')+'</p>'
 if(right==='back'){
 const mentions=notes().filter(o=>o!==n&&!back.includes(o)&&norm(uncode(o.body)).includes(norm(n.title)))
 if(mentions.length)content+='<details><summary>Unlinked mentions · '+mentions.length+'</summary>'+mentions.map(o=>file(o)).join('')+'</details>'
 }
 }
 el.innerHTML=`<div class="vlocaltitle">${icon('Network',16)} Local graph<i class="vspacer"></i>${btn('Expand','graph','Open full graph')}</div><div id="vlocal"></div>
 <div class="vlinkshead">${tabs.map(([k,i,t])=>`<button title="${t}" aria-label="${t}" data-v="refs" data-right="${k}" aria-pressed="${right===k}">${icon(i,16)}${k===right?t+(k!=='outline'?'<small>'+refs.length+'</small>':''):''}</button>`).join('')}</div><div class="vrefs">${content}</div>`
 drawMap()
}

function commitTitle(n,el){
 const old=n.title,next=unique(el.value.replace(/[\[\]|#]/g,' ').trim()||old,n.id)
 el.value=next
 if(old===next)return
 n.title=next
 for(const o of notes()){
 const body=o.body.replace(/(```|~~~)[\s\S]*?\1|`[^`\n]*`|\[\[([^\]#|\n]+)([|#][^\]\n]*)?\]\]/g,(whole,code,title,tail)=>title&&norm(old)===norm(title)?'[['+next+(tail||'')+']]':whole)
 if(body!==o.body){o.body=body;edited(o);historyStates.delete(o.id)}
 }
 save(n);files();renderTabs();renderRight();$('.vpath b').textContent=next
 if(cm&&cm.state.doc.toString()!==n.body)cm.dispatch({changes:{from:0,to:cm.state.doc.length,insert:n.body}})
 if(tabMode==='read')$('#vbody').innerHTML=reading(n.body)
}
function rename(){const input=$('#vtitle');input?.focus();input?.select()}
function fresh(title='Untitled',folder=current?.folder||'',body=''){
 const n=make(title,body,folder);tabMode='live';left='files';open(n.id)
 if(title==='Untitled')rename();else cm?.focus()
 return n
}
function move(n,f){
 n.folder=f;collapsed.delete(f);save(n);files();if(n===current){tidy();renderCenter();renderRight()}
}
function mode(m){
 const top=$('#vscroll').scrollTop
 tidy();tabMode=m;renderCenter();$('#vscroll').scrollTop=top
}
function jump(num){
 mobile='';layout()
 if(!cm)mode('live')
 if(!cm)return
 const line=cm.state.doc.line(Math.min(num,cm.state.doc.lines))
 cm.dispatch({selection:{anchor:line.from},scrollIntoView:true});cm.focus()
}
function link(t){
 const [target,heading]=t.split('#'),n=target.trim()?byTitle(target):current
 if(n)open(n.id)
 else fresh(target.trim())
 if(heading){
 const i=current.body.split('\n').findIndex(l=>/^#+ /.test(l)&&norm(l.replace(/^#+ /,''))===norm(heading))
 if(i>=0)jump(i+1)
 }
}
function showSearch(q){
 query=q;left='search';focus=false;foldL=false;mobile=isPhone()?'Left':'';layout();renderLeft();$('#vq').focus()
}
function pop(title,items,search=false){
 hidePeek()
 $('#vdialog')?.close()
 const d=document.createElement('dialog')
 d.id='vdialog';d.ariaLabel=title
 d.innerHTML=`<div class="vpophead">${search?icon('Search')+'<input autocomplete="off" placeholder="'+esc(title)+'" aria-label="'+esc(title)+'">':'<strong>'+esc(title)+'</strong>'}<button aria-label="Close">${icon('X')}</button></div><div class="vitems"></div>`
 document.body.appendChild(d)
 const box=$('.vitems',d),input=$('input',d)
 let pos=0,list
 function draw(){
 const q=input?.value.trim()||''
 list=typeof items==='function'?items(q):items.filter(x=>norm(x[1]).includes(norm(q)))
 pos=0
 box.innerHTML=list.map(([i,t,fn,k],j)=>`<button data-i="${j}" class="${!j?'vchosen':''}">${icon(i)}<span>${esc(t)}</span>${k?'<small>'+esc(k)+'</small>':''}</button>`).join('')||'<p class="vempty">No results</p>'
 }
 function use(i){if(list[i]){d.close();list[i][2]()}}
 d.onclick=e=>{if(e.target===d||e.target.closest('.vpophead button'))d.close();const i=e.target.closest('[data-i]');if(i)use(+i.dataset.i)}
 d.onkeydown=e=>{if(e.key==='Enter'&&e.target===input){e.preventDefault();use(pos)}
 if(['ArrowUp','ArrowDown'].includes(e.key)&&list.length){e.preventDefault();pos=(pos+(e.key==='ArrowDown'?1:-1)+list.length)%list.length;const a=all('[data-i]',d);a.forEach((x,i)=>x.classList.toggle('vchosen',i===pos));a[pos].scrollIntoView({block:'nearest'});if(!input)a[pos].focus()}}
 d.onclose=()=>d.remove()
 if(input)input.oninput=draw
 draw();d.showModal();(input||$('button[data-i]',d))?.focus()
}
function ask(label,init,fn){
 const d=document.createElement('dialog');d.id='vdialog'
 d.innerHTML='<form class="vpophead"><input aria-label="'+esc(label)+'" placeholder="'+esc(label)+'" value="'+esc(init)+'" maxlength="100" required><button>Save</button></form>'
 document.body.append(d)
 d.onclose=()=>d.remove();d.onclick=e=>{if(e.target===d)d.close()}
 $('form',d).onsubmit=e=>{e.preventDefault();const s=$('input',d).value.trim();if(s){d.close();fn(s)}}
 d.showModal();$('input',d).select()
}
function switcher(){
 pop('Find or create a note',q=>[...matches(q).slice(0,60).map(n=>['FileText',n.title,()=>open(n.id),n.folder]),...(q&&!byTitle(q)?[['Plus','Create “'+q+'”',()=>fresh(q)]]:[])],true)
}
function folderNew(f='',after){
 ask(f?'Rename folder':'New folder',f,next=>{
 if(folders().some(a=>norm(a)===norm(next)&&a!==f))return toast('That folder already exists')
 if(f){notes().filter(n=>n.folder===f).forEach(n=>{n.folder=next;edited(n)});v.folders=v.folders.filter(a=>a!==f)}
 v.folders.push(next);collapsed.delete(next);left='files';save();renderLeft()
 if(after)after(next);else if(f){tidy();renderCenter();renderRight()}
 })
}
function folderMenu(f){
 pop(f,[['FilePlus2','New note here',()=>fresh('Untitled',f)],['PenLine','Rename folder',()=>folderNew(f)],['Trash2','Remove folder and keep notes',()=>{v.folders=v.folders.filter(a=>a!==f);notes().filter(n=>n.folder===f).forEach(n=>{n.folder='';edited(n)});save();open(current?.id)}]])
}
function remove(n){
 v.trash.unshift(n);A.state.notes=notes().filter(o=>n!==o);tabs=tabs.filter(t=>t!==n.id);historyStates.delete(n.id);trail=[];pointer=-1
 open(tabs.at(-1)||notes()[0]?.id);toast('Moved to trash')
}
function actions(){
 if(!current||view==='graph')return vault()
 const n=current
 pop(n.title,[['PenLine','Rename note',rename,'F2'],['SquarePen','Live preview',()=>mode('live'),tabMode==='live'?'✓':''],['CodeXml','Markdown source',()=>mode('source'),tabMode==='source'?'✓':''],['BookOpen','Reading view',()=>mode('read'),tabMode==='read'?'✓':''],['PanelRight','Open a note beside this one',()=>compare()],['Folder','Move to folder',()=>pop('Move note',[['Folder','Vault root',()=>move(n,'')],...folders().map(f=>['Folder',f,()=>move(n,f)]),['FolderPlus','New folder',()=>folderNew('',f=>move(n,f))]])],['Copy','Duplicate note',()=>fresh(n.title,n.folder,n.body)],['Download','Export Markdown',()=>download(safe(n.title)+'.md',n.body)],['Trash2','Move to trash',()=>remove(n)]])
}
function vault(){
 const list=[['Upload','Import Markdown files',()=>$('#vimport').click()],['Download','Export vault as ZIP',exportAll],['Command','Commands & shortcuts',commands],['Trash2','Restore from trash',()=>pop('Restore a note',v.trash.map(n=>['RotateCcw',n.title,()=>{n.title=unique(n.title);notes().push(n);v.trash=v.trash.filter(o=>o!==n);open(n.id)},n.folder])),String(v.trash.length)]]
 list.push(['Network','Linked notes graph',()=>{location.hash='#/brain/graph?view=links'}])
 list.push(['BookOpen','Classic editor',()=>{location.hash='#/brain/'+(current?.id||'')+'?classic=1'}])
 pop('Areté vault',list)
}
function commands(){
 pop('Type a command',[
 ['FilePlus2','New note',()=>fresh(),'Ctrl N'],['Search','Quick switcher',switcher,'Ctrl O'],['Search','Search all notes',()=>showSearch(''),'Ctrl ⇧ F'],['FolderPlus','Create folder',()=>folderNew()],['CalendarDays','Open daily note',daily],['Network','Graph view',()=>open(current?.id,'graph'),'Ctrl G'],['Maximize2','Toggle focus mode',toggleFocus],['Layers','Vault options',vault],['Upload','Import Markdown',()=>$('#vimport').click()],['Download','Export vault',exportAll],
 ...(view==='note'&&current?[['BookOpen','Toggle reading view',()=>mode(tabMode==='read'?'live':'read'),'Ctrl E'],['CodeXml','Toggle Markdown source',()=>mode(tabMode==='source'?'live':'source')],['Bookmark','Toggle bookmark',bookmark],['PenLine','Rename note',rename,'F2'],['Link2','Insert link',()=>{if(!cm)mode('live');wrap(cm,'[[',']]')},'Ctrl K'],['PanelRight','Open a note beside this one',()=>compare()],['List','Note options',actions]]:[])
 ],true)
}
function safe(s){return s.replace(/[\\/:*?"<>|]/g,'-').replace(/^\.+$/,'note')||'note'}
function download(name,content){
 const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([content],{type:name.endsWith('.zip')?'application/zip':'text/markdown'}));a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),2000)
}
async function exportAll(){
 const files=Object.create(null)
 for(const n of notes()){
 const path=(n.folder?safe(n.folder)+'/':'')+safe(n.title)
 let dest=path+'.md',k=1;while(files[dest])dest=path+' '+(++k)+'.md'
 files[dest]=strToU8(n.body)
 if(n.body.includes('](externality.svg)'))files[(n.folder?safe(n.folder)+'/':'')+'externality.svg']=new Uint8Array(await (await fetch('externality.svg')).arrayBuffer())
 }
 download('Arete-notes.zip',zipSync(files))
}
async function importNotes(e){
 const fs=[...e.target.files].filter(f=>/\.(md|txt|markdown)$/i.test(f.name))
 if(!fs.length)return
 try{
 const data=await Promise.all(fs.map(async f=>[f.name.replace(/\.(md|txt|markdown)$/i,''),await f.text()]))
 const add=data.map(([title,text])=>make(title,text,'Imported'))
 save();persist()
 if(dirty){A.state.notes=notes().filter(n=>!add.includes(n));return toast('Not enough local space to import these files')}
 if(root){open(add[0].id);toast(add.length+' imported')}
 }catch{toast('Could not read those files')}
 e.target.value=''
}
function daily(){
 const day=new (typeof NativeDate==='function'?NativeDate:Date)().toLocaleDateString('sv-SE')
 if(byTitle(day))open(byTitle(day).id)
 else fresh(day,'Daily','## Today\\n\\n- [ ] \\n\\n## Reflections\\n'.replaceAll('\\n','\n'))
}
function bookmark(){
 if(!current)return
 if(star(current))v.stars=v.stars.filter(id=>id!==current.id);else v.stars.push(current.id)
 save();files()
 const b=$('[data-v="star"]');if(b){b.setAttribute('aria-pressed',star(current));b.title=star(current)?'Remove bookmark':'Bookmark note';b.ariaLabel=b.title}
}
function toggleFocus(){focus=!focus;mobile='';layout();drawMap()}
function closeTab(id){
 tabs=tabs.filter(t=>t!==id);v.tabs=tabs;save()
 if(current?.id===id)open(tabs.at(-1))
 else renderTabs()
}
function step(delta){
 let dest=pointer+delta
 while(trail[dest]&&!byId(trail[dest].id))dest+=delta
 if(trail[dest]){pointer=dest;open(trail[dest].id,trail[dest].mode,false)}
}
function toggleSide(side){
 focus=false
 if(isPhone())mobile=mobile===side?'':side
 else if(side==='Left')foldL=!foldL;else foldR=!foldR
 layout();drawMap()
}
function click(e){
 const el=e.target.closest('[data-v]');if(!el)return
 const d=el.dataset
 hidePeek()
 if(e.shiftKey&&(d.v==='open'||d.v==='wiki')){
 const ref=d.id||byTitle(d.target?.split('#')[0])?.id
 if(ref&&ref!==current?.id&&view==='note'){e.preventDefault();compare(ref);return}
 }
 switch(d.v){
 case 'compare':compare();break
 case 'endCompare':companion='';mobile='';layout();renderRight();break
 case 'swap':{const id=companion;companion=current.id;open(id);break}
 case 'left':toggleSide('Left');break
 case 'right':if(view==='graph'){foldR=false;open(current?.id);if(isPhone())toggleSide('Right')}else toggleSide('Right');break
 case 'dismiss':mobile='';layout();break
 case 'focus':toggleFocus();break
 case 'graph':open(current?.id,'graph');break
 case 'ungraph':open(current?.id);break
 case 'prev':step(-1);break
 case 'next':step(1);break
 case 'open':open(d.id);break
 case 'close':closeTab(d.id);break
 case 'section':if(d.left==='search')showSearch('');else{left=d.left;renderLeft()}break
 case 'tag':showSearch('#'+d.tag);break
 case 'wiki':link(d.target);break
 case 'jump':jump(+d.line);break
 case 'new':fresh();break
 case 'inside':fresh('Untitled',d.f);break
 case 'folderNew':folderNew();break
 case 'folder':{const f=d.folderrow;if(collapsed.has(f))collapsed.delete(f);else collapsed.add(f);v.collapsed=[...collapsed];save();files();break}
 case 'daily':daily();break
 case 'star':bookmark();break
 case 'more':actions();break
 case 'vault':vault();break

 case 'refs':right=d.right;renderRight();break
 case 'read':mode(tabMode==='read'?'live':'read');break
 case 'switch':switcher();break
 case 'commands':commands();break
 case 'import':$('#vimport').click();break
 case 'lineTask':case 'task':{
 const lines=current.body.split('\n')
 const i=d.line?+d.line-1:lines.map((l,i)=>/^\s*(?:[-*+]|\d+\.) \[[ xX]\] /.test(l)?i:-1).filter(i=>i>=0)[+d.index]
 if(i==null)return
 lines[i]=lines[i].replace(/\[[ xX]\]/,el.checked?'[x]':'[ ]')
 if(cm){const line=cm.state.doc.line(i+1);cm.dispatch({changes:{from:line.from,to:line.to,insert:lines[i]}})}
 else{current.body=lines.join('\n');save(current)}
 break
 }
 }
}
window.addEventListener('resize',()=>{if(root){clearTimeout(resizeT);resizeT=setTimeout(()=>{if(root){if(!isPhone())mobile='';layout();drawMap()}},120)}})
window.addEventListener('keydown',e=>{
 if(!root?.isConnected||document.querySelector('dialog[open]')||e.isComposing)return
 if(e.key==='Escape'&&$('#atlasmap .atreplay[aria-pressed=true]')){
 e.preventDefault();e.stopImmediatePropagation();$('.atreplay').click();return
 }
 if(e.key==='/'&&$('#atlasmap')&&!e.target.closest('input,textarea,[contenteditable]')){
 e.preventDefault();e.stopImmediatePropagation();$('.atsearch input').focus();return
 }
 const key=e.key.toLowerCase(),mod=e.ctrlKey||e.metaKey
 const action=mod?({o:switcher,p:commands,n:()=>fresh(),s:persist,g:()=>open(current?.id,view==='graph'?'note':'graph'),e:()=>{if(current&&view==='note')mode(tabMode==='read'?'live':'read')},f:e.shiftKey?()=>showSearch(''):null})[key]:
 key==='f2'?rename:key==='escape'&&(mobile||focus)?()=>{focus=false;mobile='';layout();drawMap()}:null
 if(action){e.preventDefault();e.stopImmediatePropagation();action()}
},true)



function compare(id){
 if(!id)return pop('Open beside this note',q=>matches(q).filter(n=>n!==current).map(n=>['FileText',n.title,()=>compare(n.id),n.folder]),true)
 companion=id;mobile=isPhone()?'Right':'';focus=foldR=false
 layout();renderRight()
}
function renderCompanion(el,n){
 if(el.dataset.open===n.id&&el.dataset.version===String(n.updated))return
 el.dataset.open=n.id;el.dataset.version=n.updated
 el.innerHTML=`<div class="vlocaltitle">${icon('BookOpen')}Reference<span class="vspacer"></span>${btn('Files','compare','Change reference')}${btn('ArrowRight','swap','Swap with editor')}${btn('X','endCompare','Close reference')}</div><div class="vreading read"><h1>${esc(n.title)}</h1>${reading(n.body)}</div>`
 all('input',el).forEach(x=>{x.disabled=true;x.removeAttribute('data-v')})
}
function hidePeek(){
 clearTimeout(peekTimer);peekTarget=null;$('#vpeek')?.remove()
}
function enhancements(){
 for(const edge of all('[data-resize]',root)){
  const side=edge.dataset.resize,which=side==='L'?'#vleft':'#vright'
  edge.onpointerdown=e=>{
   e.preventDefault();edge.setPointerCapture(e.pointerId)
   const w=$(which).offsetWidth,x=e.clientX,key=side==='R'&&companion?'compare':side
   edge.onpointermove=event=>{v[key]=w+(event.clientX-x)*(side==='L'?1:-1);layout()}
   edge.onlostpointercapture=()=>{edge.onpointermove=null;save();drawMap()}
  }
  edge.ondblclick=()=>{delete v[side==='R'&&companion?'compare':side];layout();save();drawMap()}
 }
 root.onpointerover=e=>{
  if(e.pointerType!=='mouse'||e.target.closest('#vpeek'))return
  const target=e.target.closest('.vwiki,.vref')
  if(!target||target===peekTarget)return
  hidePeek();peekTarget=target
  const n=target.dataset.id?byId(target.dataset.id):byTitle(target.dataset.target?.split('#')[0])
  if(!n)return
  peekTimer=setTimeout(()=>{
   if(!target.isConnected||!root||$('dialog[open]'))return
   const r=target.getBoundingClientRect(),popup=document.createElement('div')
   popup.id='vpeek'
   const line=n.body.split('\n').find(l=>l.trim()&&!/^[#>!]/.test(l))||''
   popup.innerHTML=`<div>${icon('FileText',15)} ${esc(n.title)}</div><p>${esc(short(line).slice(0,185))}</p><small>Shift + click to open beside</small>`
   root.append(popup)
   popup.style.left=Math.min(innerWidth-popup.offsetWidth-12,Math.max(12,r.x))+'px'
   popup.style.top=(innerHeight-r.bottom>popup.offsetHeight+16?r.bottom+8:r.top-popup.offsetHeight-8)+'px'
  },460)
 }
 root.onpointerout=e=>{if(peekTarget&&!peekTarget.contains(e.relatedTarget))hidePeek()}
 root.addEventListener('scroll',()=>{hidePeek();$('#vformat').hidden=true},true)
}


function selectionTools(){
 const bar=$('#vformat')
 if(!bar)return
 bar.hidden=true
 if(!cm?.hasFocus||cm.state.selection.main.empty||isPhone())return
 const {from,to}=cm.state.selection.main
 const a=cm.coordsAtPos(from),b=cm.coordsAtPos(to)
 if(!a||!b||a.top<95||a.top>innerHeight-28)return
 bar.hidden=false
 const mid=a.top===b.top?(a.left+b.left)/2:a.left+68
 bar.style.left=Math.max(8,Math.min(innerWidth-bar.offsetWidth-8,mid-bar.offsetWidth/2))+'px'
 bar.style.top=(a.top-49)+'px'
 bar.onmousedown=e=>e.preventDefault()
 bar.onclick=e=>{
 const kind=e.target.closest('button')?.dataset.format
 if(!kind)return
 bar.hidden=true
 if(kind==='extract'){
 const note=current,chunk=cm.state.sliceDoc(from,to).trim()
 if(!chunk)return
 ask('Name the new note',short(chunk.split('\n')[0]).slice(0,44),name=>{
 if(!cm||current!==note)return
 const target=make(name.replace(/[\[\]|#]/g,' '),chunk,note.folder)
 cm.dispatch({changes:{from,to,insert:'[['+target.title+']]'},selection:{anchor:from+target.title.length+4}})
 files();status();compare(target.id)
 })
 }else if(kind==='link')wrap(cm,'[[',']]')
 else wrap(cm,kind)
 }
}
let selectFrame
document.addEventListener('selectionchange',()=>{
 if(!root||!cm)return
 cancelAnimationFrame(selectFrame)
 selectFrame=requestAnimationFrame(selectionTools)
})
