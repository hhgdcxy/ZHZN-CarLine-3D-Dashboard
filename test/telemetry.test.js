import {test} from 'node:test'
import {strict as assert} from 'node:assert'
import {axisResults,command,eventsFor,electricSamples,insulationReading,lineAt,lineTotals,productionTime,
  stationReading,vehicleRecords,wallTime,shiftCSV,SHIFT,stamp,measurement} from '../src/telemetry.js'
import {vin,TAKT} from '../src/simulation.js'

test('Shift output, target, last hour, and OEE use a single accounting interval',()=>{
  for(const lane of [0,1]){
    const l=lineAt(108,[],lane)
    const m=lineTotals(l)
    assert.equal(m.total,SHIFT.previous[lane]+1)
    assert.equal(m.expected,129)
    assert.equal(m.uph,48)
    assert.equal(m.lastTen,75)
    assert.equal(m.running+m.lost,m.elapsed)
    assert.equal(m.good+m.rejected,m.total)
    assert.ok(Math.abs(m.oee-m.good*SHIFT.idealCycle/m.elapsed)<1e-10)
    assert.equal(stamp(108),'10:41:48')
    assert.equal(m.plan,384)
    assert.ok(m.oee<1&&m.performance<=1)
    const rows=vehicleRecords(l)
    assert.equal(rows.length,m.total)
    assert.equal(rows.filter(r=>!r.firstPass).length,m.rejected)
    assert.equal(new Set(rows.map(r=>r.n)).size,rows.length)
    for(const rec of rows){
      assert.equal(rec.n,rec.wheel.n)
      assert.equal(rec.n,rec.pack.n)
      assert.equal(rec.insulation,insulationReading(rec.n))
      assert.ok(rec.time<=l.wall)
    }
  }
})
test('CH-40: stop, inspect #07, restore, cross downstream stations and export the same VIN',()=>{
  const {t,stops}=command(108,[],1)
  const failure=lineAt(t,stops)
  assert.equal(failure.fault,true)
  assert.equal(axisResults(failure).passed,15)
  assert.deepEqual(axisResults(failure).values.filter((v,i)=>v<112||v>118),[111.2])
  assert.equal(stationReading(failure,3).stage,'alarm')
  assert.equal(stationReading(failure,6).stage,'hold')
  const serial=vin(failure,3)
  const at=lineAt(t+155,stops)
  assert.equal(at.t,failure.t)
  assert.equal(lineTotals(at).total,lineTotals(failure).total)
  assert.equal(lineTotals(at).lost-lineTotals(failure).lost,155)
  assert.ok(lineTotals(at).oee<lineTotals(failure).oee)
  assert.ok(lineAt(t+155,stops,1).cycle>lineAt(t,stops,1).cycle)
  assert.ok(!eventsFor(lineAt(t+155,stops,1)).some(e=>e.tag==='alarm'))
  assert.equal(eventsFor(at)[0].tag,'alarm')
  assert.ok(eventsFor(at).every(e=>e.time<=t))
  const resumed=command(t+155,stops,0)
  const live=lineAt(resumed.t,resumed.stops)
  const torque=axisResults(live)
  assert.equal(live.t,failure.t)
  assert.equal(torque.n,serial)
  assert.equal(torque.retry,true)
  assert.equal(torque.passed,16)
  assert.equal(torque.values[6],measurement('pack',serial,6))
  assert.equal(eventsFor(live)[0].tag,'retry')
  const end=lineAt(resumed.t+5*75,resumed.stops)
  const row=vehicleRecords(end).find(r=>r.n===serial)
  assert.ok(row)
  assert.equal(row.firstPass,false)
  assert.equal(row.pack.retry,true)
  assert.equal(row.wheel.passed,20)
  const csv=shiftCSV(end).split('\r\n')
  assert.equal(csv.length,lineTotals(end).total+1)
  const record=csv.find(r=>r.includes(row.serial)).split(',')
  assert.equal(record[5],'111.2')
  assert.equal(+record[12],torque.values[6])
  assert.ok(csv.every(s=>s.split(',').length===42))
})
test('Historical samples remain stable until the physical inspection window closes',()=>{
  const l=lineAt(100)
  const initial=electricSamples(l)
  const last=electricSamples(lineAt(124.99))
  assert.deepEqual(initial,last)
  const next=electricSamples(lineAt(125))
  assert.deepEqual(next.slice(0,-1),last.slice(1))
  assert.equal(next.at(-1).n,vin(lineAt(125),6))
  assert.equal(next.at(-1).time,125)
  assert.deepEqual(axisResults(lineAt(108),'wheel'),axisResults(lineAt(118),'wheel'))
  assert.ok(!axisResults(lineAt(118),'wheel').current)
  assert.equal(axisResults(lineAt(124),'wheel').passed,20)
  assert.ok(axisResults(lineAt(124),'wheel').current)
})
test('Two distinct stops and a replay keep the production clock continuous',()=>{
  let {t,stops}=command(114,[],1)
  const t1=t
  stops=command(t+24,stops,0).stops
  const second=command(t+100,stops,2)
  const t2=second.t
  stops=command(t2+41,second.stops,0).stops
  assert.equal(hold(stops,t1+17),1)
  assert.equal(hold(stops,t2+.5),2)
  assert.equal(hold(stops,t2+42),0)
  assert.ok(!lineAt(t2+1,stops,1).hold)
  for(let wall=0;wall<650;wall+=.25){
    const t=productionTime(wall,stops)
    const inverse=wallTime(t,stops)
    if(!hold(stops,wall)&&Math.abs(wall-(t1+24))>.0001&&Math.abs(wall-(t2+41))>.0001)assert.ok(Math.abs(wall-inverse)<1e-6)
    assert.ok(productionTime(wall+.2,stops)>=t-1e-7)
    assert.equal(productionTime(wall,stops,1),wall)
  }
  function hold(stops,t){return lineAt(t,stops).hold?.type||0}
})
test('A long presentation resets the shift counters, never the VIN sequence',()=>{
  const t=SHIFT.duration-SHIFT.history
  for(const l of [0,1]){
    const line=lineAt(t,[],l)
    const start=lineTotals(line)
    assert.equal(start.total,0)
    assert.equal(start.elapsed,0)
    assert.equal(start.lost,0)
    assert.equal(stamp(t),'16:00:00')
    assert.ok(Number.isFinite(start.oee))
    assert.equal(lineTotals(lineAt(t+TAKT,[],l)).total,1)
  }
})
