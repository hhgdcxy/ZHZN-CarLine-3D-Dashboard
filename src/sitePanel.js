import {SECTORS,sectorCode,pvModulesPerTable,trackStart} from './campusPlan.js'
import {lapPoint,mod} from './routes.js'
import {lineAt,lineTotals,SHIFT,stamp,wallTime,labelVin} from './telemetry.js'
import {clamp,TAKT} from './simulation.js'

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
  const power=fullRate*(1-f)
  return {n,pct,power,remaining:Math.max(0,total-age),energy:(pct-start)*cap/100}
}
function pvPower(t,peak){
  const hour=mod((t+SHIFT.history)/3600+SHIFT.startHour,24)
  return peak*.842*Math.max(0,Math.sin((hour-6)/12*Math.PI))**1.38
}

// Each point uses the same pile curves and virtual clock as its 3D counterpart.
// Sampling into the simulated pre-roll keeps a seek or a pause reproducible.
export function sitePowerSeries(stats,hours=1){
  const {t,connected,pvPeak}=stats
  return Array.from({length:61},(_,i)=>{
    const time=t-(60-i)*hours*60
    const demand=connected.reduce((kw,p)=>kw+stationPower(time,p.n).power,0)
    return {time,solar:pvPower(time,pvPeak),demand}
  })
}
export function plantTotals({lines,totals}){
  const sum=key=>totals.reduce((n,row)=>n+row[key],0)
  const total=sum('total'),expected=sum('expected')
  return {total,expected,delta:total-expected,plan:sum('plan'),uph:sum('uph'),
    wip:lines.reduce((n,s)=>n+s.wip,0),rejected:sum('rejected'),
    quality:total?sum('good')/total:null,attainment:expected?total/expected:null,
    start:totals[0].shiftStart,end:totals[0].shiftStart+SHIFT.duration}
}
export function recentDepartures({lines,totals},limit=4){
  return lines.flatMap(({line,cycle,stops})=>{
    const {last,total,reworked}=totals[line]
    return Array.from({length:Math.min(limit,total)},(_,i)=>{
      const n=last-i
      const time=wallTime((cycle-i)*TAKT-SHIFT.bias[line],stops,line)
      return {line,n,time,serial:labelVin(n),firstPass:!reworked.has(n)}
    })
  }).sort((a,b)=>b.time-a.time||a.line-b.line).slice(0,limit)
}
export function siteStats(s,campus){
  const {queued,spaces,loaded,charge}=campus.occupancy
  const a=lineAt(s.t,s.stops,0),b=lineAt(s.t,s.stops,1)
  const ta=lineTotals(a),tb=lineTotals(b)
  const track=lapPoint(s.t+trackStart)
  const connected=campus.charging.filter(c=>c.on).map(c=>stationPower(s.t,c.n))
  const demand=connected.reduce((n,p)=>n+p.power,0)
  const soc=connected.length?connected.reduce((n,p)=>n+p.pct,0)/connected.length:null
  const active=connected.filter(p=>p.power>0).length
  const modules=campus.panels.length*pvModulesPerTable
  const pvPeak=modules*.55
  const solar=pvPower(s.t,pvPeak)
  const production=ta.total+tb.total
  const plan=ta.plan+tb.plan
  const time=stamp(s.t)
  const lineStatus=a.hold?'A 线联锁 · B 线生产':'双线运行'
  const index=s.campus
  let items
  if(index===0||index===4)items=[
    ['总装本班下线',production+' 台'],['本班计划',plan+' 台'],['产线状态',lineStatus],
    ['待发车位',queued+' / '+spaces],['已接枪',charge+' / '+campus.charging.length],['已装载待发',loaded+' 台']
  ]
  else if(index===6||index===9)items=[
    ['充电总功率',demand.toFixed(0)+' kW'],['正在充电',active+' / '+campus.charging.length+' 枪'],
    ['接枪车辆平均电量',soc==null?'—':soc.toFixed(1)+'%'],['光伏组件',modules+' 块'],['当前光伏输出',solar.toFixed(0)+' kW'],
    ['光伏装机',pvPeak.toFixed(1)+' kWp']
  ]
  else if(index===7)items=[
    ['装车通道',campus.carriers.length+' 条'],['已装载',loaded+' / '+campus.occupancy.capacity+' 台'],['待发车位',queued+' / '+spaces],
    ['空余车位',spaces-queued+' 个'],['已接枪',charge+' 台'],['本班总装下线',production+' 台']
  ]
  else if(index===8)items=[
    ['试验车','T-01 · 内圈'],['所处区段',track.sector],['瞬时车速',(track.speed*3.6).toFixed(1)+' km/h'],
    ['单圈里程',track.length.toFixed(1)+' m'],['已完成',track.lap+' 圈'],['本圈用时',track.within.toFixed(1)+' s']
  ]
  else items=campus.process?.readings(index,s.t,a,b,s.shopLane)??[['总装状态',lineStatus],['总装本班下线',production+' 台'],['总装在制',a.wip+b.wip+' 台']]
  return {t:s.t,time,items,lines:[a,b],totals:[ta,tb],connected,soc,solar,pvPeak,demand,active,track}
}

export function panelTitle(index){
  const sec=SECTORS[index]
  return '<div class="siteHead"><span>'+sectorCode(index)+' &nbsp; / &nbsp; '+sec.en+'</span><em>仿真</em></div>'+
    '<h2>'+sec.name+'</h2><div class="siteRows"></div><p>'+sec.detail+'</p>'
}
export function siteBar({time,items}){
  return ['<span>仿真时钟 <b>'+time+'</b></span>',...items.slice(0,4).map(([a,b])=>'<span>'+a+' <b>'+b+'</b></span>')].join('')
}
export function siteRows(items){
  return items.map(([a,b])=>'<div><span>'+a+'</span><strong>'+b+'</strong></div>').join('')
}
