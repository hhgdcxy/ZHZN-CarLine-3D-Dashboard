import {test} from 'node:test'
import assert from 'node:assert/strict'
import {PerspectiveCamera,Vector3} from 'three'
import {createLayout} from '../src/layout.js'
import {aerialFrame,labelPosition} from '../src/aerialLayout.js'
import {sectorAnchor,sitePoint,SECTORS} from '../src/campusPlan.js'
import {siteStats,plantTotals,recentDepartures,sitePowerSeries} from '../src/sitePanel.js'
import {command,stamp,SHIFT,vehicleRecord,vehicleRecords} from '../src/telemetry.js'
import {pressPose,paintPass} from '../src/process.js'
import {handover} from '../src/flow.js'

const {campus}=createLayout()
const read=(t,stops=[],id=0,lane=0)=>siteStats({t,stops,campus:id,shopLane:lane},campus)

test('Plant KPIs and recent cars reconcile to both shift records, even during a prolonged stop',()=>{
  const opening=plantTotals(read(108))
  assert.deepEqual([opening.plan,opening.expected,opening.total,opening.wip,opening.uph],[768,258,248,16,96])
  assert.equal(opening.quality,244/248)
  const stop=command(143,[],1)
  const resumed=command(stop.t+3803.1,stop.stops,0)
  const before=read(stop.t,stop.stops)
  const during=read(stop.t+3700,stop.stops)
  assert.equal(plantTotals(during).uph,48)
  assert.equal(before.totals[0].total,during.totals[0].total)
  assert.notEqual(before.totals[1].total,during.totals[1].total)
  for(const stats of [before,during,read(resumed.t+352,resumed.stops),read(resumed.t+1530,resumed.stops)]){
    const rows=stats.lines.flatMap(line=>vehicleRecords(line))
    const totals=plantTotals(stats)
    assert.equal(totals.total,rows.length)
    assert.equal(totals.rejected,rows.filter(r=>!r.firstPass).length)
    assert.equal(totals.quality,rows.filter(r=>r.firstPass).length/rows.length)
    const latest=recentDepartures(stats)
    assert.deepEqual(latest.map(row=>row.n),rows.sort((a,b)=>b.time-a.time).slice(0,4).map(row=>row.n))
    for(const item of latest){
      const report=vehicleRecord(stats.lines[item.line],item.n)
      assert.equal(item.serial,report.serial)
      assert.equal(item.time,report.time)
      assert.equal(item.firstPass,report.firstPass)
      assert.ok(item.time<=stats.t)
    }
  }
})

test('Plant history is empty at shift change, and time labels remain correct through midnight',()=>{
  for(const [i,start] of ['16:00:00','00:00:00','08:00:00'].entries()){
    const t=SHIFT.duration*(i+1)-SHIFT.history
    const stats=read(t+.000004)
    const k=plantTotals(stats)
    assert.equal(k.quality,null)
    assert.equal(k.attainment,null)
    assert.deepEqual(recentDepartures(stats),[])
    assert.equal(stamp(k.start),start)
    assert.equal(stamp(k.end),stamp(t+SHIFT.duration))
    assert.equal(recentDepartures(read(t+48)).length,1)
    assert.equal(recentDepartures(read(t+76)).length,2)
  }
  assert.equal(stamp(108-6*3600),'04:41:48')
  assert.equal(stamp(-SHIFT.history-8*3600-1),'23:59:59')
})

test('The two power series reproduce the charge pedestals and solar model on a backward seek',()=>{
  for(const t of [108,48000,1272.5])for(const hours of [1,6]){
    const stats=read(t),series=sitePowerSeries(stats,hours)
    assert.equal(series.length,61)
    assert.equal(series[0].time,t-hours*3600)
    assert.equal(series[60].time,t)
    assert.equal(series[60].demand,stats.demand)
    assert.equal(series[60].solar,stats.solar)
    for(const p of series){
      const sample=read(p.time,[],9)
      assert.equal(p.demand,sample.demand)
      assert.equal(p.solar,sample.solar)
      assert.equal(sample.active,sample.connected.filter(c=>c.remaining>0).length)
      assert.ok(sample.soc>=22&&sample.soc<=84)
      assert.ok(p.solar>=0&&p.solar<=sample.pvPeak)
    }
    assert.deepEqual(sitePowerSeries(read(t),hours),series)
  }
  assert.equal(read(48000).solar,0)
  assert.equal(read(108).connected.length,33)
  assert.equal(campus.charging.length,40)
  assert.equal(campus.occupancy.capacity,campus.carriers.reduce((n,c)=>n+c.capacity,0))
  assert.equal(campus.occupancy.loaded,campus.carriers.reduce((n,c)=>n+c.loaded,0))
  assert.deepEqual(campus.carriers.map(c=>c.loaded),[6,6,4])
})

