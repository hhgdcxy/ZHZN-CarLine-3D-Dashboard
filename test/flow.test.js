import {test} from 'node:test'
import assert from 'node:assert/strict'
import {Vector3,Quaternion} from 'three'
import {createLayout} from '../src/layout.js'
import {SLOT,TRANSFER,VISITS,traceWindow,colourOf,handover,upstream,PAINT_LEVEL} from '../src/flow.js'
import {lineAt,productionTime,command,shiftCSV,labelVin} from '../src/telemetry.js'
import {pickTrace,pickComponentTrace,traceVisit} from '../src/trace.js'
import {locationTrail} from '../src/navigation.js'
import {readLine,TAKT,vin} from '../src/simulation.js'
import {paintPass} from '../src/process.js'

const layout=createLayout()
const {campus}=layout
const near=(a,b,tol=1e-6)=>assert.ok(Math.abs(a-b)<tol,a+' vs '+b)
function slots(lane){
  const entries=[]
  for(const {product,slot,lane:l} of [...campus.process.products,...layout.infeed]){
    if(lane!==l)continue
    entries.push([slot,{node:product.root,coat:product.floor??product.bits.Shell}])
  }
  for(const {conveyor,slot,lane:l,product} of campus.routes){
    if(lane===l)entries.push([slot,{node:conveyor,coat:product[0]}])
  }
  for(const {st,car} of layout.cells[lane])entries.push([st.i,{node:car.root,coat:car.bits.Shell}])
  assert.equal(entries.length,new Map(entries).size)
  return new Map(entries)
}

test('38 successive slots per lane have one identity each, with continuous paint, including stopped production',()=>{
  const routes=[slots(0),slots(1)]
  for(const t of [0,14.062,31,47,64,74.999,75,222.917,311,518,4002.071]){
    const hold=Math.min(t,121.64)
    layout.update(t,{campus:0,roofOn:false,hold})
    for(const [lane,route] of routes.entries()){
      const s=readLine(lane?t:hold,lane)
      const ids=new Set()
      for(let i=SLOT.floor;i<=7;i++){
        const {node,coat}=route.get(i)
        assert.equal(node.userData.vin,vin(s,i,lane))
        ids.add(node.userData.vin)
        if(i>=SLOT.paint)assert.equal(coat.userData.paint,colourOf(vin(s,i,lane)))
      }
      assert.equal(ids.size,38)
    }
  }
})

test('Both lanes retain the same VIN, world position and heading across every upstream handoff',()=>{
  const q=node=>node.getWorldQuaternion(new Quaternion())
  const p=node=>node.getWorldPosition(new Vector3())
  for(const lane of [0,1]){
    const route=slots(lane),edge=TAKT*2-28*lane
    const end=[]
    layout.update(edge-.00001,{campus:0,roofOn:false})
    for(let k=SLOT.floor;k<SLOT.outbound;k++){
      const {node}=route.get(k)
      assert.ok(node.visible)
      end.push([k,p(node),q(node),node.userData.vin])
    }
    layout.update(edge,{campus:0,roofOn:false})
    for(const [k,pos,rotation,id] of end){
      const {node}=route.get(k+1)
      assert.ok(node.visible)
      assert.equal(node.userData.vin,id)
      near(pos.distanceTo(p(node)),0)
      near(rotation.angleTo(q(node)),0)
    }
  }
})

test('All elevated skids clear the empty returns and keep spacing on both sides of the crossing',()=>{
  for(const lane of [0,1]){
    const route=slots(lane)
    for(let j=0;j<300;j++){
      const t=TAKT+j*.25-28*lane
      const s=readLine(t,lane),u=upstream(s)
      layout.update(t,{campus:0,roofOn:false})
      for(const [coords,x,z] of [[u.fromWeld,-70,u.weldDeck],[u.fromPaint,-174,u.paintDeck],
        [u.toPaint,-94,u.inboundZ],[u.toWeld,10,u.inboundZ],[u.toBuffer,-185,u.bufferZ],
        [u.white,-94,u.inboundZ],[u.floor,10,u.inboundZ],[u.floor,33.23,u.coilDeck],
        [u.paint[2],-185,u.bufferZ]]){
        if(Math.abs(coords[0]-x)<5.67)near(coords[2],z)
      }
      if(lane&&Math.abs(u.paint[2][0]+160)<5.67)near(u.paint[2][2],TRANSFER.top)
      if(!lane)near(u.paint[2][2],PAINT_LEVEL)
      let previous
      for(let k=SLOT.floor;k<=SLOT.outbound;k++){
        const {node}=route.get(k)
        assert.ok(node.visible)
        const at=node.getWorldPosition(new Vector3())
        if(previous)assert.ok(at.distanceTo(previous)>5.48,'lane '+lane+' · slot '+k+' · '+s.phase+' s')
        previous=at
      }
    }
  }
})

