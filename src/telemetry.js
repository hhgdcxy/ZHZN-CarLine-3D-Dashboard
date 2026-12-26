// Deterministic demonstration data. These are process parameters for this scene, not plant specifications.
import {TAKT,STATIONS,vin,serial,readLine,clock,pad,clamp,span} from './simulation.js'
import {fastening} from './fastening.js'

export const SHIFT={startHour:8,duration:8*3600,history:9600,idealCycle:72,previous:[124,122],bias:[0,28]}
export const LIMITS={
  pack:{target:115,tolerance:3,count:16,phase:46.64,station:3,code:'CH-40',name:'电池合装'},
  wheel:{target:140,tolerance:5,count:20,phase:48.4,station:5,code:'FN-60',name:'轮毂锁付'},
  insulation:{min:500,phase:50,station:6}
}
export const stamp=t=>{
  const seconds=t+SHIFT.history
  // A history chart can begin before the current shift, including before midnight.
  return clock(seconds<0?(seconds%86400+86400)%86400:seconds,SHIFT.startHour)
}
export const percent=value=>(100*value).toFixed(1)+'%'
export const labelVin=n=>'EV-'+pad(n,6)
export const lossTime=s=>s<60?Math.floor(s)+' 秒':Math.floor(s/60)+' 分 '+pad(Math.floor(s%60))+' 秒'
const faultName=['','扭矩偏低','智驾复标']
const phaseWhenStopped=[0,LIMITS.pack.phase,35.72]
const affected=[0,3,7]
const elapsed=(t,h)=>Math.max(0,Math.min(t,h.end??t)-h.start)
// Wall clock and production clock diverge during an A-line hold. B always advances.
export function productionTime(t,stops=[],line=0){
  if(line||!stops.length)return t
  // Round numerical cancellation on a stopped clock so a boundary sample cannot toggle back a phase.
  return +(t-stops.reduce((sum,h)=>sum+elapsed(t,h),0)).toFixed(8)
}
export function wallTime(t,stops=[],line=0){
  if(line)return t
  let wall=t
  for(const h of stops){
    if(wall<=h.start+1e-7)break
    if(h.end==null)return Infinity
    wall+=h.end-h.start
  }
  return wall
}
export function holdAt(t,stops){
  return stops.find(h=>h.start<=t&&(h.end==null||h.end>t))
}
// Seeking back preserves recorded history. A new operator command branches at that instant.
export function command(t,history,mode){
  const stops=history.filter(h=>h.start<=t).map(h=>({...h}))
  const cur=holdAt(t,stops)
  if(cur&&cur.type===mode)return {t,stops}
  if(cur)cur.end=t
  if(mode){
    const active=productionTime(t,stops)
    const phase=phaseWhenStopped[mode]
    const cycle=Math.ceil((active-phase-1e-6)/TAKT)
    const boundary=cycle*TAKT+phase
    t+=Math.max(0,boundary-active)
    const id=affected[mode],line=readLine(boundary)
    stops.push({type:mode,start:t,end:null,id,vin:vin(line,id),cycle:line.cycle})
  }
  return {t,stops}
}
export function lineAt(t,stops=[],line=0){
  const hold=line?null:holdAt(t,stops)
  const state=readLine(productionTime(t,stops,line),line,hold?.type||0)
  return {...state,wall:t,hold,stops,motionTime:t}
}
export function lineTotals(s){
  const {line,wall,stops,cycle}=s
  const elapsedAt=wall+SHIFT.history
  const elapsedShift=elapsedAt%SHIFT.duration
  const shiftStart=Math.floor(elapsedAt/SHIFT.duration)*SHIFT.duration-SHIFT.history
  const historic=shiftStart<0
  const previous=SHIFT.previous[line]
  const baseline=SHIFT.history-previous*TAKT-SHIFT.bias[line]
  const lost=(historic?baseline:0)+(line?0:stops.reduce((n,h)=>n+elapsed(wall,h)-elapsed(shiftStart,h),0))
  const from=historic?-previous:readLine(productionTime(shiftStart,stops,line),line).cycle
  const total=Math.max(0,cycle-from)
  const expected=Math.floor(elapsedShift/TAKT)
  const first=vin({cycle:from},7,line),last=first+total-1
  const reworked=new Set()
  // Known non-first-pass cars in the simulated pre-roll, plus actual scenario records.
  if(historic)for(const n of (line?[75,18]:[99,36])){
    if(n<=total)reworked.add(first+previous-n)
  }
  if(!line)for(const h of stops)if(h.start<=wall&&h.vin>=first&&h.vin<=last)reworked.add(h.vin)
  const rejected=reworked.size,good=total-rejected
  const running=Math.max(0,elapsedShift-lost)
  const availability=elapsedShift?clamp(running/elapsedShift):1
  const performance=running?clamp(total*SHIFT.idealCycle/running):0
  const quality=total?good/total:1
  const oee=availability*performance*quality
  const cycleTime=n=>wallTime(n*TAKT-SHIFT.bias[line],stops,line)
  const lastTen=(cycleTime(cycle)-cycleTime(cycle-10))/10
  const uph=cycle-readLine(productionTime(wall-3600,stops,line),line).cycle
  return {total,expected,delta:total-expected,elapsed:elapsedShift,lost,running,from,first,last,good,rejected,reworked,
    availability,performance,quality,oee,uph,lastTen,attainment:expected?total/expected:1,
    plan:Math.floor(SHIFT.duration/TAKT),shiftStart}
}
// A measurement is associated with a vehicle and sensor. Re-rendering never resamples it.
function sample(id,channel){
  let n=Math.imul(id+117,1103515245)^Math.imul(channel+41,2654435761)
  n=Math.imul(n^(n>>>16),0x7feb352d)
  n=Math.imul(n^(n>>>15),0x846ca68b)
  return ((n^(n>>>16))>>>0)/4294967296
}
function noise(id,j){
  return sample(id,j*4)+sample(id,j*4+1)+sample(id,j*4+2)+sample(id,j*4+3)-2
}
const rounded=n=>Math.round(n*10)/10
const stationCycle=(s,phase)=>s.cycle-(s.phase+1e-6<phase?1:0)
function row(s,cycle,station,phase){
  const n=vin({cycle},station,s.line)
  return {cycle,n,serial:labelVin(n),time:wallTime(cycle*TAKT+phase-SHIFT.bias[s.line],s.stops,s.line)}
}
export function insulationReading(n){
  const drift=26*Math.sin(n*.176)+9*Math.cos(n*.047)
  return Math.round(693+drift+34*noise(n,50))
}
export function electricSamples(s,count=14){
  const {phase,station,min}=LIMITS.insulation
  const recent=stationCycle(s,phase)
  return Array.from({length:count},(_,i)=>{
    const r=row(s,recent-count+1+i,station,phase)
    const value=insulationReading(r.n)
    return {...r,value,pass:value>=min}
  })
}
export const axisName=(k,i)=>k==='pack'?'#'+pad(i+1):['左前','右前','左后','右后'][Math.floor(i/5)]+' · '+(i%5+1)
export function measurement(kind,n,idx,fail=false){
  if(kind==='pack'&&fail&&idx===6)return 111.2
  const {target,tolerance}=LIMITS[kind]
  const delta=.36*noise(n,idx+(kind==='pack'?0:20))+.084*Math.sin(idx*1.351+n*.1)
  return rounded(target+tolerance*clamp(delta,-.91,.91))
}
export function axisResults(s,kind='pack',specificCycle=null){
  const cfg=LIMITS[kind]
  const cycle=specificCycle??stationCycle(s,cfg.phase)
  const r=row(s,cycle,cfg.station,cfg.phase)
  const hold=kind==='pack'&&!s.line&&s.stops.findLast(h=>h.type===1&&h.cycle===cycle&&h.start<=s.wall)
  const retry=!!hold&&hold.end!==null&&s.wall>=hold.end
  const values=Array.from({length:cfg.count},(_,i)=>measurement(kind,r.n,i,!!hold&&!retry))
  const deltas=values.map(n=>rounded(n-cfg.target))
  const valid=deltas.map(n=>Math.abs(n)<=cfg.tolerance)
  const worst=deltas.reduce((a,v,i)=>Math.abs(v)>Math.abs(deltas[a])?i:a,0)
  return {...r,time:retry?hold.end:r.time,values,deltas,valid,passed:valid.filter(Boolean).length,
    worst,retry,kind,cfg,current:cycle===s.cycle,failed:!!hold&&!retry}
}
export const processWindows=[[10,46.18],[6.28,38.77],[6.45,42.76],[5.71,60.66],[8.05,44.47],[4,59],[6,58.95],[4.1,60.06]]
const states=[
  [[.13,'核对车号'],[.74,'四门拆卸'],[1,'转挂确认']],
  [[.19,'线束布设'],[.48,'座舱入舱'],[1,'插接复核']],
  [[.234,'滑轨定位'],[.53,'座椅入舱'],[1,'座椅紧固']],
  [[.22,'吊具举升'],[.29,'托盘对位'],[.656,'电池合装'],[.748,'16 轴锁付'],[.84,'扭矩复核'],[1,'托盘下降']],
  [[.3,'风挡涂胶'],[.62,'天幕压装'],[1,'保压复核']],
  [],
  [[.316,'接头对位'],[.54,'冷却液加注'],[.81,'绝缘检测'],[1,'接头复位']],
  [[.145,'靶板定位'],[.642,'智驾标定'],[.786,'灯光检查'],[1,'靶板收回']]
]
export function stationReading(s,id){
  const [a,b]=processWindows[id]
  const {phase,p,hold}=s
  let stage=phase<a?'ready':phase<b?'work':phase<62?'done':'move'
  let label=stage==='move'?'转序':phase<4?'RFID 锁止':stage==='ready'?'已就绪':stage==='done'?'已完成':
    id===5?fastening(p).label:states[id].find(([end])=>p<=end)?.[1]||'复核'
  let left=Math.ceil((phase<a?a:phase<b?b:phase<62?62:TAKT)-phase)
  const progress=stage==='move'?s.travel:clamp((phase-a)/(b-a))
  if(hold){
    if(id===hold.id){stage='alarm';label=faultName[hold.type]}
    else if(stage!=='done'){stage='hold';label='联锁等待'}
    left=0
  }
  return {stage,label,progress,left,serial:serial(s,id,s.line),id,code:STATIONS[id].code}
}

