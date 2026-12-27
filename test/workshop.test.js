import {test} from 'node:test'
import assert from 'node:assert/strict'
import {Vector3} from 'three'
import {createLayout} from '../src/layout.js'
import {createRig} from '../src/camera.js'
import {SLOT,CROSSING,PAINT_LEVEL,TRANSFER} from '../src/flow.js'
import {SECTORS,HALLS,PARK_TOUR,sitePoint,chargeConnected} from '../src/campusPlan.js'
import {STATIONS,TAKT,readLine,vin} from '../src/simulation.js'
import {lineAt,command,SHIFT} from '../src/telemetry.js'
import {siteStats} from '../src/sitePanel.js'
import {WORKSHOPS,shopLink,shopHash,workshopShot,mainStep,detailShot,partLabel} from '../src/workshopPlan.js'
import {workshopData,workshopCycle,markerTarget} from '../src/workshopData.js'
import {workshopReel,frameInReel} from '../src/workshopReel.js'
import {powerPose,powerUnit,POWER_X,DATUM,boltPattern,RUN_DOWN} from '../src/powerline.js'
import {rackPose,rackMap,inspection,shippingPose,fanPose,plantFeed,storagePose,STORAGE} from '../src/equipment.js'
import {pressPose,paintPass,weldPose,weldPoint} from '../src/process.js'
import {locationTrail,backAction} from '../src/navigation.js'
import {lapPoint} from '../src/routes.js'

const world=createLayout()
const {campus}=world
const near=(a,b,e=1e-6)=>assert.ok(Math.abs(a-b)<e,a+' vs '+b)
function context(id,t,step=-1,lane=0,stops=[],plug=null){
  const s={campus:id,t,shopStep:step,shopLane:lane,siteAngle:+(step>=0),selectedPlug:plug,stops,view:'3d'}
  const stats=siteStats(s,campus)
  world.update(t,{...s,hold:stats.lines[0].t,scenario:stats.lines[0].hold?.type||0})
  return {s,stats,data:workshopData(s,stats,campus)}
}

test('Storage and cooling instruments agree with rotor motion, DC energy and AC balance over a whole day',()=>{
  assert.equal(campus.containers.length,8)
  assert.equal(campus.containers.flatMap(x=>x.blades).length,32)
  assert.equal(campus.containers.flatMap(x=>x.meters).length,48)
  const start=86400-SHIFT.startHour*3600-SHIFT.history
  const {capacity,rate,efficiency}=STORAGE
  const schedule=[[0,.2,-rate/efficiency],[6,.8,0],[8,.8,rate*efficiency],
    [11,.5,0],[17,.5,rate*efficiency],[20,.2,0],[24,.2,-rate/efficiency]]
  for(const [h,soc,power] of schedule){
    const t=start+h*3600,k=storagePose(t),prev=storagePose(t-.0001)
    near(prev.energy,k.energy,.00002)
    near(prev.angle,k.angle,.0003)
    near(k.soc,soc)
    near(k.energy,capacity*soc)
    near(k.power,power)
  }
  for(let m=0;m<1440;m+=15){
    const t=start+m*60,k=storagePose(t)
    const delta=(storagePose(t+60).energy-k.energy)*60
    near(delta,k.power>0?-k.power/efficiency:-k.power*efficiency)
    const {stats,data}=context(9,t,2)
    const feed=plantFeed(t,stats.demand,stats.solar)
    near(feed.balance,stats.solar+k.power-stats.demand)
    near(data.chart.level,100*k.soc,.0051)
    assert.equal(data.facts[1][0][1],k.energy.toFixed(1)+' kWh')
    assert.equal(data.facts[1][2][1],Math.abs(k.power).toFixed(1)+' kW')
    for(const [j,c] of campus.containers.entries()){
      near(data.map[3][j][1],k.soc)
      for(const meter of c.meters)near(meter.scale.x,k.soc)
      for(const [a,b] of c.blades.entries())near(b.rotation.z,k.angle+a*.821)
    }
    for(let i=0;i<2;i++){
      const fan=context(9,t,i).data
      near(fan.chart.level,fanPose(t,i).rpm,.051)
      near(fan.cycle.duration,36*Math.PI)
    }
  }
})

