import {VISITS,traceWindow,colourOf} from './flow.js'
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
export function traceStrip(el,trace){
  el.hidden=!trace
  if(!trace)return
  const {id,lane,windows,index}=trace
  el.querySelector('i').style.backgroundColor=colourOf(id)
  el.querySelector('strong').textContent=labelVin(id)
  el.querySelector('#traceName small').textContent=(lane?'B':'A')+' 线 · 单车追溯'
  el.querySelector('#visits').innerHTML=VISITS.map(({name},i)=>{
    const window=windows[i]
    const label=window?stamp(window.at):trace.historical?'开屏前':'联锁中'
    const attrs=i===index?'class="on" aria-current="step"':''
    return '<button data-visit="'+i+'" '+attrs+(window?'':' disabled')+'>'+name+'<small>'+label+'</small></button>'
  }).join('')
}