export function eventsFor(s,count=8){
  const entries=[]
  const put=(time,id,msg,tag='ok',title='')=>{
    if(time<=s.wall+1e-6)entries.push({time,id,msg,tag,title})
  }
  if(!s.line)for(const h of s.stops){
    const desc=h.type===1?'#07 低扭矩 111.2 N·m':'前视偏角，启动复标'
    put(h.start,h.id,desc,'alarm',labelVin(h.vin)+' · '+desc)
    if(h.end!==null)put(h.end,h.id,h.type===1?'#07 复拧 '+measurement('pack',h.vin,6).toFixed(1)+' N·m':'复标通过，放行','retry',labelVin(h.vin)+' · 恢复生产')
  }
  for(let c=s.cycle;c>=s.cycle-2;c--){
    const event=(dt,id,msg,tag='ok')=>{
      const r=row(s,c,id,dt)
      put(r.time,id,msg,tag,r.serial+' · '+msg)
    }
    event(0,0,serial({cycle:c},0,s.line)+' 入线','flow')
    event(19.4,3,'电池托盘完成对位')
    event(38.77,1,'座舱连接器复核通过')
    event(42.76,2,'座椅滑轨锁付完成')
    event(44.47,4,'玻璃保压完成')
    if(s.line||!s.stops.some(h=>h.type===1&&h.cycle===c&&h.start<=s.wall))
      event(LIMITS.pack.phase,3,'电池扭矩 16 / 16 合格')
    event(LIMITS.wheel.phase,5,'轮毂扭矩 20 / 20 合格')
    event(50,6,'绝缘 '+insulationReading(vin({cycle:c},6,s.line))+' MΩ · 合格')
    event(55.4,7,'智驾标定通过')
    event(62,7,serial({cycle:c},7,s.line)+' 移送','flow')
    event(75,7,serial({cycle:c},7,s.line)+' 下线')
  }
  return entries.sort((a,b)=>b.time-a.time||(a.tag==='retry'?-1:b.tag==='retry'?1:0)).slice(0,count)
}