test('Each explicit freeze-frame lands at a representative action and never advances through an active interlock',()=>{
  for(const key in WORKSHOPS){
    const id=+key
    for(const lane of HALLS.includes(id)?[0,1]:[0]){
      for(let index=-1;index<WORKSHOPS[id].steps.length;index++)for(const t of [0,108,245.7]){
        const s={campus:id,shopStep:index,shopLane:lane,t,stops:[],selectedPlug:null}
        const c=workshopCycle(s,siteStats(s,campus),campus)
        if(!c){assert.equal(id,6);continue}
        const {time,step,at,plug}=c.highlight
        assert.ok(Number.isFinite(time)&&time>=0)
        const after={...s,t:time,shopStep:step,selectedPlug:plug}
        const actual=workshopCycle(after,siteStats(after,campus),campus)
        near(actual.phase,at,1e-5)
        near(actual.highlight.time,time)
      }
    }
  }
  const s={campus:10,shopStep:3,shopLane:0,t:104,stops:[{start:100,end:null,type:1}]}
  assert.equal(workshopCycle(s,siteStats(s,campus),campus).highlight.time,Infinity)
})

test('All 276 weld, rack and socket links round-trip and keep the station as the parent',()=>{
  const found=new Set()
  for(const [id,steps,n] of [[2,[0,1,2],28],[5,[0],36],[10,[3],10],[11,[3],8]]){
    for(const step of steps)for(const lane of [0,1])for(let part=0;part<n;part++){
      const hash=shopHash(id,step,lane,null,part)
      assert.deepEqual(shopLink(hash),{id,lane,step,part})
      found.add(hash)
      const s={campus:id,siteAngle:1,shopLane:lane,shopStep:step,shopPart:part}
      const trail=locationTrail(s)
      assert.equal(trail.at(-1).label,partLabel(id,part))
      assert.equal(trail.at(-2).to,'shopStation')
      assert.equal(backAction(s),'shopStation')
    }
  }
  assert.equal(found.size,276)
  for(const hash of ['#shop-10/B/4/axis/00','#shop-11/B/4/axis/09','#shop-05/A/1/rack/13/1',
    '#shop-05/B/2/rack/1/1','#shop-02/A/2/weld/0/5','#shop-02/A/1/weld/2/8','#shop-02/A/1/rack/1/2'])
    assert.equal(shopLink(hash),null)
})

test('66 detail links restore the selected paint band, module, deck position and storage container',()=>{
  const found=new Set()
  for(const [id,steps,count] of [[3,[1],12],[7,[0,1,2],6],[9,[2],8],[10,[1],8]]){
    for(const step of steps)for(const lane of HALLS.includes(id)?[0,1]:[0])for(let part=0;part<count;part++){
      const hash=shopHash(id,step,lane,null,part)
      assert.deepEqual(shopLink(hash),{id,lane,step,part})
      found.add(hash)
      const {s,stats}=context(id,96,step,lane)
      const selected={...s,shopPart:part}
      const trail=locationTrail(selected)
      assert.equal(trail.at(-1).label,partLabel(id,part,step))
      assert.equal(trail.at(-2).to,'shopStation')
      const data=workshopData(selected,stats,campus)
      assert.equal(data.map[3][part][3],true)
      if(id===9){
        const [at]=detailShot(id,step,part,stats.lines[0])
        const box=campus.containers[part].box.getWorldPosition(new Vector3())
        near(at[0],box.x);near(at[1],box.y)
        near(parseFloat(data.facts[1][0][1])*8,storagePose(s.t).energy,.401)
      }
    }
  }
  assert.equal(found.size,66)
  for(const hash of ['#shop-03/2/band/05','#shop-03/B/2/band/13','#shop-07/2/bay/07','#shop-07/A/2/bay/1',
    '#shop-09/1/ess/2','#shop-09/3/ess/9','#shop-10/B/4/module/8','#shop-10/B/2/module/0'])
    assert.equal(shopLink(hash),null)
})