test('The paint shader follows the nozzle and a completed shell never reverts to primer on exit',()=>{
  let last=0
  for(let i=0;i<=600;i++){
    const k=paintPass(i/600)
    if(k.spraying)near(k.edge,k.x)
    assert.ok(k.coverage>=last&&k.coverage<=1)
    last=k.coverage
  }
  near(last,1)
  const route=slots(0)
  layout.update(74.9999,{campus:3})
  const a=route.get(SLOT.paint+2)
  const id=a.node.userData.vin,colour=a.coat.userData.paint
  assert.ok(a.coat.userData.edge>2.47)
  layout.update(75,{campus:3})
  const b=route.get(SLOT.paint+3)
  assert.equal(b.node.userData.vin,id)
  assert.equal(b.coat.userData.paint,colour)
  assert.ok(b.coat.userData.edge>2.47)
})

test('Skid lifts unload before the empty return. Vehicles meet the next datum without jumping',()=>{
  const v=new Vector3()
  const position=o=>o.getWorldPosition(v).clone()
  const route=slots(0)
  for(let i=0;i<=300;i++){
    const s=readLine(TAKT*i/300)
    const pose=handover(s)
    for(const h of [pose.sendZ,pose.receiveZ,pose.bodyInZ,pose.bodyOutZ]){
      assert.ok(h>=TRANSFER.low-1e-6&&h<=TRANSFER.top+1e-6)
    }
    if(pose.sendX-TRANSFER.send<5.7)near(pose.bodyOutZ,pose.sendZ)
    if(pose.receiveX-TRANSFER.receive<5.7)near(pose.bodyInZ,pose.receiveZ)
    layout.update(s.t,{campus:5,transfer:true})
    const points=[]
    for(let k=SLOT.outbound-1;k<=SLOT.queue;k++)points.push(position(route.get(k).node))
    for(let j=1;j<points.length;j++)assert.ok(points[j].distanceTo(points[j-1])>5.48)
    near(points[1].x,pose.sendX)
    near(points[2].x,pose.bridgeX)
    near(points[3].x,pose.receiveX)
    near(points[1].z,pose.bodyOutZ)
    near(points[2].z,TRANSFER.top)
    near(points[3].z,pose.bodyInZ)
  }
  layout.update(TAKT-.0001,{campus:5,transfer:true})
  const end=new Map()
  for(let j=SLOT.outbound-1;j<0;j++)end.set(j,position(route.get(j).node))
  layout.update(TAKT,{campus:5,transfer:true})
  for(const [i,p] of end)near(p.distanceTo(position(route.get(i+1).node)),0)
})

