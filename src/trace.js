import {VISITS,traceWindow,visitWindow,visitTime,colourOf} from './flow.js'
import {powerUnit,powerSlot} from './powerline.js'
import {WORKSHOPS,mainStep} from './workshopPlan.js'
import {lineAt,labelVin,stamp} from './telemetry.js'
import {vin} from './simulation.js'

// A job starts on the centre welding nest. Pick the running lane when A is
// interlocked. Do not erase, close or jump through an unacknowledged hold.
export function pickTrace(s,lane=+s.stops.some(stop=>stop.end==null),storedId=null){
  const line=lineAt(s.t,s.stops,lane)
  const id=storedId??vin(line,VISITS[0].slot,lane)
  const windows=VISITS.map((_,i)=>traceWindow(id,i,s.stops,lane))
  return {id,lane,windows,historical:storedId!==null}
}
export const traceVisit=trace=>(trace.visits??VISITS)[trace.index]

// Kit production runs in parallel with trim. The last powertrain check
// shares a VIN and a cycle with its counterpart in the neighbouring hall.
export function pickComponentTrace(s){
  const {campus,shopLane:lane,stops}=s
  const index=s.shopStep>=0?s.shopStep:mainStep(campus)
  const line=lineAt(s.t,stops,lane)
  const id=powerUnit(line,index)
  const station=(sector,step)=>{
    const {name,phase}=WORKSHOPS[sector].steps[step]
    return {name,phase,slot:powerSlot(step),sector,step}
  }
  const visits=WORKSHOPS[campus].steps.map((_,i)=>station(campus,i))
  visits.push(station(campus===10?11:10,4),...VISITS.filter(v=>v.slot>=3))
  const windows=visits.map(v=>visitWindow(id,v,stops,lane))
  const skipped=visits.map(v=>visitTime(id,v,stops,lane)<0?'开屏前':'联锁中')
  const startIndex=windows[index]?index:windows.findLastIndex((w,i)=>w&&i<index)
  return {id,lane,visits,windows,skipped,startIndex,component:true}
}
export function traceStrip(el,trace){
  el.hidden=!trace
  if(!trace)return
  const {id,lane,windows,index,visits=VISITS}=trace
  el.querySelector('i').style.backgroundColor=colourOf(id)
  el.querySelector('strong').textContent=labelVin(id)
  el.querySelector('#traceName small').textContent=(lane?'B':'A')+' 线 · '+(trace.component?'配套追溯':'单车追溯')
  el.querySelector('#visits').innerHTML=visits.map(({name},i)=>{
    const window=windows[i]
    const label=window?stamp(window.at):trace.skipped?.[i]??(trace.historical?'开屏前':'联锁中')
    const future=window&&window.at>trace.origin?.t
    const attrs=(i===index?'class="on" aria-current="step"':'')+(future?' title="后续工序仿真预演"':'')
    return '<button data-visit="'+i+'" '+attrs+(window?'':' disabled')+'>'+name+'<small>'+label+'</small></button>'
  }).join('')
}