test('All 54 local reel cuts are deterministic and select valid equipment and live readings',()=>{
  let distinct=0
  for(const id of Object.keys(WORKSHOPS).map(Number)){
    for(const lane of HALLS.includes(id)?[0,1]:[0])for(const t of [0,128.5,3910]){
      const {s,stats}=context(id,t,-1,lane)
      const r=workshopReel(s,stats,campus)
      assert.ok(r.duration>=16&&r.duration<=40)
      if(!lane&&!t)distinct+=r.clips.length
      assert.equal(r.blocked,false)
      assert.equal(frameInReel(r,-1).index,0)
      assert.equal(frameInReel(r,r.duration+2).index,r.clips.length-1)
      assert.equal(backAction({...s,reel:r}),'reel')
      const vins=new Set()
      for(const [index,c] of r.clips.entries()){
        assert.equal(c.start,index?r.clips[index-1].end:0)
        assert.equal(frameInReel(r,c.start).index,index)
        let prev=-1
        for(const f of [0,.25,.5,.99999]){
          const time=c.start+(c.end-c.start)*f
          const frame=frameInReel(r,time)
          assert.equal(frame.index,index)
          assert.ok(frame.t>=0&&frame.t>prev&&Number.isFinite(frame.t),id+' '+c.label)
          assert.deepEqual(frame,frameInReel(r,time))
          prev=frame.t
          const q={...s,t:frame.t,shopStep:c.step,shopPart:c.part,selectedPlug:c.plug}
          const data=workshopData(q,siteStats(q,campus),campus)
          assert.ok(data.cycle)
          assert.ok(Number.isFinite(data.chart.level))
          if([2,3,10,11].includes(id)||(id===5&&c.step!==1))vins.add(data.facts[1][0][1])
          if(c.part!=null)assert.equal(data.map[3][c.part][3],true)
        }
      }
      if(vins.size)assert.equal(vins.size,1)
    }
  }
  assert.equal(distinct,54)
})

test('A workshop reel keeps the chosen axis and lane, and never crosses an unresolved interlock',()=>{
  for(const id of [2,3,5,10,11]){
    const stops=[{start:93,end:128,type:1},{start:295,end:null,type:2}]
    const {s,stats}=context(id,309,1,0,stops)
    const r=workshopReel(s,stats,campus)
    assert.ok(r.blocked)
    for(const c of r.clips)for(let j=0;j<=32;j++){
      const t=c.at(j/32)
      assert.ok(t<=295&&(t<=93||t>=128))
    }
    const b=workshopReel({...s,shopLane:1},stats,campus)
    assert.ok(!b.blocked)
  }
  for(const id of [10,11]){
    const {s,stats}=context(id,521,3,1)
    const r=workshopReel({...s,shopPart:4},stats,campus)
    const c=r.clips.find(shot=>shot.step===3&&shot.part!=null)
    assert.equal(c.part,4)
    const pose=powerPose(lineAt(c.at(.5),[],1),id)
    assert.ok(pose.driverRPM>0)
    assert.ok(pose.headGap>0&&pose.headGap<RUN_DOWN)
  }
})

test('Diagram targets land on real motion, including an empty upper bay and the actual 3D module and paint head',()=>{
  for(const lane of [0,1])for(const id of [1,3,10]){
    const {s,stats,data}=context(id,108,-1,lane)
    for(const n of data.map[3].keys()){
      const {time,shopStep,shopPart}=markerTarget(s,stats,campus,n)
      const {stats:after}=context(id,time,shopStep,lane)
      const line=after.lines[lane]
      if(id===1){
        near(pressPose(time,lane).phase,WORKSHOPS[1].steps[n+1].phase)
        assert.equal(shopStep,n+1)
        assert.equal(shopPart,null)
      }else{
        const [target]=detailShot(id,shopStep,n,line)
        assert.equal(shopPart,n)
        if(id===3){
          const b=campus.process.booths.find(b=>b.lane===lane&&b.x===0)
          assert.ok(b.spray.visible)
          near(paintPass(line.p).coverage,(n+.5)/12)
          near(target[0],b.bridge.getWorldPosition(new Vector3()).x)
        }else{
          const row=campus.process.powerlines.find(c=>c.lane===lane&&c.id===id)
          const pos=row.products[2].pieces[1].getWorldPosition(new Vector3())
          near(pos.x+(n%4-1.5)*.682,target[0])
          near(pos.y+(n<4?-.408:.408),target[1]);near(pos.z+.233,target[2])
        }
      }
    }
  }
  for(let i=0;i<3;i++)for(let n=0;n<6;n++){
    const {s,stats}=context(7,108,i)
    const target=markerTarget(s,stats,campus,n)
    const {stats:after}=context(7,target.time,i)
    const pos=campus.carriers[i].bar.getWorldPosition(new Vector3())
    const [at]=detailShot(7,i,n,after.lines[0])
    near(pos.y,at[1])
    assert.equal(campus.carriers[i].pulse.visible,true)
    const data=workshopData({...s,t:target.time,shopPart:n},after,campus)
    assert.equal(data.facts[1][0][1],i===2&&n<2?'空位':'已装载')
  }
})

