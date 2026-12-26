import {TAKT,paints,vin,mix,span} from './simulation.js'
import {mod} from './routes.js'
import {SHIFT,wallTime} from './telemetry.js'

// One integer slot per takt. At a handover, slot k at cycle n and k+1 at n+1
// refer to the same body. Slot zero is the first RFID reader in final assembly.
export const SLOT=Object.freeze({
  floor:-30,weld:-29,whiteBridge:-24,paint:-23,paintBridge:-18,
  buffer:-15,outbound:-7,bridge:-6,inbound:-5,queue:-4,receive:0
})
export const colourOf=id=>paints[mod(id+3,paints.length)]
export const colourAt=(s,slot)=>colourOf(vin(s,slot,s.line))
export const TRANSFER={send:-105,from:-98.5,to:-87.55,receive:-83.13,queue:-75,top:6.617,low:.56}

// The PBS outlet loads the high bridge first, then returns empty before the
// incoming skid advances. The receiving lift is at the upper stop across t=0.
export function handover(s){
  const {phase:p,travel}=s
  const {send,from,to,receive,queue,top,low}=TRANSFER
  const raise=span(p,7,24),unload=span(p,26,48)
  const sendZ=mix(low,top,raise-span(p,50,60))
  const enter=span(p,1,12),lower=span(p,14,33)
  const receiveZ=mix(top,low,lower-span(p,71,75))
  const sendX=mix(send,from,unload)
  const bridgeX=mix(from,to,span(p,0,TAKT))
  const receiveX=mix(mix(to,receive,enter),queue,travel)
  return {sendZ,receiveZ,sendX,bridgeX,receiveX,
    bodyOutZ:mix(low,top,raise),bodyInZ:mix(top,low,lower),
    outlet:p<7?'出库定位':p<24?'带载上升':p<48?'送入连廊':p<60?'空载下降':'等待接车',
    inlet:p<12?'连廊接车':p<33?'带载下降':p<62?'等待移送':p<71?'移交总装':'空载回升'}
}

// Observation points in the same production history as the shift report.
export const VISITS=[
  {name:'白车身焊装',slot:SLOT.weld+2,sector:2,phase:31.01},
  {name:'色漆喷涂',slot:SLOT.paint+2,sector:3,phase:34.6},
  {name:'缓存出库',slot:SLOT.outbound,sector:5,phase:18},
  {name:'高架输送',slot:SLOT.bridge,sector:5,phase:37.5},
  {name:'总装接车',slot:SLOT.inbound,sector:5,phase:25},
  {name:'拆门',slot:0,phase:28},
  {name:'电池合装',slot:3,phase:43.6},
  {name:'四轮拧紧',slot:5,phase:45.3},
  {name:'绝缘检测',slot:6,phase:50.1},
  {name:'整车下线',slot:7,phase:64}
]
export function visitTime(id,visit,stops=[],lane=0){
  const cycle=id-vin({cycle:0},visit.slot,lane)
  return wallTime(cycle*TAKT-SHIFT.bias[lane]+visit.phase,stops,lane)
}

export function traceWindow(id,index,stops=[],lane=0){
  const visit=VISITS[index]
  const at=visitTime(id,visit,stops,lane)
  if(!Number.isFinite(at)||at<0)return null
  const from=Math.max(0,visitTime(id,{...visit,phase:0},stops,lane))
  const to=visitTime(id,{...visit,phase:TAKT-.05},stops,lane)
  const end=Number.isFinite(to)?to:stops.find(h=>h.end==null).start
  return {from,at,end}
}

export function transferStatus(line,slot){
  if(line.hold)return '联锁等待'
  if(slot===SLOT.outbound)return handover(line).outlet
  if(slot===SLOT.inbound)return handover(line).inlet
  return '连廊转运'
}
