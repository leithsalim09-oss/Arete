import {groups} from './atlas-data'
import {Folder,FolderOpen,FileText,Files,Search,Bookmark,PanelLeft,PanelRight,Plus,ChevronDown,ChevronRight,ArrowLeft,ArrowRight,Network,BookOpen,PenLine,Ellipsis,Link2,List,Hash,X,FilePlus2,FolderPlus,Settings2,CalendarDays,Maximize2,Minimize2,ChevronsUpDown,Download,Upload,Trash2,Check,Command,SquarePen,SquareTerminal,Expand,ArrowUpRight,ZoomIn,ZoomOut,Scan,CornerDownLeft,Lightbulb,CodeXml,Clock3,MoveRight,Save,Braces,RotateCcw,Layers,Copy,BookMarked,HelpCircle,Play,Square,Brain,Orbit,CarFront,Columns2,Pause,Rotate3d,MousePointer2,Sparkles,Minus,SlidersHorizontal,Palette,Activity,Focus,Eye,EyeOff,Move3d,SwatchBook} from 'lucide'
const icons={Folder,FolderOpen,FileText,Files,Search,Bookmark,PanelLeft,PanelRight,Plus,ChevronDown,ChevronRight,ArrowLeft,ArrowRight,Network,BookOpen,PenLine,Ellipsis,Link2,List,Hash,X,FilePlus2,FolderPlus,Settings2,CalendarDays,Maximize2,Minimize2,ChevronsUpDown,Download,Upload,Trash2,Check,Command,SquarePen,SquareTerminal,Expand,ArrowUpRight,ZoomIn,ZoomOut,Scan,CornerDownLeft,Lightbulb,CodeXml,Clock3,MoveRight,Save,Braces,RotateCcw,Layers,Copy,BookMarked,HelpCircle,Play,Square,Brain,Orbit,CarFront,Columns2,Pause,Rotate3d,MousePointer2,Sparkles,Minus,SlidersHorizontal,Palette,Activity,Focus,Eye,EyeOff,Move3d,SwatchBook}
export const A=window.A,esc=A.esc,$=(s,root=document)=>root.querySelector(s),all=(s,root=document)=>[...root.querySelectorAll(s)]
export const icon=(name,w=17)=>`<svg aria-hidden="true" width="${w}" height="${w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">${icons[name].map(([type,atts])=>'<'+type+' '+Object.entries(atts).map(([key,value])=>key+'="'+value+'"').join(' ')+'/>').join('')}</svg>`
export const btn=(name,act,title,more='')=>`<button type="button" class="vbtn" data-v="${act}" title="${esc(title)}" aria-label="${esc(title)}" ${more}>${icon(name)}</button>`
export const notes=()=>A.state.notes||(A.state.notes=[]),norm=t=>String(t||'').trim().toLowerCase()
export const byId=id=>notes().find(n=>n.id===id),byTitle=t=>notes().find(n=>norm(n.title)===norm(t))
export const uncode=t=>String(t||'').replace(/(```|~~~)[\s\S]*?\1|`[^`\n]*`/g,' ')
export const linksOf=n=>[...new Set(Array.from(uncode(n.body).matchAll(/\[\[([^\]#|\n]+)(?:[|#][^\]\n]*)?\]\]/g),m=>m[1].trim()))]
export const tagsOf=n=>[...new Set(Array.from(uncode(n.body).matchAll(/(?:^|[\s(])#([\p{L}\d_/-]+)/gu),m=>norm(m[1])))]
export const backlinksOf=n=>notes().filter(o=>o!==n&&linksOf(o).some(t=>norm(t)===norm(n.title)))
export const targets=n=>[...new Set(linksOf(n).map(byTitle).filter(o=>o&&o!==n))]
export const allTags=()=>{const tags=new Map();for(const n of notes())for(const t of tagsOf(n))tags.set(t,(tags.get(t)||0)+1);return [...tags].sort((a,b)=>a[0].localeCompare(b[0]))}
export const color=f=>groups.find(g=>g[0]===f)?.[1]||({'Economics':'#eab08d','Mathematics':'#91baf0','Computer Science':'#8fcdb9','Revision':'#bbb0e1','Daily':'#e0cb8e'}[f]||'#a4abb8')
export const edited=n=>{n.updated=Date.now();delete n.example}
export const unique=(base,id)=>{base=base.trim()||'Untitled';let title=base,k=2;while(notes().some(n=>n.id!==id&&norm(n.title)===norm(title)))title=base+' '+k++;return title}
export const make=(title,body='',folder='')=>{const n={id:A.uid(),title:unique(title||'Untitled'),body,folder,created:Date.now(),updated:Date.now()};notes().push(n);return n}

export const short=t=>t.replace(/\[\[([^\]|]+)\|([^\]]+)\]\]/g,'$2').replace(/[\[\]*`>#]/g,'').trim()
export const tag=t=>'<span class="vtag" data-v="tag" data-tag="'+esc(t)+'">#'+esc(t)+'</span>'
export function wiki(t,label){
 const hit=byTitle(t.split('#')[0])
 return `<span class="vwiki${hit?'':' unresolved'}" role="link" tabindex="0" data-v="wiki" data-target="${esc(t)}" aria-label="${esc((hit?'Open ':'Create ')+t)}">${esc(label||t)}</span>`
}
