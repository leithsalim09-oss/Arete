import {EditorState,StateField,StateEffect,Prec} from '@codemirror/state'
import {EditorView,Decoration,WidgetType,keymap,placeholder,drawSelection} from '@codemirror/view'
import {history,defaultKeymap,historyKeymap,indentWithTab} from '@codemirror/commands'
import {markdown,markdownKeymap} from '@codemirror/lang-markdown'
import {searchKeymap,highlightSelectionMatches} from '@codemirror/search'
import {syntaxHighlighting,defaultHighlightStyle} from '@codemirror/language'
import {autocompletion,completionKeymap,acceptCompletion} from '@codemirror/autocomplete'
import MarkdownIt from 'markdown-it'
import katex from 'katex'
import {A,esc,icon,notes,allTags,byTitle,norm,tag,wiki} from './common'
const math=s=>katex.renderToString(s,{throwOnError:false,trust:false,maxSize:8,maxExpand:500})
const pic='<img class="vchart" src="externality.svg" alt="A negative production externality leaves market output above the efficient level">'
const md=new MarkdownIt({html:false,breaks:true})
md.renderer.rules.image=(ts,i)=>ts[i].attrGet('src')==='externality.svg'?pic:esc(ts[i].content)
md.renderer.rules.link_open=(ts,i)=>{let url=ts[i].attrGet('href')||'';return /^(https?:|mailto:)/i.test(url)?'<a target="_blank" rel="noopener noreferrer" href="'+esc(url)+'">':'<a>'}
const parts=/\[\[([^\]|\n]+)(?:\|([^\]\n]+))?\]\]|(?<!\S)#([\p{L}\d_/-]+)|\$([^$\n]+)\$/gu
function rich(m){return m[1]?wiki(m[1],m[2]):m[3]?tag(m[3]):math(m[4])}
md.inline.ruler.before('link','brain',(state,silent)=>{
 const p=state.pos,src=state.src
 if(!'[$#'.includes(src[p]))return false
 parts.lastIndex=p
 const m=parts.exec(src)
 if(!m||m.index!==p)return false
 if(!silent){const t=state.push('brain','',0);t.content=rich(m)}
 state.pos+=m[0].length
 return true
})
md.renderer.rules.brain=(ts,i)=>ts[i].content
export function reading(src){
 let count=0
 return md.render(src).replace(/<blockquote>\s*<p>\[!(\w+)\]\s*([^<\n]*)/gi,(_,type,label)=>'<blockquote class="vcall"><p><strong>'+icon('Lightbulb',16)+' '+(label||type)+'</strong>').replace(/<li>\[([ xX])\] /g,(_,x)=>'<li class="vtask"><input type="checkbox" data-v="task" data-index="'+count+++'" '+(x===' '?'':'checked')+'> ')
}

