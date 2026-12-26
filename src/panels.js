import {STATIONS,TAKT,pad,clock,clamp} from './simulation.js'
import {lineTotals,stationReading,percent,electricSamples,stamp,axisResults,axisName,eventsFor,lossTime,vehicleRecords,SHIFT} from './telemetry.js'
const $=id=>document.getElementById(id)
const text=(id,s)=>{const e=$(id);if(e.textContent!==String(s))e.textContent=s}
const toggle=(e,key,yes)=>e.classList.toggle(key,!!yes)
const diff=n=>(n>0?'+':'')+n.toFixed(1)
const active=(el,value)=>{toggle(el,'picked',value);el.setAttribute('aria-pressed',String(value))}
const sideOf=kind=>['electric','production'].includes(kind)?'leftDetail':'rightDetail'
const colLabel=s=>s.line?'B 线':'A 线'
const qualityTag=v=>v?'<b class="good">合格</b>':'<b class="bad">超限</b>'
const grid=(a,b,c,d,cls='')=>'<div class="mRow '+cls+'"><span>'+a+'</span><span>'+b+'</span><b>'+c+'</b><span>'+d+'</span></div>'
const pair=(name,value)=>'<div class="mPair"><span>'+name+'</span><b>'+value+'</b></div>'
const metric=(name,n,unit='')=>'<div class="reading"><span>'+name+'</span><b>'+n+'</b>'+unit+'</div>'
const body=(title,content,foot='')=>'<header><h2>'+title+'</h2><button class="dismiss" data-inspect="" aria-label="关闭指标明细">×</button></header><div class="mBody">'+content+'</div>'+foot
const csv='<button data-act="download" class="csv">导出本班逐车记录  ↓ CSV</button>'
let detailKey='',chartKey='',eventsKey='',isoKey=''
function showDetails(state,s,totals,electrical,tool){
  const kind=state.inspect
  const left=sideOf(kind)==='leftDetail'
  for(const id of ['leftDetail','rightDetail']){
    const el=$(id),show=!!kind&&id===sideOf(kind)
    el.hidden=!show
    toggle(el.parentElement,'readingOpen',show)
  }
  if(!kind){detailKey='';return}
  const el=$(left?'leftDetail':'rightDetail')
  const key=[kind,s.line,s.cycle,s.fault,s.calibration,electrical.at(-1).n,tool.kind,tool.n,tool.retry,state.axis??'',kind==='oee'?Math.floor(s.wall):0].join('/')
  if(detailKey===key)return
  const scroll=detailKey.startsWith(kind+'/')?el.querySelector('.mBody')?.scrollTop||0:0
  detailKey=key
  el.dataset.kind=kind
  el.dataset.tool=tool.kind
  const title=colLabel(s)+' · '
  const v=totals
  if(kind==='electric'){
    const values=electrical.map(r=>r.value)
    const mean=values.reduce((a,b)=>a+b,0)/values.length
    const table=electrical.slice().reverse().map(r=>grid(stamp(r.time),r.serial,r.value,qualityTag(r.pass))).join('')
    el.innerHTML=body(title+'绝缘检测',
      metric('EL-70 最近 14 台均值',mean.toFixed(1),' MΩ')+
      pair('极值范围',Math.min(...values)+' ~ '+Math.max(...values)+' MΩ')+
      grid('检测时间','车辆编号','MΩ','判定','mHead')+table,
      '<p class="mNote">每台车完成电检时留存一次。演示下限 500 MΩ，未完成检测的车辆暂不计入。</p>')
  }else if(kind==='production'){
    const table=vehicleRecords(s,16).map(r=>grid(stamp(r.time),r.serial,r.insulation,r.firstPass?'<b class="good">直通</b>':'<b class="warn">复检</b>')).join('')
    el.innerHTML=body(title+'班次下线',
      metric(stamp(v.shiftStart)+' 开班 · 目标 '+v.plan+' 台',v.total,' 台')+
      pair('当前计划 / 差额',v.expected+' 台 / '+(v.delta>0?'+':'')+v.delta+' 台')+
      pair('一次通过 / 复检',v.good+' 台 / '+v.rejected+' 台')+
      grid('下线时间','最近 16 台','MΩ','首检','mHead')+table,csv)
  }else if(kind==='oee'){
    el.innerHTML=body(title+'设备效率',
      metric('开动率 × 性能效率 × 质量率',percent(v.oee))+
      pair('已排产时长',clock(v.elapsed))+pair('累计停线',lossTime(v.lost))+
      pair('运行时长',clock(v.running))+pair('开动率',percent(v.availability))+
      pair('理想周期',SHIFT.idealCycle+' 秒 / 台')+pair('下线总数',v.total+' 台')+
      pair('性能效率',percent(v.performance))+pair('首次合格',v.good+' 台')+
      pair('质量率',percent(v.quality))+
      '<p class="definition">开动率 = 运行时长 ÷ 已排产时长<br>性能效率 = 理想周期 × 下线总数 ÷ 运行时长<br>质量率 = 首次合格 ÷ 下线总数</p>'+
      '<p class="definition">本班包含开屏前的仿真记录。告警时只累计相应产线的停线时间。</p>',csv)
  }else if(kind==='torque'){
    const {cfg,kind:k}=tool
    const table=tool.values.map((n,i)=>grid(axisName(k,i),n.toFixed(1),diff(tool.deltas[i]),qualityTag(tool.valid[i]),(!tool.valid[i]?'fail ':'')+(i===state.axis?'focusAxis':''))).join('')
    const note=tool.retry?'#07 首拧 111.2 N·m，复拧合格。':tool.failed?'#07 扭矩偏低，当前产线联锁。切换标准工况后模拟复拧。':'表内为最近完成的逐轴终拧记录。'
    el.innerHTML=body(title+cfg.name+'扭矩',
      metric(tool.serial+' · '+stamp(tool.time),tool.passed+' / '+cfg.count,' 轴合格')+
      pair('演示设定',cfg.target+' ± '+cfg.tolerance+' N·m')+
      grid('轴号','N·m','偏差','判定','mHead')+table,
      '<p class="mNote">'+note+'</p>')
  }
  el.querySelector('.mBody').scrollTop=scroll
  const highlight=el.querySelector('.focusAxis')
  if(highlight){
    const pane=el.querySelector('.mBody')
    if(highlight.offsetTop+highlight.offsetHeight>pane.clientHeight)pane.scrollTop=highlight.offsetTop-pane.clientHeight/2
  }
}
function showInsulation(electrical){
  const latest=electrical.at(-1)
  if(isoKey===latest.serial+latest.time)return
  isoKey=latest.serial+latest.time
  text('resistance',latest.value);text('isoCar',latest.serial)
  text('isoResult',latest.pass?'合格':'偏低')
  toggle($('isoResult'),'bad',!latest.pass)
  text('isoMin','最低 '+Math.min(...electrical.map(r=>r.value)))
  // The y scale stays consistent as the 14-car window advances.
  const path=electrical.map((r,i)=>[+(i*294/13+3).toFixed(2),+clamp(54-(r.value-595)*.25,4,55).toFixed(2)])
  const d=path.map(([x,y],i)=>(i?'L':'M')+x+' '+y).join(' ')
  $('area').setAttribute('d',d+' L297 58 H3 Z')
  $('trace').setAttribute('d',d)
  $('samples').innerHTML=path.map(([x,y],i)=>{
    const r=electrical[i]
    return '<circle cx="'+x+'" cy="'+y+'" r="'+(i===13?4:2.6)+'" fill="'+(i===13?'#fff':'#ffdc54')+'"><title>'+stamp(r.time)+' '+r.serial+' · '+r.value+' MΩ</title></circle>'
  }).join('')
}
function showTorque(tool){
  const {kind,cfg,values,valid,deltas,worst,passed}=tool
  const k=[kind,tool.serial,tool.failed,tool.retry,tool.current].join(':')
  if(chartKey===k)return
  chartKey=k
  for(const b of document.querySelectorAll('[data-torque]'))active(b,b.dataset.torque===kind)
  text('torqueCar',(tool.current?'本车 ':'前车 ')+tool.serial)
  text('torqueLimits',cfg.target+' ± '+cfg.tolerance+' N·m')
  text('axles',passed+' / '+cfg.count+' 合格 ›')
  toggle($('axles'),'bad',passed<cfg.count)
  text('worst',axisName(kind,worst)+' 偏差 '+diff(deltas[worst])+' N·m')
  toggle($('worst'),'bad',passed<cfg.count)
  $('bars').innerHTML=values.map((v,i)=>{
    const delta=deltas[i]
    const pos=clamp(Math.abs(delta)/cfg.tolerance*22,2,26)
    const name=axisName(kind,i)+'  '+v.toFixed(1)+' N·m  ('+diff(delta)+')'
    const label=kind==='pack'?pad(i+1):i%5===2?['左前','右前','左后','右后'][Math.floor(i/5)]:''
    return '<button class="'+(!valid[i]?'low':'')+'" data-axis="'+i+'" title="'+name+'" aria-label="'+name+'"><i style="height:'+pos+'px;top:'+(26-(delta>=0?pos:0))+'px"></i><span>'+label+'</span></button>'
  }).join('')
  toggle($('bars'),'wheels',kind==='wheel')
}