test('Every 5 percent of track distance resolves to the odometer, including the exact finish line',()=>{
  for(const [step,car] of campus.testCars.entries())for(const t of [0,108,477.16,92000]){
    const {s,stats}=context(8,t,step)
    for(let j=0;j<20;j++){
      const m=markerTarget(s,stats,campus,j)
      assert.ok(m.time>=0)
      const p=lapPoint(m.time+car.offset,car.lane)
      near(p.distance/p.length,j===19?0:(j+1)/20)
      const data=workshopData({...s,t:m.time},stats,campus)
      assert.equal(data.map[3].filter(c=>c[1]===1).length,j===19?0:j+1)
      if(j!==19)assert.equal(data.map[3][j][3],true)
    }
  }
})

test('Paint and module selections cannot advance A through an open interlock, and B stays available',()=>{
  const stops=[{type:1,start:90,end:null}]
  for(const id of [3,10])for(const lane of [0,1]){
    const {s,stats,data}=context(id,103,1,lane,stops)
    for(const [n,cell] of data.map[3].entries()){
      assert.equal(cell[4],!lane)
      assert.equal(Number.isFinite(markerTarget(s,stats,campus,n).time),!!lane)
    }
  }
})

test('Each spot-weld selection closes the real caps and centres the camera on the lit electrode',()=>{
  for(const lane of [0,1])for(const i of [0,1,2])for(let part=0;part<28;part++){
    const s={campus:2,shopLane:lane,shopStep:i,shopPart:part,t:101.5,stops:[]}
    s.t=workshopCycle(s,siteStats(s,campus),campus).highlight.time
    const {stats}=context(2,s.t,i,lane)
    const {gun,phase}=weldPoint(i,part)
    const {tools}=campus.process.weldCells.find(r=>r.lane===lane&&r.id===i)
    const [target]=detailShot(2,i,part,stats.lines[lane])
    near(stats.lines[lane].phase,phase)
    near(tools[gun].tip.position.z,0)
    assert.ok(tools[gun].flash.visible)
    const at=tools[gun].flash.getWorldPosition(new Vector3())
    near(at.distanceTo(new Vector3(...target)),.008)
    const {map}=workshopData(s,stats,campus)
    assert.equal(map[3][part][1],.5)
    assert.equal(map[3][part][3],true)
  }
})

test('The selected rack refers to a physical slot. At the crossing each skid passes through the same XY at its own level',()=>{
  for(const lane of [0,1]){
    const {s,stats,data}=context(5,110,0,lane)
    assert.equal(new Set(data.map[3].map(c=>c[5])).size,36)
    for(const [j,c] of data.map[3].entries()){
      const index=c[5]
      assert.equal(index%3,2-Math.floor(j/12))
      assert.equal(Math.floor(index/3),j%12)
      const info=workshopData({...s,shopPart:index},stats,campus)
      assert.ok(info.map[3][j][3])
      const r=campus.process.racks.find(r=>r.n===index+lane*36)
      assert.equal(info.facts[1][1][1],r.loaded?'车身在架':'空位')
      const [target]=detailShot(5,0,index,stats.lines[lane])
      near(target[0],SECTORS[5].bounds[0]-35.75+6.5*(j%12))
    }
    const k=context(5,100,7,lane).data.cycle.highlight
    const crossing=context(5,k.time,7,lane)
    const r=campus.routes.find(row=>row.lane===lane&&row.slot===SLOT.paintBridge+2)
    const at=r.conveyor.getWorldPosition(new Vector3())
    near(at.x,CROSSING[0]);near(at.y,CROSSING[1]);near(at.z,lane?TRANSFER.top:PAINT_LEVEL)
    near(crossing.data.chart.level,0)
  }
})

test('Cumulative weld and coating curves stay complete through handoff and only reset at the next body',()=>{
  for(const [id,i,max] of [[2,0,28],[2,1,28],[2,2,28],[3,1,100],[3,2,100]]){
    const {chart:c}=context(id,149.99,i).data
    assert.equal(c.level,max)
    assert.equal(c.values.at(-1),max)
    assert.ok(c.values.every((v,j)=>j===0||v>=c.values[j-1]))
    if(id===2){
      assert.equal(c.positions.length,c.values.length)
      for(const [j,v] of c.values.entries())if(j>0&&v!==c.values[j-1]){
        assert.equal(c.positions[j],c.positions[j-1])
        const when=c.positions[j]*TAKT+75
        assert.equal(context(id,when-.00001,i).data.chart.level,v-1)
        assert.equal(context(id,when+.00001,i).data.chart.level,v)
      }
    }
    assert.equal(context(id,150,i).data.chart.level,0)
  }
})

