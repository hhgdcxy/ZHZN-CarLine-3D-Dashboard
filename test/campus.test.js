import {test} from 'node:test'
import assert from 'node:assert/strict'
import {Vector3} from 'three'
import {createLayout} from '../src/layout.js'
import {lapPoint,lapSpec,rectangleRoute} from '../src/routes.js'
import {siteStats,stationPower} from '../src/sitePanel.js'
import {pressPose,pressCycle,E_POINTS,weldPose} from '../src/process.js'
import {readLine} from '../src/simulation.js'

const near=(a,b,e=1e-7)=>assert.ok(Math.abs(a-b)<e,a+' differs from '+b)
const kit=createLayout()
const campus=kit.campus
test('Campus layers, cutaways and station isolation are mutually consistent',()=>{
  kit.update(111,{campus:0,roofOn:true})
  assert.equal(kit.arms.visible,false)
  assert.equal(kit.roof.visible,true)
  assert.equal(campus.root.visible,true)
  for(const i of [1,2,3,5])assert.equal(campus.insides[i].visible,false)
  for(const i of [1,2,3,5]){
    kit.update(111,{campus:i,roofOn:false})
    assert.equal(campus.insides[i].visible,true)
    assert.equal(campus.covers[i].visible,false)
    assert.equal(kit.roof.visible,true)
  }
  kit.update(111,{campus:0,roofOn:false})
  assert.ok(kit.arms.visible&&!kit.roof.visible)
  assert.ok(campus.insides[2].visible)
  kit.update(111,{single:true,selected:5})
  assert.ok(kit.arms.visible&&!kit.roof.visible&&!campus.root.visible)
  kit.update(111)
  assert.ok(kit.arms.visible&&kit.log.visible&&!kit.roof.visible&&!campus.root.visible)
})
test('The 2 × 3 press slides clear both flat blanks and formed panels throughout feed',()=>{
  const {pressLines}=campus.process
  assert.equal(pressLines.length,2)
  kit.update(0,{campus:1})
  for(let j=0;j<=600;j++){
    const t=pressCycle*j/600
    campus.process.update(t,[readLine(t),readLine(t,1)])
    for(let lane=0;lane<2;lane++){
      const {machines,sheets}=pressLines[lane]
      const {travel,closure,slide}=pressPose(t,lane)
      assert.equal(machines.length,3)
      for(const ram of machines){
        near(ram.position.z,slide)
        if(travel>0)near(closure,0)
      }
      if(closure>.001)near(travel,0)
      assert.notEqual(sheets[1].blank.visible,sheets[1].formed.visible)
      for(let i=1;i<4;i++){
        const a=sheets[i-1],b=sheets[i]
        assert.ok((a.blank||a.formed).position.x-(b.blank||b.formed).position.x>4.65)
      }
    }
  }
})
test('All 24 welding guns fire only on a closed pair of copper tips aligned with a rocker spot',()=>{
  const {weldCells}=campus.process
  assert.equal(weldCells.length,6)
  kit.update(0,{campus:2})
  const spots=new Map()
  for(let tick=0;tick<=700;tick++){
    const p=tick/700,s={...readLine(0),p}
    campus.process.update(tick,[s,s])
    for(const c of weldCells){
      c.nest.updateWorldMatrix(true,true)
      for(const {arm,side,hand,flash,tip} of c.tools){
        const pose=weldPose(p,c.id,hand,side)
        if(p>=.973){
          near(pose.opening,.091)
          assert.ok(Math.abs(pose.y)>1.6)
        }
        if(!flash.visible)continue
        const target=new Vector3(hand*(.075+.15*pose.point),side*.947,.769).applyMatrix4(c.nest.matrixWorld)
        const contact=new Vector3(.68,0,0).applyMatrix4(arm.wrist.matrixWorld)
        near(contact.distanceTo(target),0)
        near(tip.position.z,0)
        if(!spots.has(arm))spots.set(arm,new Set())
        spots.get(arm).add(pose.point)
      }
    }
  }
  assert.equal(spots.size,24)
  for(const points of spots.values())assert.equal(points.size,E_POINTS)
})
test('Proving loop stays tangent at all four seams, with continuous odometer and exact lap timing',()=>{
  for(let lane=0;lane<2;lane++){
    const {straight,period,corner,length}=lapSpec(lane)
    const start=lapPoint(0,lane)
    near(start.x,0)
    for(let k=0;k<=3;k++){
      const finish=lapPoint(period*k,lane)
      near(finish.x,start.x)
      near(finish.y,start.y)
      near(finish.odometer,k*length)
    }
    for(const s of [straight/2,straight/2+corner,period/2+straight/2,period-straight/2,period]){
      const a=lapPoint(s-.0001,lane),b=lapPoint(s+.0001,lane)
      near(Math.cos(a.yaw-b.yaw),1)
      near(a.speed,b.speed,1e-6)
      near(b.odometer-a.odometer,.0002*a.speed,1e-7)
    }
    for(let j=0;j<900;j++){
      const t=j*period/900,a=lapPoint(t,lane),b=lapPoint(t+.0001,lane)
      near(Math.hypot(b.x-a.x,b.y-a.y)/.0001,a.speed,.0002)
      near((b.x-a.x)/.0001,Math.cos(a.yaw)*a.speed,.0003)
      near((b.y-a.y)/.0001,Math.sin(a.yaw)*a.speed,.0003)
    }
  }
  const route=rectangleRoute(-204.84,204.84,-55.83,141.81,11.85)
  assert.deepEqual(route.pose(0),route.pose(route.length))
})
test('Parking inventory, charger counts, PV and vehicle LOD agree with the rendered inventory',()=>{
  kit.update(111,{campus:6})
  const {queued,spaces,loaded,charge}=campus.occupancy
  assert.deepEqual([queued,spaces,loaded,charge],[83,100,16,33])
  assert.equal(campus.staticCars.length,queued+loaded+charge)
  const stats=siteStats({t:111,campus:6,stops:[]},campus)
  assert.equal(stats.connected.length,charge)
  assert.ok(stats.active<=charge)
  assert.ok(stats.solar>0&&stats.solar<=stats.pvPeak)
  near(stats.demand,stats.connected.reduce((a,v)=>a+v.power,0))
  for(const slot of stats.connected){
    const after=stationPower(111.1,slot.n)
    assert.ok(slot.pct>=22&&slot.pct<=84)
    near(36000*(after.energy-slot.energy),.5*(after.power+slot.power),.001)
  }
  campus.refine(new Vector3(180,3.2,18),2)
  const substituted=campus.staticCars.filter(c=>!c.body.visible)
  assert.equal(substituted.length,10)
  for(const car of campus.pool){
    assert.ok(car.root.visible)
    near(car.root.position.distanceTo(car.target.point),0)
    assert.equal(car.bits.Shell.userData.paint,car.target.colour)
  }
  campus.refine(new Vector3(0,430,440),2)
  assert.ok(campus.pool.every(car=>!car.root.visible))
  assert.ok(campus.staticCars.every(car=>car.body.visible))
})
