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
  const period=total+193,raw=mod(t+n*617,period)
  const age=period-raw<1e-7?0:raw
  const f=clamp((age-to70)/tail)
  const pct=age<to70?start+age/secPerPct:70+28*(f-.5*f*f)
  // Use one end condition for the badge, gauge and indicator lamp. At the
  // exact end of the taper 1-f can still be a positive floating-point residue.
  const remaining=total-age>1e-7?total-age:0
  const power=remaining?fullRate*(1-f):0
  return {n,pct,power,remaining,energy:(pct-start)*cap/100,age,total,to70,fullRate,start}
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

// Same three cubic segments as the moulded lead in campus_transport.py.
const lead=[[-.418,3.513,.57],[-.766,3.489,.567],[-1.391,3.328,.211],[-1.475,2.919,.199],
  [-1.54,2.587,.182],[-1.498,1.782,.164],[-1.323,1.805,.322],
  [-1.221,1.813,.395],[-1.182,1.895,.463],[-1.152,1.945,.512]]
export function chargePulse(t,n){
  const at=mod(t*.48+n*.31,1)*3
  const k=Math.floor(at),p=at-k,q=1-p,i=k*3
  return lead[i].map((v,j)=>q*q*q*v+3*q*q*p*lead[i+1][j]+3*q*p*p*lead[i+2][j]+p*p*p*lead[i+3][j])
}
export function chargeReadout(n,reading){
  const {label,color}=chargeStatus(reading)
  const id=(n<20?'A':'B')+' · '+String(n+1).padStart(2,'0')
  const pct=reading?reading.pct.toFixed(1)+'%':'等待接入'
  const kw=chargeKW(reading)
  return {id,label,color,pct,kw}
}
