import {SECTORS,sectorCode,pvModulesPerTable,trackStart} from './campusPlan.js'
import {lapPoint,mod} from './routes.js'
import {lineAt,lineTotals,SHIFT,stamp} from './telemetry.js'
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
  const power=fullRate*(1-f)
  return {n,pct,power,remaining:Math.max(0,total-age),energy:(pct-start)*cap/100}
}
export function siteStats(s,campus){
  const {queued,spaces,loaded,charge}=campus.occupancy
  const a=lineAt(s.t,s.stops,0),b=lineAt(s.t,s.stops,1)
  const ta=lineTotals(a),tb=lineTotals(b)
  const track=lapPoint(s.t+trackStart)
  const connected=campus.charging.filter(c=>c.on).map(c=>stationPower(s.t,c.n))
  const demand=connected.reduce((n,p)=>n+p.power,0)
  const soc=connected.reduce((n,p)=>n+p.pct,0)/charge
  const active=connected.filter(p=>p.power>0).length
  const modules=campus.panels.length*pvModulesPerTable
  const hour=mod((s.t+SHIFT.history)/3600+SHIFT.startHour,24)
  const pvPeak=modules*.55
  const solar=pvPeak*.842*Math.max(0,Math.sin((hour-6)/12*Math.PI))**1.38
  const production=ta.total+tb.total
  const plan=ta.plan+tb.plan
  const time=stamp(s.t)
  const lineStatus=a.hold?'A 线联锁 · B 线生产':'双线运行'
  const index=s.campus
  let items
  if(index===0||index===4)items=[
    ['总装本班下线',production+' 台'],['本班计划',plan+' 台'],['产线状态',lineStatus],
    ['待发车位',queued+' / '+spaces],['已接枪',charge+' / '+campus.charging.length],['在途装载准备',loaded+' 台']
  ]
  else if(index===6||index===9)items=[
    ['充电总功率',demand.toFixed(0)+' kW'],['正在充电',active+' / '+campus.charging.length+' 枪'],
    ['接枪车辆平均电量',soc.toFixed(1)+'%'],['光伏组件',modules+' 块'],['当前光伏输出',solar.toFixed(0)+' kW'],
    ['光伏装机',pvPeak.toFixed(1)+' kWp']
  ]
  else if(index===7)items=[
    ['装车通道','3 条'],['已装载',loaded+' / 18 台'],['待发车位',queued+' / '+spaces],
    ['空余车位',spaces-queued+' 个'],['接枪待补能',charge+' 台'],['本班总装下线',production+' 台']
  ]
  else if(index===8)items=[
    ['试验车','T-01 · 内圈'],['所处区段',track.sector],['瞬时车速',(track.speed*3.6).toFixed(1)+' km/h'],
    ['单圈里程',track.length.toFixed(1)+' m'],['已完成',track.lap+' 圈'],['本圈用时',track.within.toFixed(1)+' s']
  ]
  else items=campus.process?.readings(index,s.t,a,b)??[['总装状态',lineStatus],['总装本班下线',production+' 台'],['累计在制',a.wip+b.wip+' 台']]
  return {time,items,connected,solar,pvPeak,demand,active,track}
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
