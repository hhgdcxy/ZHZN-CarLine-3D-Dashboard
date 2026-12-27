import {clamp,mix,span} from './simulation.js'
import {mod} from './routes.js'
import {SHIFT} from './telemetry.js'
export const RACK_ENDS=[3,29]
const START_X=-29.25,END_X=22.75,LOW=.397,HIGH=LOW+2*2.189
export function rackPose(s){
  // One stock body changes storage location every cycle, in both directions.
  // Its fork is the support until the skid comes to rest on the other rack.
  const t=s.phase,dir=mod(s.cycle,2),side=s.line?1:-1
  const from=RACK_ENDS[dir],to=RACK_ENDS[1-dir]
  const fork=span(t,1,9)-span(t,14,22)+span(t,52,60)-span(t,65,73)
  const travel=span(t,22,52)
  const q=dir?1-travel:travel
  const transfer=span(t,9,14)-span(t,60,65)
  const station=span(t,0,1)-span(t,9,10)+span(t,64,65)-span(t,73,75)
  const x=mix(START_X,END_X,q),level=mix(LOW,HIGH,q)
  const height=level+.098*transfer-.005*station
  const source=t<10,destination=t>=64
  const location=source?from:destination?to:null
  const action=t<1?'取货对位':t<9?'伸叉取车':t<14?'带载抬升':t<22?'收叉出架':t<52?'巷道移库':t<60?'伸叉入架':t<65?'落位交接':t<73?'空叉收回':'移库完成'
  return {x,height,y:side*3.282*fork,fork,from,to,location,level,
    action:s.hold?'联锁等待':action,loaded:location===null}
}
export function rackLabel(n){
  return String(Math.floor(n/3)+1).padStart(2,'0')+' 列 '+(n%3+1)+' 层'
}
export function stocked(n){
  // The second exchange slot is reserved. Move its initial stock to a former empty.
  const local=n%36
  if(RACK_ENDS.includes(local))return false
  const index=n-local
  let first=index
  while(mod(first*31+16,11)>1)first++
  return n===first||mod(n*31+16,11)>1
}
export function rackMap(s){
  const {location}=rackPose(s)
  return Array.from({length:36},(_,n)=>stocked(n+s.line*36)||location===n)
}
export function inspection(s){
  const t=s.phase,d=span(t,6,32)-span(t,36,58)
  return {at:2.54-5.08*d,forward:span(t,6,32),back:span(t,36,58),
    scanning:!s.hold&&(t>=6&&t<32||t>=36&&t<58)}
}
export function shippingPose(t,i){
  const phase=mod(t+i*13,42)
  const fraction=span(phase,2,27)
  const along=15.6*((fraction-span(phase,31,40))-.5)
  const scanning=phase>=2&&phase<27
  const checked=clamp(Math.floor((along+7.8)/5.2),0,3)
  const state=phase<2?'轮挡确认':phase<27?'双层核验':phase<31?'清单核对':phase<40?'扫描架返回':'等待复核'
  return {phase,along,scanning,fraction,checked:phase>=27?3:checked,state}
}
// Rotor position and displayed speed are the integral and derivative of the same curve.
export function fanPose(t,i){
  const a=t/18+i*1.4
  const rate=1.61+i*.19+.43*Math.sin(a)
  return {angle:(1.61+i*.19)*t-18*.43*Math.cos(a),rpm:rate*30/Math.PI}
}
// Demonstration schedule: eight 500 kWh containers, 20–80% operating window,
// 400 kW on the DC side and 95% conversion efficiency in either direction.
export const STORAGE={units:8,capacity:4000,rate:400,efficiency:.95}
export function storagePose(t){
  const elapsed=t+SHIFT.history+SHIFT.startHour*3600
  const day=Math.floor(elapsed/86400),h=mod(elapsed,86400)/3600
  const charged=clamp(h,0,6)
  const discharged=clamp(h-8,0,3)+clamp(h-17,0,3)
  const {capacity,rate,efficiency}=STORAGE
  const energy=capacity*.2+rate*(charged-discharged)
  const power=h<6?-rate/efficiency:h>=8&&h<11||h>=17&&h<20?rate*efficiency:0
  const status=power<0?'充电':power>0?'放电':'待机'
  const active=12*day+charged+discharged
  return {energy,power,status,soc:energy/capacity,angle:active*3600*2.15}
}
export function plantFeed(t,demand,solar){
  const storage=storagePose(t)
  const direct=Math.min(solar,demand),balance=solar+storage.power-demand
  return {direct,balance,storage,solarShare:demand?direct/demand:0,
    progress:mod(t*.242,1),mode:Math.abs(balance)<.5?'供需平衡':balance>0?'母线余量':'外部补电'}
}
