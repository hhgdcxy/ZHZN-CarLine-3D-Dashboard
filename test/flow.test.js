import {test} from 'node:test'
import assert from 'node:assert/strict'
import {Vector3} from 'three'
import {createLayout} from '../src/layout.js'
import {SLOT,TRANSFER,VISITS,traceWindow,colourOf,handover} from '../src/flow.js'
import {lineAt,productionTime,command,shiftCSV,labelVin} from '../src/telemetry.js'
import {pickTrace} from '../src/trace.js'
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
