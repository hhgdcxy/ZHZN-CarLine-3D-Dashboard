import test from 'node:test'
import assert from 'node:assert/strict'
import {Vector3} from 'three'
import {createLayout} from '../src/layout.js'
import {readLine} from '../src/simulation.js'
import {WHEEL,fastening} from '../src/fastening.js'
const X=new Vector3(1,0,0),Y=new Vector3(0,1,0)
const delta=1e-7
for(const l of [0,1])test('Line '+(l?'B':'A')+' · 4 hubs × 5 sockets track the bolt axes through 481 phases',()=>{
  const layout=createLayout(),station=layout.cells[l][5]
  assert.equal(station.bots.length,4)
  const s=readLine(0,l)
  let maxError=0,locked=0
  for(let k=0;k<=480;k++){
    s.p=k/480;s.travel=0;s.t=4+s.p*57
    station.pose(s)
    layout.root.updateMatrixWorld(true)
    const {wheelGap,gap}=fastening(s.p)
    for(const [index,arm] of station.bots.entries()){
      const {x,y}=arm.root.position
      const wheel=station.car.wheels.find(w=>w.axle.position.x===x&&Math.sign(y)===w.side)
      assert.ok(wheel)
      const driver=arm.spindles
      assert.equal(driver.length,5)
      assert.equal(wheel.bolts.length,5)
      for(let j=0;j<5;j++){
        const spindle=driver[j],bolt=wheel.bolts[j]
        const dir=X.clone().transformDirection(spindle.matrixWorld)
        const out=Y.clone().transformDirection(bolt.matrixWorld)
        assert.ok(dir.dot(out)<-1+delta,'Driver and nut must be co-axial')
        const tip=new Vector3(WHEEL.socketLength,0,0).applyMatrix4(spindle.matrixWorld)
        const aim=bolt.getWorldPosition(new Vector3())
        const relative=tip.sub(aim)
        const separation=relative.dot(out)
        const offAxis=relative.addScaledVector(out,-separation).length()
        maxError=Math.max(maxError,offAxis)
        assert.ok(Math.abs(separation-(gap-wheelGap))<delta,'Unexpected axial distance '+separation)
        assert.ok(separation>=-delta,'Socket passed the seat')
        if(k>0&&spindle.rotation.x!==fastening((k-1)/480).angle){
          assert.ok(Math.abs(separation)<delta,'Driver spins before seated')
          assert.ok(wheel.axle.visible)
          assert.ok(Math.abs(bolt.rotation.y+spindle.rotation.x)<delta)
          locked++
        }
      }
    }
  }
  assert.ok(maxError<delta,'Off-axis distance '+maxError)
  assert.ok(locked>1000)
  console.log('Line',l,'max axis deviation',maxError*1000,'mm /',locked,'engaged samples')
})
test('Four wheels stay stationary during clamping and rotate together during transfer',()=>{
  const station=createLayout().cells[0][5]
  for(const t of [31,34,41,48,52,55,63,68,73]){
    const s=readLine(t);s.motionTime=t
    station.pose(s)
    for(const arm of station.bots)assert.equal(arm.wrist.rotation.x,0)
    for(const wheel of station.car.wheels){
      assert.equal(wheel.w.rotation.y,wheel.side*s.travel*10/WHEEL.center)
      if(s.travel>0)assert.ok(fastening(s.p).gap>.67)
    }
  }
})
test('The roller forks support the tread before docking and clear the spindle body',()=>{
  const c=createLayout().cells[0][5]
  assert.equal(c.cradles.length,4)
  for(let k=0;k<=240;k++){
    const p=k/240
    c.pose({t:4+57*p,p,travel:0,cycle:0})
    const f=fastening(p)
    for(const {carrier,fingers} of c.cradles){
      assert.ok(carrier.position.y+.384>=1.2)
      for(const finger of fingers){
        const r=Math.hypot(finger.position.x,WHEEL.center+WHEEL.conveyor-.65)
        assert.ok(r>=.409 && (p>.283||r<=.412))
        if(p<=.283)assert.equal(carrier.position.y,WHEEL.plane+f.wheelGap)
        if(p>=.49)assert.ok(carrier.position.y>1.4)
        if(p>=.33&&p<.86)assert.ok(Math.abs(finger.position.x)>.362)
      }
    }
  }
})
test('Returning the same car at the next station preserves wheel angle and paint',()=>{
  const layout=createLayout()
  layout.update(74.999999)
  const get=cell=>[cell.car.bits.Shell.userData.paint,...cell.car.wheels.map(w=>+w.w.rotation.y.toFixed(6))]
  const before=layout.cells[0].slice(5,7).map(get)
  layout.update(75)
  assert.deepEqual(layout.cells[0].slice(6,8).map(get),before)
})