test('All 40 outlet links restore the actual gun and row, including vacant places',()=>{
  for(let plug=0;plug<40;plug++){
    const step=Math.floor(plug/20)
    const link=shopHash(6,step,0,plug)
    assert.deepEqual(shopLink(link),{id:6,lane:0,step,plug})
  }
  for(const hash of ['#shop-06/plug/00','#shop-06/plug/41','#shop-06/plug/-1','#shop-06/plug/1/extra'])assert.equal(shopLink(hash),null)
  assert.equal(shopHash(6,-1,0,4),'#shop-06')
})

test('The stacker cutaway only hides the inbound overhead conveyors during aisle close-ups',()=>{
  const incoming=campus.routes.filter(r=>r.slot===SLOT.paintBridge+2)
  assert.equal(incoming.length,2)
  for(const step of [0,1,-1,5,6,1]){
    const {s}=context(5,22,step,1)
    for(const r of incoming)assert.equal(r.conveyor.visible,step<0||step>=2)
    world.update(22,{...s,view:'top'})
    for(const r of incoming)assert.ok(r.conveyor.visible)
  }
})

test('A reel interrupted during a sector fly-in restores the intended framing, not a wall between sectors',()=>{
  const canvas={style:{},addEventListener(){},removeEventListener(){},getRootNode(){return this}}
  globalThis.innerWidth=1222
  globalThis.innerHeight=974
  const rig=createRig(canvas,()=>{})
  try{
    for(const id of Object.keys(WORKSHOPS).map(Number)){
      rig.campus(id,0,'3d',1.5)
      rig.update(.133)
      const saved=rig.bookmark()
      rig.update(1.6)
      const destination=rig.bookmark()
      rig.campus(0,0,'3d',0)
      rig.to(...saved,0)
      const actual=rig.bookmark()
      for(const j of [0,1])near(new Vector3(...actual[j]).distanceTo(new Vector3(...destination[j])),0)
    }
  }finally{
    rig.orbit.dispose()
    delete globalThis.innerWidth
    delete globalThis.innerHeight
  }
})

test('Track framing and the rack end columns remain accessible across display sizes',()=>{
  const canvas={style:{},addEventListener(){},removeEventListener(){},getRootNode(){return this}}
  for(const [w,h] of [[1222,974],[1600,900],[2560,1229]]){
    globalThis.innerWidth=w
    globalThis.innerHeight=h
    const rig=createRig(canvas,()=>{})
    const {s}=context(5,5)
    rig.campus(5,0,'3d',0)
    rig.camera.updateMatrixWorld()
    const point=new Vector3(...sitePoint([-145+29.25,21.894,5.88])).project(rig.camera)
    const hit=rig.pickEquipment((1+point.x)*w/2,(1-point.y)*h/2,s,campus)
    assert.equal(hit?.index,0)
    assert.equal(hit?.lane,1)
    for(const lane of [0,1])for(let t=0;t<86;t+=2.5){
      const p=lapPoint(t,lane),a=Math.cos(p.yaw),b=Math.sin(p.yaw)
      rig.chase(p,0,true)
      rig.update(0)
      rig.camera.updateMatrixWorld()
      for(const x of [-2.44,2.44])for(const y of [-1,1])for(const z of [0,1.58]){
        const corner=new Vector3(p.x+a*x-b*y,z,-p.y-b*x-a*y).project(rig.camera)
        assert.ok(Math.abs(corner.x)<.695&&Math.abs(corner.y)<.75,'track framing '+[w,h,corner.x,corner.y])
      }
    }
    rig.orbit.dispose()
  }
  delete globalThis.innerWidth
  delete globalThis.innerHeight
})