class Piece extends WidgetType {
 constructor(html){super();this.html=html}
 eq(other){return this.html===other.html}
 toDOM(){const box=document.createElement('span');box.className='vpiece';box.innerHTML=this.html;return box}
 ignoreEvent(e){return !!e.target.closest('[data-v]')}
}
const changeFocus=StateEffect.define()
function formatted(state,focused){
 const doc=state.doc,sel=state.selection.main,rows=[]
 const hide=(from,to,html)=>{if(to>from)rows.push(Decoration.replace(html?{widget:new Piece(html)}:{}).range(from,to))}
 const mark=(from,to,cls)=>{if(to>from)rows.push(Decoration.mark({class:cls}).range(from,to))}
 let fence='',call=false
 for(let i=1;i<=doc.lines;i++){
   const {text,from,to}=doc.line(i),active=focused&&sel.from<=to&&sel.to>=from
   const line=name=>rows.push(Decoration.line({class:name}).range(from))
   if(/^(\s*)(```|~~~)/.test(text)){fence=fence?'':text.trim().slice(0,3);line('vpre vdelimiter');continue}
   if(fence){line('vpre');continue}
   if(!text){line('vblank');call=false;continue}
   if(!text.startsWith('>'))call=false
   let prefix=0,m
   if((m=text.match(/^(#{1,6})\s+/))){line('vheading vh'+m[1].length);prefix=m[0].length}
   else if((m=text.match(/^>\s*\[!(\w+)\]\s*/i))){line('vquote vtip');prefix=m[0].length;call=true;if(!active)hide(from,from+prefix,icon('Lightbulb',17));prefix=0}
   else if(/^>/.test(text)){line('vquote'+(call?' vtipbody':'')+(i===doc.lines||!doc.line(i+1).text.startsWith('>')?' vend':''));prefix=text[1]===' '?2:1}
   else if((m=text.match(/^(\s*)[-*+] \[([ xX])\] /))){line('vlist'+(m[2]===' '?'':' vdone'));if(!active)hide(from+m[1].length,from+m[0].length,'<input type="checkbox" aria-label="Toggle task" data-v="lineTask" data-line="'+i+'" '+(m[2]!==' '?'checked':'')+'> ')}
   else if((m=text.match(/^(\s*)[-*+] /))){line('vlist');if(!active)hide(from+m[1].length,from+m[0].length,'<span class="vbullet">•</span> ')}
   else if(text.startsWith('|'))line('vpre')
   if(prefix&&!active)hide(from,from+prefix)
   if(active)continue
   if(/^!\[.*\]\(externality.svg\)$/.test(text)){hide(from,to,pic);line('vfigure');continue}
   const tokens=/`([^`]+)`|\[\[([^\]|]+)(?:\|([^\]]+))?\]\]|(?<!\S)#([\p{L}\d_/-]+)|\$([^$]+)\$|\[(.+?)\]\((https?:\/\/[^\s)]+)\)|(\*\*|~~|\*)([^*~]+?)\8/gu
   for(const a of text.matchAll(tokens)){
    const l=from+a.index,r=l+a[0].length
    if(a[1]){hide(l,l+1);hide(r-1,r);mark(l+1,r-1,'vcode')}
    else if(a[2])hide(l,r,wiki(a[2],a[3]))
    else if(a[4])hide(l,r,tag(a[4]))
    else if(a[5])hide(l,r,math(a[5]))
    else if(a[6])hide(l,r,'<a href="'+esc(a[7])+'" target="_blank" rel="noopener noreferrer">'+esc(a[6])+'</a>')
    else if(a[8]){const k=a[8].length;hide(l,l+k);hide(r-k,r);mark(l+k,r-k,a[8]==='**'?'vstrong':a[8]==='*'?'vem':'vstrike')}
   }
 }
 return Decoration.set(rows,true)
}
const pretty=StateField.define({
 create:state=>({deco:formatted(state,false),focused:false}),
 update(v,tr){
 const e=tr.effects.find(x=>x.is(changeFocus)),focused=e?e.value:v.focused
 if(!e&&!tr.docChanged&&(!tr.selection||!focused))return v
 return {focused,deco:formatted(tr.state,focused)}
 },
 provide:f=>EditorView.decorations.from(f,v=>v.deco)
})
const choices=[['Heading','## '],['Subheading','### '],['Task','- [ ] '],['Bullet list','- '],['Numbered list','1. '],['Quote','> '],['Callout','> [!tip] Key idea\n> '],['Code block','```\n\n```'],['Table','| Term | Definition |\n| --- | --- |\n|  |  |'],['Equation','$x^2$'],['Link to note','[['],['Divider','---\n']]
function complete(ctx){
 const m=ctx.matchBefore(/\[\[[^\]\n]*$/),t=ctx.matchBefore(/#[\w/-]*$/),s=ctx.matchBefore(/^\s*\/[\w ]*$/)
 if(m){
 const q=m.text.slice(2), names=notes().filter(n=>norm(n.title).includes(norm(q))).map(n=>n.title)
 const options=names.map(label=>({label,type:'text',detail:byTitle(label).folder||'Notes',apply:applyLink(label)}))
 if(q.trim()&&!byTitle(q)) options.push({label:q,detail:'New link',apply:applyLink(q)})
 return {from:m.from+2,options,filter:false}
 }
 if(t)return {from:t.from+1,options:allTags().map(([label])=>({label,type:'keyword'}))}
 if(s)return {from:s.from+1,options:choices.map(([label,insert])=>({label,type:'keyword',apply(view,_,from,to){view.dispatch({changes:{from:from-1,to,insert},selection:{anchor:from-1+insert.length-(label==='Code block'?4:0)}})}}))}
 return null
}
function applyLink(label){return (view,_,from,to)=>{
 const end=view.state.sliceDoc(to,to+2)==="]]"?to+2:to
 view.dispatch({changes:{from,to:end,insert:label+']]'},selection:{anchor:from+label.length+2}})
}}
export function wrap(v,mark,end=mark){
 const {from,to}=v.state.selection.main,txt=v.state.sliceDoc(from,to)
 v.dispatch({changes:{from,to,insert:mark+txt+end},selection:{anchor:from+mark.length,head:to+mark.length},scrollIntoView:true})
 v.focus();return true
}
export function editor(parent,n,source,update){
 const mods=[history(),drawSelection(),highlightSelectionMatches(),markdown({addKeymap:false}),EditorView.lineWrapping,placeholder('Start writing, type / for commands or [[ to link a note…'),
 EditorView.contentAttributes.of({'aria-label':'Note body',spellcheck:'true'}),
 EditorView.theme({'&':{background:'transparent'},'.cm-scroller':{fontFamily:'inherit',overflow:'visible'},'&.cm-focused':{outline:'none'}},{dark:true}),
 autocompletion({override:[complete],activateOnTypingDelay:30,icons:false,tooltipClass:()=> 'vcompletion'}),
 Prec.highest(keymap.of([{key:'Tab',run:acceptCompletion},...completionKeymap,{key:'Mod-b',run:v=>wrap(v,'**')},{key:'Mod-i',run:v=>wrap(v,'*')},{key:'Mod-k',run:v=>wrap(v,'[[',']]')}])),
 keymap.of([...markdownKeymap,...defaultKeymap,...historyKeymap,...searchKeymap,indentWithTab]),
 EditorView.updateListener.of(u=>{if(u.docChanged)update(u.state.doc.toString())})]
 if(source)mods.push(syntaxHighlighting(defaultHighlightStyle))
 else mods.push(pretty,EditorView.focusChangeEffect.of((s,on)=>changeFocus.of(on)))
 return new EditorView({doc:n.body,parent,extensions:mods})
}
