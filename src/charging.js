import {mod} from './routes.js'
import {clamp} from './simulation.js'

export function stationPower(t,n){
  // Constant-power charge to 70% followed by a taper. Integral is used for a coherent virtual SOC.
  const cap=100
  const start=22+mod(n*17,23)
  const fullRate=68+mod(n*13,29)
  const secPerPct=cap*36/fullRate
  const to70=(70-start)*secPerPct
  const tail=28*secPerPct
  const total=to70+tail
  const age=mod(t+n*617,total+193)
  const f=clamp((age-to70)/tail)
  const pct=age<to70?start+age/secPerPct:70+28*(f-.5*f*f)
  // Use one end condition for the badge, gauge and indicator lamp. At the
  // exact end of the taper 1-f can still be a positive floating-point residue.
  const remaining=total-age>1e-7?total-age:0
  const power=remaining?fullRate*(1-f):0
  return {n,pct,power,remaining,energy:(pct-start)*cap/100}
}

// The map, physical indicator band and the close-up display share the same
// occupancy and time. An empty bay must never show a simulated battery.
export function chargeStatus(reading){
  if(!reading)return {label:'空闲',color:'#489eef'}
  return reading.power>0?{label:'充电中',color:'#2bf5ac'}:{label:'已达目标',color:'#ffbd30'}
}
export function chargeKW(reading){
  const value=reading?.power??0
  return value>0&&value<.1?'＜0.1 kW':value.toFixed(1)+' kW'
}
export function chargeReadout(n,reading){
  const {label,color}=chargeStatus(reading)
  const id=(n<20?'A':'B')+' · '+String(n+1).padStart(2,'0')
  const pct=reading?reading.pct.toFixed(1)+'%':'等待接入'
  const kw=chargeKW(reading)
  return {id,label,color,pct,kw}
}
