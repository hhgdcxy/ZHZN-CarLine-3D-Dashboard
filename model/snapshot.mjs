// Bake a common pose of the web assembly graph as Blender matrices. Include the removable envelopes.
import {createLayout} from '../src/layout.js'
import {chargeReadout} from '../src/charging.js'
import {detailCars} from './detailCars.mjs'
import {STATIONS} from '../src/simulation.js'
import {writeFileSync} from 'node:fs'
const layout=createLayout()
layout.update(111,{campus:0,snapshot:true,roofOn:true})
detailCars(layout.campus)
layout.root.updateMatrixWorld(true)
const groups=new Map([[layout.arms,'02 · 主副总装线'],[layout.log,'03 · 物流与配套'],[layout.rails,'04 · 悬挂输送'],[layout.walls,'05 · 厂房墙体'],[layout.roof,'06 · 屋顶与钢构'],[layout.root,'01 · 地坪与标线'],...layout.campus.groups])
layout.cells.forEach((row,l)=>row.forEach((cell,i)=>groups.set(cell.root,(l?'B':'A')+' · '+STATIONS[i].code+' '+STATIONS[i].name)))
const inside=[[],[]],outside=[[],[]]
layout.root.traverseVisible(o=>{
  const {asset,sign,paint,edge}=o.userData
  if(!asset&&!sign)return
  let p=o
  while(p&&!groups.has(p))p=p.parent
  const g=groups.get(p)
  const [items,signs]=layout.campus.groups.has(p)?outside:inside
  const mat=o.matrixWorld.clone().transpose().elements.map(x=>+x.toFixed(5)).slice(0,12)
  if(asset){
    const placed=[g,asset,paint||'',mat]
    if(items===outside[0])placed.push(edge??3)
    items.push(placed)
  }else{
    const message=sign.style==='charger'?chargeReadout(sign.text,o.userData.reading):sign.text
    signs.push([g,sign.style,message,sign.w,sign.h,mat])
  }
})
writeFileSync('model/pose.json',JSON.stringify([...inside,STATIONS.map(s=>[s.code,s.name,s.en])]))
writeFileSync('model/campus.json',JSON.stringify(outside))
