import {SECTORS,sectorCode} from './campusPlan.js'
import {clamp,pad,TAKT} from './simulation.js'
import {chargeKW} from './charging.js'
import {stamp,lossTime} from './telemetry.js'
import {plantTotals,recentDepartures,sitePowerSeries} from './sitePanel.js'
import {powerPose} from './powerline.js'
import {rackMap} from './equipment.js'

const $=id=>document.getElementById(id)
const set=(node,value)=>{
  if(node.textContent!==String(value))node.textContent=value
}
const text=(id,value)=>set($(id),value)
const shortTime=t=>stamp(t).slice(0,5)
const percentage=n=>n===null?'—':(100*n).toFixed(1)
const percent=n=>(100*clamp(n)).toFixed(3)+'%'
const lane=i=>i?'B':'A'

function choose(selector,key,value){
  for(const el of document.querySelectorAll(selector)){
    const picked=+el.dataset[key]===value
    el.classList.toggle('picked',picked)
    el.setAttribute('aria-pressed',String(picked))
  }
}

function productionPanel(){
  const meters=$('lineMeters')
  const shops=$('shopReadings')
  const records=$('plantRecords')
  meters.innerHTML=[0,1].map(i=>'<button data-plant-line="'+i+'" title="查看 '+lane(i)+' 线班次报表">'+
    '<div><b>'+lane(i)+' 线</b><span></span><strong></strong> 台 ›</div><i><em></em></i></button>').join('')
  shops.innerHTML=[1,2,3,5,10,11,4].map(id=>'<button data-sector="'+id+'"><small>'+sectorCode(id)+'</small>'+
    '<span>'+SECTORS[id].name+'</span><b></b><strong></strong></button>').join('')
  let lastKey=''
  return (s,stats,campus)=>{
    const {lines,totals}=stats
    const k=plantTotals(stats)
    const stopped=lines[0].hold
    text('plantOutput',k.total)
    text('plantHourly',k.uph)
    text('plantAttainment',percentage(k.attainment))
    text('plantYield',percentage(k.quality))
    text('plantClock',stats.time)
    text('plantShift',shortTime(k.start)+' – '+shortTime(k.end))
    text('plantState',stopped?'A 线联锁 ›':'双线运行 ›')
    $('plantState').title=stopped?'定位 A 线'+(stopped.type===1?'扭矩告警':'智驾复标')+'工位':'进入双线总装'
    $('plantState').classList.toggle('bad',!!stopped)
    text('plantPlan','在制 '+k.wip+' 台 · 计划 '+k.plan+' 台')
    text('plantExpected','当前应产 '+k.expected+' 台')
    text('plantDelta',!k.delta?'进度持平':(k.delta<0?'落后 ':'提前 ')+Math.abs(k.delta)+' 台')
    $('plantDelta').classList.toggle('warn',k.delta<0)
    for(const [i,line] of lines.entries()){
      const el=meters.children[i],total=totals[i]
      const state=line.hold?(line.fault?'扭矩联锁':'智驾复标'):line.phase>=62?'转序中':'生产中'
      set(el.querySelector('span'),state)
      el.classList.toggle('stopped',!!line.hold)
      set(el.querySelector('strong'),total.total+' / '+total.plan)
      el.style.setProperty('--count',percent(total.total/total.plan))
      el.style.setProperty('--goal',percent(total.expected/total.plan))
    }
    choose('[data-shoplane]','shoplane',s.shopLane)
    const current=lines[s.shopLane]
    const r=campus.process.status(s.t,current)
    const pack=powerPose(current,10),drive=powerPose(current,11)
    const readings=[
      [r.press.name,Math.round(r.press.lift*1000)+' mm','滑块距闭模点'],
      [r.weld,r.points+'/'+r.possible+' 点','本轮已焊点数'],
      [r.coating,percentage(r.coverage)+'%','色漆覆盖率'],
      [r.outlet,r.height.toFixed(2)+' m','出库升降台高度'],
      [pack.state,percentage(pack.depth)+'%','模组下放行程'],
      [current.hold?'联锁等待':drive.rpm?'空载试转':drive.state,drive.rpm.toFixed(0)+' rpm','终检试转转速'],
      [current.hold?'联锁等待':current.status,current.hold?'暂停':Math.ceil(TAKT-current.phase)+' s','距下一台下线']
    ]
    for(const [i,[name,value,label]] of readings.entries()){
      const el=shops.children[i]
      set(el.querySelector('b'),name)
      set(el.querySelector('strong'),value)
      el.title=lane(s.shopLane)+' 线 · '+label+' '+value+' · 点击进入'+SECTORS[+el.dataset.sector].name
      el.classList.toggle('stopped',!!current.hold&&i!==0)
    }
    text('plantRetries','本班复检 '+k.rejected+' 台')
    const recent=recentDepartures(stats)
    const key=recent.map(row=>[row.line,row.n,row.time,row.firstPass].join('/')).join(',')
    if(key!==lastKey||!records.children.length){
      records.innerHTML=recent.map(row=>
        '<button data-plant-line="'+row.line+'" data-plant-vin="'+row.n+'" title="查看 '+row.serial+' 的质检明细">'+
        '<time>'+stamp(row.time)+'</time><b data-lane="'+row.line+'">'+lane(row.line)+'</b><span>'+row.serial+'</span>'+
        '<strong class="'+(row.firstPass?'good':'warn')+'">'+(row.firstPass?'直通':'复检')+' ›</strong></button>'
      ).join('')||'<p>本班暂未下线</p>'
      lastKey=key
    }
  }
}