// Join completed vehicles to their earlier station cycles by serial number, not by wall time.
export function vehicleRecord(s,n,totals=lineTotals(s)){
  if(!Number.isInteger(n)||n<totals.first||n>totals.last)return null
  const c=totals.from+(n-totals.first)
  const item=row(s,c,7,TAKT)
  const pack=axisResults(s,'pack',c-4),wheel=axisResults(s,'wheel',c-2)
  const insulationTime=row(s,c-1,6,LIMITS.insulation.phase).time
  return {...item,pack,wheel,insulation:insulationReading(n),insulationTime,firstPass:!totals.reworked.has(n)}
}
export function vehicleRecords(s,limit=Infinity){
  const totals=lineTotals(s),out=[]
  for(let n=totals.last;n>=totals.first&&out.length<limit;n--)out.push(vehicleRecord(s,n,totals))
  return out
}
// Return only one page of full measurements. A shift can contain hundreds of cars.
export function recordPage(s,filter={},totals=lineTotals(s)){
  const query=(filter.query||'').trim().toUpperCase().replace(/^EV[- ]?/,'')
  const ids=[]
  for(let n=totals.last;n>=totals.first;n--){
    if(filter.rework&&!totals.reworked.has(n))continue
    if(!query||(/^\d+$/.test(query)&&pad(n,6).endsWith(query)))ids.push(n)
  }
  const size=12,pages=Math.max(1,Math.ceil(ids.length/size))
  const page=clamp(Math.floor(filter.page||0),0,pages-1)
  const items=ids.slice(page*size,(page+1)*size).map(n=>vehicleRecord(s,n,totals))
  return {count:ids.length,items,page,pages}
}

export function shiftCSV(s,records=vehicleRecords(s)){
  const header=['产线','仿真下线时间','车号','一次通过','绝缘电阻(MΩ)','电池07轴首拧(N·m)',
    ...Array.from({length:16},(_,i)=>'电池'+axisName('pack',i)+'终拧(N·m)'),
    ...Array.from({length:20},(_,i)=>'轮毂'+axisName('wheel',i)+'(N·m)')]
  const rows=records.map(r=>[s.line?'B':'A',stamp(r.time),r.serial,r.firstPass?'通过':'复检',r.insulation,
    r.pack.retry?111.2:r.pack.values[6],...r.pack.values,...r.wheel.values])
  return '\uFEFF'+[header,...rows].map(r=>r.join(',')).join('\r\n')
}