export function showPanels(state,s,totals,rows,nodes){
  const {phase,hold}=s
  const timer=Math.ceil(phase<62?62-phase:TAKT-phase)
  text('clockLabel',colLabel(s)+' · 仿真数据')
  text('wallClock',stamp(s.wall))
  text('output',totals.total)
  text('wip',s.wip)
  text('yield',(totals.quality*100).toFixed(1))
  text('cycleTime',+totals.lastTen.toFixed(1))
  text('oee',(100*totals.oee).toFixed(1))
  text('availability',percent(totals.availability))
  text('performance',percent(totals.performance))
  text('qualityRate',percent(totals.quality))
  text('uph','近 1h · '+totals.uph+' 台 ›')
  text('production',hold?'停线 '+clock(s.wall-hold.start).slice(3):(phase<62?'转序倒计时 ':'交接剩余 ')+timer+'s')
  toggle($('production'),'bad',!!hold)
  text('eventLine',hold?'联锁中':colLabel(s)+' · '+(phase<62?'生产中':'转序中'))
  text('shiftPlan','时段达成 '+percent(totals.attainment)+' ›')
  text('planCount','下线 '+totals.total+'  /  应产 '+totals.expected+' 台')
  text('planDelta',totals.delta===0?'按计划':totals.delta<0?'落后 '+(-totals.delta)+' 台':'提前 '+totals.delta+' 台')
  toggle($('planDelta'),'warn',totals.delta<0)
  $('dial').style.background='conic-gradient(#ffce20 '+totals.oee*100+'%,#ffffff25 '+totals.oee*100+'%)'
  document.querySelector('.pace i').style.width=clamp(totals.total/totals.plan)*100+'%'
  document.querySelector('.pace em').style.left=clamp(totals.expected/totals.plan)*100+'%'
  for(const el of document.querySelectorAll('[data-boardline]'))active(el,+el.dataset.boardline===s.line)
  for(let i=0;i<8;i++){
    const r=stationReading(s,i),row=rows[i],node=nodes[i]
    row.className=r.stage
    row.dataset.focus=(state.focus||state.single)&&i===state.selected?'1':'0'
    row.title=r.code+' · '+r.serial+' · '+r.label+(r.left?' · '+r.left+' 秒':'')
    row.querySelector('strong').textContent=r.label
    row.querySelector('em').textContent=r.left&&r.stage!=='done'?r.left+'s':r.stage==='done'?'✓':'—'
    row.style.setProperty('--progress',Math.max(1,r.progress*100)+'%')
    toggle(node,'run',r.stage==='work'||r.stage==='done')
    toggle(node,'alert',r.stage==='alarm')
    node.querySelector('small').textContent=r.serial.substring(3)
  }
  $('process').style.setProperty('--traveled',s.p*100+'%')
  const samples=electricSamples(s),tool=axisResults(s,state.torque)
  showInsulation(samples)
  showTorque(tool)
  const records=eventsFor(s,12)
  const key=s.line+'/'+records.map(r=>r.msg+r.time).join('/')
  if(key!==eventsKey){
    const el=$('events'),prev=el.scrollTop
    el.innerHTML=records.map(e=>'<button class="'+e.tag+'" data-st="'+e.id+'" title="'+e.title+'"><time>'+stamp(e.time)+'</time><b>'+STATIONS[e.id].code+'</b><span>'+e.msg+'</span></button>').join('')
    el.scrollTop=prev
    eventsKey=key
  }
  showDetails(state,s,totals,samples,tool)
}