function powerPanel(){
  const chart=$('powerChart')
  const plot=chart.querySelector('svg')
  const x=i=>32+i*256/60
  let series=[],ceiling=3000,selection=null
  const y=n=>78-70*n/ceiling
  function inspect(i){
    selection=i
    if(!series.length)return
    const index=i??60
    const p=series[index]
    const xx=x(index)
    const str=stamp(p.time)+'　光伏 '+Math.round(p.solar)+'　充电 '+Math.round(p.demand)+' kW'
    chart.setAttribute('aria-valuenow',index)
    chart.setAttribute('aria-valuetext',str)
    $('powerCursor').setAttribute('x1',xx)
    $('powerCursor').setAttribute('x2',xx)
    for(const key of ['solar','demand']){
      const dot=$(key+'Point')
      dot.setAttribute('cx',xx)
      dot.setAttribute('cy',y(p[key]))
    }
    $('powerReading').hidden=i===null
    if(i!==null)text('powerReading',str)
  }
  chart.onpointermove=e=>{
    const box=plot.getBoundingClientRect()
    inspect(clamp(Math.round(((e.clientX-box.left)/box.width*292-32)*60/256),0,60))
  }
  chart.onpointerleave=chart.onblur=()=>inspect(null)
  chart.onkeydown=e=>{
    const i=selection??60
    const next={ArrowLeft:i-1,ArrowRight:i+1,ArrowDown:i-1,ArrowUp:i+1,Home:0,End:60,Escape:null}
    if(!(e.key in next))return
    e.preventDefault()
    e.stopPropagation()
    inspect(e.key==='Escape'?null:clamp(next[e.key],0,60))
  }
  return (s,stats)=>{
    text('plantSolar',Math.round(stats.solar))
    text('plantDemand',Math.round(stats.demand))
    choose('[data-hours]','hours',s.powerHours)
    series=sitePowerSeries(stats,s.powerHours)
    ceiling=Math.max(3000,Math.ceil(Math.max(...series.map(p=>Math.max(p.demand,p.solar)))/1000)*1000)
    text('powerMax',ceiling)
    text('powerHalf',ceiling/2)
    text('powerStart',shortTime(series[0].time))
    text('powerMiddle',shortTime(series[30].time))
    text('powerEnd',shortTime(series[60].time))
    for(const key of ['solar','demand']){
      const d=series.map((p,i)=>(i?'L':'M')+x(i).toFixed(2)+' '+y(p[key]).toFixed(2)).join('')
      $(key+'Line').setAttribute('d',d)
      $(key+'Fill').setAttribute('d',d+' V78 H32 Z')
    }
    inspect(selection)
  }
}