test('A single VIN maps to all ten replay windows and to the same shift report row after a stop',()=>{
  const stopped=command(302,[],1)
  const released=command(stopped.t+14.8,stopped.stops,0)
  for(const stops of [[],released.stops,stopped.stops]){
    const {id,lane,windows}=pickTrace({t:83,stops})
    assert.equal(lane,Number(stops===stopped.stops))
    const route=slots(lane)
    let end=-1
    for(const [i,visit] of VISITS.entries()){
      const win=windows[i]
      assert.ok(win&&win.from> end&&win.at>=win.from&&win.at<win.end)
      for(const t of [win.from,win.at,win.end]){
        const line=lineAt(t,stops,lane)
        assert.equal(vin(line,visit.slot,lane),id)
        layout.update(t,{campus:visit.sector??-1,hold:productionTime(t,stops),transfer:true})
        assert.equal(route.get(visit.slot).node.userData.vin,id)
      }
      end=win.end
    }
    const csv=shiftCSV(lineAt(end+1,stops,lane))
    assert.ok(csv.includes(labelVin(id)))
  }
  assert.equal(traceWindow(1015,7,stopped.stops),null)
})
test('A component trace starts with the selected kit, visits both testers and follows the same vehicle on the assembly line',()=>{
  const stopped=command(269,[],1)
  const released=command(stopped.t+32.91,stopped.stops,0)
  for(const stops of [[],released.stops])for(const sector of [10,11])for(const lane of [0,1]){
    for(const step of [0,1,2,3,4]){
      const s={t:481.25,stops,campus:sector,shopStep:step,shopLane:lane}
      const trace=pickComponentTrace(s)
      assert.equal(trace.startIndex,step)
      assert.equal(trace.lane,lane)
      assert.equal(trace.windows.length,10)
      assert.equal(trace.windows[4].at,trace.windows[5].at)
      assert.equal(trace.visits[4].sector,sector)
      assert.notEqual(trace.visits[5].sector,sector)
      let previous=-1
      for(const [index,win] of trace.windows.entries()){
        const visit=traceVisit({...trace,index})
        assert.ok(win&&win.at>=previous&&win.at>=win.from&&win.at<win.end)
        previous=win.at
        const path=locationTrail({...s,campus:visit.sector??-1,focus:true,selectedLine:lane,selected:visit.slot,trace:{...trace,index}})
        assert.equal(path.at(-1).label,'追溯 · '+visit.name)
        for(const t of [win.from,win.at,win.end]){
          const line=lineAt(t,stops,lane)
          layout.update(t,{campus:visit.sector??-1,stops,hold:productionTime(t,stops),selectedLine:lane})
          const part=campus.process.powerlines.find(p=>p.id===visit.sector&&p.lane===lane)
          const product=part?part.products[visit.step+1].pallet:layout.cells[lane][visit.slot].car.root
          assert.equal(product.userData.vin,trace.id)
          assert.equal(vin(line,visit.slot,lane),trace.id)
        }
      }
    }
  }
})
test('Kit traces distinguish pre-start samples from an unreleased hold without changing lanes',()=>{
  const s={t:108,stops:[],campus:11,shopStep:4,shopLane:0}
  const current=pickComponentTrace(s)
  assert.equal(current.startIndex,4)
  assert.equal(current.windows[0],null)
  assert.equal(current.skipped[0],'开屏前')
  const held=command(203,[],1)
  const future=pickComponentTrace({...s,stops:held.stops,t:held.t+4})
  assert.equal(future.lane,0)
  assert.equal(future.windows.at(-1),null)
  assert.equal(future.skipped.at(-1),'联锁中')
  assert.ok(future.windows.filter(Boolean).every(w=>w.end<=held.t))
  assert.ok(pickComponentTrace({...s,stops:held.stops,t:held.t+4,shopLane:1}).windows.at(-1))
})
test('Inbound and outbound barriers are open before every truck crosses and shut after clearance',()=>{
  const {trucks,gates}=campus
  const crossed=new Set()
  for(let j=0;j<=1440;j++){
    campus.update(j*.25,[readLine(j*.25),readLine(j*.25,1)],{campus:0,roofOn:true})
    for(const gate of gates){
      const gap=Math.min(...trucks.filter(t=>t.side===gate.side&&t.truck.position.y<-47)
        .map(t=>Math.abs(t.truck.position.x-gate.x)))
      if(gap<9){
        near(gate.side*gate.boom.rotation.x,1.489)
        crossed.add(gate)
      }
      if(gap>18)near(gate.boom.rotation.x,0)
    }
  }
  assert.equal(crossed.size,4)
})

test('The high bridge opens only the selected viewing face. Every other hall keeps its envelope',()=>{
  for(const lane of [0,1]){
    layout.update(37.5,{campus:5,transfer:true,selectedLine:lane})
    for(const wall of campus.observationPanels)assert.equal(wall.front.visible,wall.lane!==lane)
    assert.ok(!layout.roof.visible&&!campus.covers[5].visible)
    for(const i of [1,2,3])assert.equal(campus.covers[i].visible,true)
    layout.update(37.5,{campus:5,selectedLine:lane})
    assert.ok(layout.roof.visible)
    assert.ok(campus.observationPanels.every(p=>p.front.visible))
  }
})