test('The replacement part enters a closed feed cassette and clears both doors before lifting',()=>{
  for(const id of [10,11])for(const lane of [0,1]){
    const row=campus.process.powerlines.find(c=>c.id===id&&c.lane===lane)
    for(const phase of [0,17.5,19,21.5,22,22.01,23,26,27,33,62,74.99]){
      context(id,TAKT+phase-lane*28,1,lane)
      for(const cell of row.cells.filter(c=>c.next)){
        assert.equal(cell.next.visible,phase>22)
        for(const shutter of cell.shutters){
          if(phase>=21.5&&phase<=23){
            assert.ok(shutter.visible)
            near(shutter.scale.x,1)
            if(phase>=22)near(shutter.position.z-cell.feed.position.z,.215+.926)
            else assert.ok(shutter.position.z-cell.feed.position.z>1.13)
          }
          if(phase<=18||phase>=27)assert.ok(!shutter.visible)
        }
      }
    }
  }
})

test('Replaying a charging phase boundary returns to that same plug and phase',()=>{
  let checks=0
  for(let n=0;n<40;n++)for(const t of [108,1200,2564.33,3201,4725.67,8400,17125.17,48000]){
    const s={campus:6,t,shopLane:0,shopStep:n<20?0:1,selectedPlug:n,stops:[]}
    const k=workshopCycle(s,siteStats(s,campus),campus)
    if(!k)continue
    for(const e of k.entries){
      if(!Number.isFinite(e.time)||e.time<0)continue
      const q={...s,t:e.time},a=workshopCycle(q,siteStats(q,campus),campus)
      near(a.phase,e.at,1e-5)
      assert.equal(a.current.index,e.index)
      checks++
    }
  }
  assert.ok(checks>700)
})

test('All eleven destinations are on the tour. Ten dashboards have unique step links, camera anchors and station data',()=>{
  assert.deepEqual(PARK_TOUR.slice().sort((a,b)=>a-b),SECTORS.map((_,i)=>i))
  assert.equal(Object.keys(WORKSHOPS).length,10)
  assert.equal(STATIONS.length,8)
  for(const id of PARK_TOUR){
    if(id===0||id===4)continue
    const steps=WORKSHOPS[id].steps
    for(const lane of HALLS.includes(id)?[0,1]:[0]){
      for(let i=-1;i<steps.length;i++){
        const {s,stats,data}=context(id,111,i,lane)
        assert.deepEqual(shopLink(shopHash(id,i,lane)),{id,lane,step:i})
        assert.equal(data.metrics.length,4)
        assert.equal(data.rows.length,steps.length)
        assert.equal(data.facts[1].length,4)
        assert.ok(data.chart.values.every(x=>Number.isFinite(x)&&x>=0&&x<=data.chart.max+.51),id+' · '+i)
        assert.ok(data.chart.cursor>=0&&data.chart.cursor<=1)
        assert.doesNotMatch(JSON.stringify(data),/NaN|undefined/)
        assert.equal(data.step,steps[i===-1?mainStep(id):i])
        if(i<0)continue
        const path=locationTrail(s)
        assert.equal(path.at(-1).label,steps[i].code+' '+steps[i].name)
        assert.equal(backAction(s),'shopOverview')
        if(HALLS.includes(id))assert.equal(path.at(-2).label,lane?'B 线':'A 线')
        const shot=workshopShot(id,i,lane,rackPose(stats.lines[lane]),null)
        const [target,eye]=shot.map(sitePoint)
        assert.ok(eye.every(Number.isFinite)&&target.every(Number.isFinite))
        assert.ok(new Vector3(...eye).distanceTo(new Vector3(...target))>1)
        if(HALLS.includes(id)&&id!==5)near(shot[0][1],SECTORS[id].bounds[1]+(lane?8:-8)+steps[i].at[1])
      }
    }
  }
  for(const hash of ['#shop-10/Z/8','#shop-10/A/0','#shop-99','#shop-04','#shop-07/B','#shop-06/5'])assert.equal(shopLink(hash),null)
})
test('Dragging a curve stays on the current workpiece and respects unresolved and recorded stops',()=>{
  for(const key in WORKSHOPS){
    const id=+key
    for(const lane of HALLS.includes(id)?[0,1]:[0])for(let idx=-1;idx<WORKSHOPS[id].steps.length;idx++){
      for(const t of [0,108,200.17,61435.5]){
        const s={campus:id,t,shopLane:lane,shopStep:idx,stops:[{start:92,end:104,type:1}]}
        const before=siteStats(s,campus)
        const cycle=workshopCycle(s,before,campus)
        if(!cycle)continue
        for(const fraction of [0,.08,.322,.651,.99,1]){
          const cursor=fraction*cycle.duration
          const after={...s,t:cycle.seek(cursor)}
          assert.ok(Number.isFinite(after.t)&&after.t>=0)
          const stats=siteStats(after,campus)
          const next=workshopCycle(after,stats,campus)
          const linked=id!==1&&HALLS.includes(id)
          if(linked)assert.equal(stats.lines[lane].cycle,before.lines[lane].cycle)
          const lower=linked&&lane&&before.lines[lane].cycle===0?SHIFT.bias[lane]:0
          near(next.phase,Math.max(lower,Math.min(cursor,cycle.duration-.001)),.0001)
        }
      }
    }
  }
  const stops=[{start:80,end:90,type:1},{start:120,end:null,type:2}]
  for(const id of [2,3,5,10,11])for(const t of [110,140]){
    const s={campus:id,t,shopStep:1,shopLane:0,stops}
    const c=workshopCycle(s,siteStats(s,campus),campus)
    near(c.seek(1),76)
    near(c.seek(20),105)
    near(c.seek(65),120)
    near(c.seek(75),120)
  }
})

