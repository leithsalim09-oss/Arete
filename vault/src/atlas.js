import {neural} from './neural'
import {norm,notes,linksOf} from './common'
import {groups} from './atlas-data'
const kinds={subject:0,hub:1,topic:2,method:2,question:3,daily:4}
export function constellation(host,open){
 const all=notes(),names=new Map(),extra=[...new Set(all.map(n=>n.folder||'Unsorted'))].filter(f=>!groups.some(g=>g[0]===f))
 const subjects=groups.concat(extra.map((f,i)=>[f,['#d1cedf','#98c2ce','#edcd9f'][i%3],0,0]))
 const nodes=all.map((n,i)=>{
  const g=subjects.findIndex(s=>s[0]===(n.folder||'Unsorted'))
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
