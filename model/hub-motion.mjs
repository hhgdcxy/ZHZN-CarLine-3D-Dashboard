// Evaluate exactly the same FN-60 transforms used by Three.js. No drivers or scripts needed at playback.
import {writeFileSync} from 'node:fs'
import {createLayout} from '../src/layout.js'
import {readLine} from '../src/simulation.js'
import {HUB_FROM,HUB_TO} from '../src/fastening.js'

const w=createLayout(),cell=w.cells[0][5]
const count=428,frames=Array.from({length:count},(_,i)=>i+1)
const sample=frame=>cell.pose(readLine(75+HUB_FROM+(frame-1)/(count-1)*(HUB_TO-HUB_FROM)),0,true)
sample(1)
const objs=[],lookup=new Map(),nodes=[]
const vals=o=>[...o.position.toArray(),o.rotation.x,o.rotation.y,o.rotation.z,...o.scale.toArray().map(k=>o.visible?k:0)]
cell.root.traverse(o=>{
  if(o.userData.fx||o.userData.shadow||o.userData.sign||o.userData.scan||o.userData.lamps||o.userData.ring)return
  const id=objs.length
  lookup.set(o,id);objs.push(o)
  nodes.push([lookup.get(o.parent)??-1,o.userData.asset||'',o.userData.paint||'',vals(o)])
})
const samples=objs.map(()=>Array.from({length:9},()=>[]))
for(const frame of frames){
  sample(frame)
  objs.forEach((o,i)=>vals(o).forEach((v,d)=>samples[i][d].push(+v.toFixed(9))))
}
const streams=[],bindings=[],dedup=new Map()
samples.forEach((channels,i)=>channels.forEach((v,d)=>{
  if(v.every(n=>n===v[0]))return
  const pairs=[]
  for(let j=0;j<v.length;j++){
    if(j>0&&j<v.length-1&&v[j]===v[j-1]&&v[j]===v[j+1])continue
    pairs.push([j+1,v[j]])
  }
  const key=JSON.stringify(pairs)
  if(!dedup.has(key)){dedup.set(key,streams.length);streams.push(pairs)}
  bindings.push([i,d,dedup.get(key)])
}))
writeFileSync('model/hub-motion.json',JSON.stringify({nodes,bindings,streams,count}))