test('Phase controls land on their own boundaries, including the B line press and a recorded stop',()=>{
  const released=command(218,command(108,[],2).stops,0)
  for(const id of [...HALLS,7,8,9,6])for(const lane of [0,1]){
    const i=mainStep(id)
    const {s,stats}=context(id,87575,i,lane,released.stops)
    const c=workshopCycle(s,stats,campus)
    for(const e of c.entries){
      const after={...s,t:e.time}
      const actual=workshopCycle(after,siteStats(after,campus),campus)
      near(actual.phase,e.at,.00001)
      assert.equal(actual.current.label,e.label,id+' / '+lane+' / '+e.at)
      assert.ok(actual.previous.every(row=>row.time<=e.time+.0001))
    }
  }
  assert.equal(pressPose(221.505,1).name,'闭模保压')
})
test('Four power lines insert complete units before tool withdrawal and hand off the same VIN to CH-40',()=>{
  const {powerlines}=campus.process
  assert.equal(powerlines.length,4)
  for(const line of powerlines){
    const {id,lane,cells,products}=line
    for(const t of [0,3,7,13,18,23,29,30,34,42,44,51,58,63,74.99999]){
      const wall=TAKT*3+t-lane*28
      const {stats}=context(id,wall,4,lane)
      const s=stats.lines[lane]
      const pose=powerPose(s,id)
      const last=products.at(-1)
      assert.equal(last.pallet.userData.vin,vin(readLine(wall+TAKT,lane),3,lane))
      assert.equal(last.pallet.userData.vin,powerUnit(s,4))
      near(cells[0].scan.position.x,pose.scanX)
      for(let i=1;i<=3;i++){
        const cell=cells[i],part=products[i+1].pieces[i]
        if(t<=42){
          near(cell.beam.position.y,part.position.y)
          near(cell.tool.position.z,part.position.z)
        }
        if(t>=30){
          near(part.position.y,0);near(part.position.z,DATUM)
        }
        if(t>=62)near(cell.beam.position.y,3)
        near(cell.feed.position.z-.14,cell.piston.position.z+cell.piston.scale.z)
        assert.ok(cell.piston.scale.z>0)
      }
      for(const [j,socket] of cells[3].sockets.entries()){
        const [x,y,z]=boltPattern(id)[j]
        assert.deepEqual(socket.position.toArray(),[x,y,z+pose.socketGap])
        near(socket.rotation.z,-pose.turn)
        const [cameraTarget]=detailShot(id,3,j,s)
        const position=socket.getWorldPosition(new Vector3())
        near(position.x,cameraTarget[0]);near(position.y,cameraTarget[1]);near(position.z+.056,cameraTarget[2])
        const bolt=products[4].pieces[3].fasteners[j]
        near(bolt.position.z,z+RUN_DOWN+.0015*bolt.rotation.z/(2*Math.PI))
        if(t<=43){
          const a=socket.getWorldPosition(new Vector3()),b=bolt.getWorldPosition(new Vector3())
          near(a.distanceTo(b),0)
          near(socket.rotation.z,bolt.rotation.z)
        }else{
          near(bolt.position.z,z)
          near(bolt.rotation.z,-14*Math.PI)
        }
        near(last.pieces[3].fasteners[j].position.z,z)
      }
      near(cells[4].tool.position.z,pose.testZ)
      if(id===11)near(cells[4].tip.rotation.z,last.pieces[2].rotation.z)
    }
    for(const {pallet,i} of products.slice(0,-1))near(pallet.position.x,POWER_X[i+1])
  }
})
test('Weld current, paint, scanner and spindle speed stop on A only. Recorded holds are not skipped on a seek',()=>{
  for(const mode of [1,2]){
    const stop=command(108,[],mode)
    for(const id of [2,3,10,11]){
      for(const i of id>=10?[3,4]:[1]){
        const {stats,data}=context(id,stop.t+38,i,0,stop.stops)
        assert.ok(data.cycle.held)
        assert.ok(data.cycle.entries.some(e=>!Number.isFinite(e.time)))
        if(id===2){
          for(const c of campus.process.weldCells)for(const g of c.tools){
            const expected=weldPose(stats.lines[c.lane].p,c.id,g.hand,g.side)
            assert.equal(g.flash.visible,!!c.lane&&expected.fire)
          }
        }else if(id===3){
          for(const b of campus.process.booths)assert.equal(b.spray.visible,!!b.lane&&paintPass(stats.lines[b.lane].p).spraying)
          for(const b of campus.process.inspectionBars)assert.equal(b.pulse.visible,inspection(stats.lines[b.lane]).scanning)
        }else if(i===3||id===11){
          near(data.chart.level,0)
          assert.ok(data.chart.values.some(v=>v>0))
        }
        const other=context(id,stop.t+38,i,1,stop.stops)
        assert.ok(!other.data.cycle.held)
        assert.ok(other.data.cycle.entries.every(e=>Number.isFinite(e.time)))
      }
    }
  }
})
test('The double-ended fork exchanges one body between slots and inventory changes only on contact',()=>{
  for(const l of [0,1])for(const cycle of [2,3]){
    const stk=campus.process.stackers[l]
    const total=+rackMap(readLine(cycle*75-l*28,l)).filter(Boolean).length
    for(let p=0;p<=75;p+=.5){
      const t=cycle*75+p-l*28,lines=[readLine(t),readLine(t,1)]
      campus.insides[5].visible=true
      campus.process.update(t,lines)
      const r=rackPose(lines[l]),map=rackMap(lines[l])
      const loaded=campus.process.racks.filter(e=>e.lane===l&&e.loaded)
      assert.equal(loaded.length+Number(r.loaded),total)
      assert.deepEqual(loaded.map(e=>e.n%36),map.flatMap((v,j)=>v?[j]:[]))
      for(const [i,arm] of stk.forks.entries())near(arm.position.y,(i+1)*r.y/3)
      if(r.loaded)near(stk.carrier.root.position.y,stk.forks[2].position.y)
      if(p>=22&&p<=52)near(r.y,0)
    }
  }
})
test('Charging, transporter verification, timing and utilities use the actual 3D device readings',()=>{
  for(const t of [13,78.9,117,300,2370,26716,32094]){
    const {stats}=context(6,t)
    for(const c of campus.charging){
      const {data}=context(6,t,c.n<20?0:1,0,[],c.n)
      assert.equal(data.map[3][c.n][3],true)
      const value=stats.connected.find(p=>p.n===c.n)
      if(chargeConnected(c.n)){
        near(data.chart.level,value.power,.051)
        assert.equal(c.pulse.visible,value.power>0)
      }else assert.equal(data.cycle,null)
    }
    for(const [i,carrier] of campus.carriers.entries()){
      const {data}=context(7,t,i)
      const k=shippingPose(t,i)
      near(carrier.bar.position.y,k.along)
      assert.equal(carrier.pulse.visible,k.scanning)
      assert.equal(data.map[3].filter(c=>c[1]!==0).length,carrier.loaded)
    }
    for(const [i,c] of campus.testCars.entries()){
      const {data}=context(8,t,i)
      const pose=lapPoint(t+c.offset,c.lane)
      near(data.chart.level,3.6*pose.speed,.051)
      near(c.car.root.position.x,pose.x)
    }
    const utility=context(9,t)
    const feed=plantFeed(t,stats.demand,stats.solar)
    near(utility.data.metrics[2][1],Math.abs(feed.balance),.51)
    for(const [i,r] of campus.fans.entries()){
      const rpm=(fanPose(t+.001,i).angle-fanPose(t-.001,i).angle)*30/(Math.PI*.002)
      near(fanPose(t,i).rpm,rpm)
      near(r.rotation.z,fanPose(t,i).angle)
    }
  }
})