test('Shop rows use the chosen lane, the actual equipment cycle and the visible rack inventory',()=>{
  const stop=command(108,[],1)
  for(const t of [0,24,39.2,66,stop.t+25.7])for(const lane of [0,1]){
    const s=read(t,stop.stops).lines[lane]
    const k=campus.process.status(t,s)
    assert.equal(k.coverage,paintPass(s.p).coverage)
    assert.equal(k.height,handover(s).sendZ)
    assert.equal(k.press.lift,pressPose(t,lane).lift)
    assert.deepEqual(read(t,stop.stops,2,lane).items[0],[(lane?'B':'A')+' 线本轮焊点',k.points+' / 84'])
    assert.equal(read(t,stop.stops,3,lane).items[0][1],k.coating)
    const inventory=read(t,stop.stops,5,lane).items
    assert.equal(inventory.at(-1)[1],k.outlet)
    const {lines}=read(t,stop.stops)
    campus.insides[5].visible=true
    campus.process.update(t,lines)
    assert.equal(inventory[0][1],campus.process.racks.filter(r=>r.loaded).length+' / 72 台')
    if(s.hold){
      assert.equal(k.firing,0)
      assert.deepEqual([k.coating,k.outlet,k.weld],Array(3).fill('联锁等待'))
    }else assert.notEqual(k.weld,'联锁等待')
  }
})

test('Aerial presets clear both rails and dock and keep all eleven labels separate at every UI scale',()=>{
  const screens=[[1175,973],[1280,720],[1366,768],[1920,1080],[2560,1229],[3440,1440],[1024,1024]]
  for(const [w,h] of screens)for(let zoom=70;zoom<=100;zoom++)for(const [angle,mode] of [[0,'3d'],[1,'3d'],[0,'top'],[0,'front'],[0,'side']]){
    const scale=Math.min(w/1600,h/900)*zoom/100
    const width=w/scale,height=h/scale,aspect=w/h
    const fov=36*Math.max(1,Math.min(1.63,1.65/aspect))
    const [target,eye]=aerialFrame({width,height},angle,mode,fov)
    const camera=new PerspectiveCamera(fov,aspect,.094,1750)
    camera.position.fromArray(eye)
    camera.lookAt(...target)
    camera.updateMatrixWorld()
    const project=coords=>{
      const p=new Vector3(...sitePoint(coords)).project(camera)
      assert.ok(p.z>=-1&&p.z<=1)
      return [(1+p.x)*width/2,(1-p.y)*height/2]
    }
    const [cx,cy,dx,dy]=SECTORS[0].bounds
    for(const x of [-dx/2,dx/2])for(const y of [-dy/2,dy/2]){
      const [u,v]=project([cx+x,cy+y,0])
      assert.ok(u>336&&u<width-336&&v>133&&v<height-172)
    }
    if(mode==='front'||mode==='side')continue
    const placed=[]
    for(let id=1;id<SECTORS.length;id++){
      const [x,y]=project(sectorAnchor(id))
      const tag=labelPosition(x,y,placed,width,height,true)
      assert.ok(tag,'Hidden sector '+id+' at '+[w,h,zoom,angle,mode].join('/'))
      assert.ok(tag.x-54>336&&tag.x+54<width-336)
      assert.ok(tag.y-30>133&&y+23<height-172)
      assert.ok(Math.abs(tag.x+tag.shift-x)<1e-7)
      assert.ok(Math.abs(tag.y+tag.lift-y)<1e-7)
      for(const prev of placed)assert.ok(Math.abs(tag.x-prev.x)>=108||Math.abs(tag.y-prev.y)>=34)
      placed.push(tag)
    }
    assert.equal(placed.length,11)
  }
})
