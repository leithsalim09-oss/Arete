import {neural} from './neural'
import {norm,notes,linksOf} from './common'
import {mapGroup} from './map-group'
import {groups} from './atlas-data'
const kinds={subject:0,hub:1,topic:2,method:2,question:3,daily:4}
export function constellation(host,open){
 const all=notes(),names=new Map(),labels=all.map(mapGroup)
 // Reuse vacant cortical regions before wrapping colours and positions.
 // Region 7 belongs to the nervous system and is hidden in brain-only mode.
 const active=new Set(labels),subjects=groups.slice()
 const free=groups.flatMap(([name],i)=>i<7&&!active.has(name)?[i]:[])
 for(const name of [...active].sort()){
   if(groups.some(g=>g[0]===name))continue
   const slot=free.shift()??subjects.length
   subjects[slot]=[name,...groups[slot%7].slice(1)]
 }
 const nodes=all.map((n,i)=>{
  const g=subjects.findIndex(s=>s[0]===labels[i])
  const node={n,i,title:n.title,g,t:kinds[n.kind]??2,adj:new Set(),jitter:(Math.sin(i*421)+1)/2}
  names.set(norm(n.title),node)
  return node
 })
 const edges=[]
 for(const a of nodes)for(const name of linksOf(a.n)){
   const b=names.get(norm(name))
   if(!b||b===a||a.adj.has(b))continue
   a.adj.add(b);b.adj.add(a);edges.push({a,b})
 }
 for(const p of nodes){
   if(!p.n.kind) p.t=p.n.folder==='Daily'?4:p.adj.size>=8?0:p.adj.size>=3?1:2
   p.deg=p.adj.size;p.rank=(p.t===0?200:p.t===1?45:p.t===4?-20:0)+p.deg+p.jitter
 }
 return neural(host,nodes,edges,subjects,open)
}