function chargePanel(campus){
  const map=$('plugMap')
  map.innerHTML=campus.charging.map(({n})=>'<button data-plug="'+n+'" tabindex="'+(n?-1:0)+'" aria-pressed="false" aria-label="查看 '+pad(n+1)+' 号枪"></button>').join('')
  let selected=null,hovered=null,charging=new Map(),next=null
  function read(){
    const n=hovered??selected,p=charging.get(n)
    if(n!==null){
      text('plugInfo',pad(n+1)+' 号枪 · '+(p?p.pct.toFixed(1)+'% · '+chargeKW(p)+' · '+
        (p.remaining?'剩余 '+lossTime(Math.ceil(p.remaining)):'已达目标'):'空闲'))
    }else{
      text('plugInfo',next?'最先达标　'+pad(next.n+1)+' 号枪 · 剩余 '+lossTime(Math.ceil(next.remaining)):'暂无车辆充电')
    }
  }
  for(const el of map.children){
    const n=+el.dataset.plug
    el.onpointerenter=()=>{hovered=n;read()}
    el.onfocus=()=>{
      for(const b of map.children)b.tabIndex=b===el?0:-1
      hovered=n;read()
    }
    el.onpointerleave=el.onblur=()=>{hovered=null;read()}
    el.onkeydown=e=>{
      const target={ArrowUp:n-20,ArrowDown:n+20,ArrowLeft:n-1,ArrowRight:n+1,Home:0,End:map.children.length-1}
      if(!(e.key in target))return
      e.preventDefault();e.stopPropagation()
      map.children[target[e.key]]?.focus()
    }
  }
  return (stats,plug)=>{
    if(selected!==plug){
      selected=plug
      for(const b of map.children)b.setAttribute('aria-pressed',String(+b.dataset.plug===selected))
    }
    charging=new Map(stats.connected.map(p=>[p.n,p]))
    const {soc,active}=stats
    text('plantConnected',selected===null?'接枪 '+charging.size+' / '+map.children.length+' ›':'定位 '+pad(selected+1)+' 号枪 ›')
    text('plantSOC',soc===null?'—':soc.toFixed(1)+'%')
    text('plugActive',active+' 台')
    text('plugDone',(charging.size-active)+' 台')
    text('plugFree',(map.children.length-charging.size)+' 个')
    $('chargeArc').style.setProperty('--charge',(soc??0)+'%')
    next=null
    for(const el of map.children){
      const n=+el.dataset.plug,p=charging.get(n)
      el.className=p?p.power>0?'charging':'charged':''
      el.style.setProperty('--soc',(p?.pct??0).toFixed(1)+'%')
      el.setAttribute('aria-label',pad(n+1)+' 号枪，'+(p?p.pct.toFixed(1)+'%，'+chargeKW(p):'空闲'))
      if(p?.power>0&&(!next||next.remaining>p.remaining))next=p
    }
    read()
  }
}

function stockPanel(campus){
  const {queued,spaces,loaded,capacity}=campus.occupancy
  const items=[
    [5,'车身库位',0,72],
    [6,'待发车位',queued,spaces],
    [7,'轿运装载',loaded,capacity]
  ]
  $('stockMeters').innerHTML=items.map(([id,name,used,max])=>
    '<button data-sector="'+id+'" title="进入'+SECTORS[id].name+'，剩余 '+(max-used)+' 个空位"><span>'+name+'</span>'+
    '<i style="--count:'+percent(used/max)+'"></i><strong>'+used+' / '+max+'</strong></button>').join('')
  const meter=$('stockMeters').firstElementChild
  let last=-1
  return lines=>{
    const used=lines.flatMap(rackMap).filter(Boolean).length
    if(used===last)return
    last=used
    meter.title='进入'+SECTORS[5].name+'，剩余 '+(72-used)+' 个空位'
    meter.querySelector('i').style.setProperty('--count',percent(used/72))
    meter.querySelector('strong').textContent=used+' / 72'
  }
}

// The 3D scene owns the data. Preserve each interactive element when the clock ticks.
export function createAerialBoard(campus){
  const production=productionPanel(),power=powerPanel(),charge=chargePanel(campus)
  const stock=stockPanel(campus)
  return (s,stats)=>{
    stock(stats.lines)
    production(s,stats,campus)
    power(s,stats)
    charge(stats,s.selectedPlug)
  }
}

export function aerialBar({track},campus){
  const raised=campus.gates.filter(g=>Math.abs(g.boom.rotation.x)>.01).length
  return '<span>物流车 <b>'+campus.trucks.length+' 辆</b></span><span>抬杆道闸 <b>'+raised+' / '+campus.gates.length+'</b></span>'+
    '<span>试车环道 <b>'+campus.testCars.length+' 辆</b></span><span>T-01 <b>'+track.sector+' · '+(track.speed*3.6).toFixed(1)+' km/h</b></span>'+
    '<span>完成 <b>'+track.lap+' 圈</b></span><span>本圈 <b>'+track.within.toFixed(1)+' s</b></span>'
}
