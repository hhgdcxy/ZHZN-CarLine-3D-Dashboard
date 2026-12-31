import {createInspection} from './studio.js'
import {entryView,backAction,locationTrail,renderTrail} from './navigation.js'
import {transferStatus} from './flow.js'
import {pickTrace,pickComponentTrace,traceVisit,traceStrip} from './trace.js'
import {SECTORS,HALLS,PARK_TOUR,sectorCode} from './campusPlan.js'
import {WORKSHOPS,isWorkshop,mainStep,shopLink,shopHash} from './workshopPlan.js'
import {createWorkshopBoard,workshopBar} from './workshop.js'
import {workshopCycle,markerTarget} from './workshopData.js'
import {workshopReel,frameInReel} from './workshopReel.js'
import {lapPoint} from './routes.js'
import {siteStats,siteBar,siteRows,panelTitle} from './sitePanel.js'
import {createAerialBoard,aerialBar} from './aerial.js'
import {labelPosition} from './aerialLayout.js'
import {fastening,hubRange,hubSteps} from './fastening.js'
import {Vector3} from 'three'
import {readAssets,createRenderer} from './render.js'
import {createRig} from './camera.js'
import {createLayout,LINES} from './layout.js'
import {STATIONS,ZONES,DETAILS,TAKT,clock,serial,clamp,ease} from './simulation.js'
import {productionTime,holdAt,command,lineAt,lineTotals,stationReading,shiftCSV,stamp,vehicleRecord} from './telemetry.js'
import {showPanels} from './panels.js'
const $=id=>document.getElementById(id)
const $$=q=>Array.from(document.querySelectorAll(q))
const text=(id,s)=>{const n=$(id);if(n.textContent!==String(s))n.textContent=s}
const html=(id,s)=>$(id).innerHTML=s
const toggle=(el,cls,value)=>el.classList.toggle(cls,!!value)
const active=(el,yes)=>{toggle(el,'on',yes);el.setAttribute('aria-pressed',String(!!yes))}
const display=(id,yes)=>$(id).hidden=!yes
const emptyFilter=()=>({query:'',rework:false,page:0})
const defaults=()=>({historyFilter:emptyFilter(),t:108,speed:4,playing:true,scenario:0,selected:0,selectedLine:0,
  campus:-1,siteAngle:0,sitePanel:true,aerialBoard:true,manualBird:false,shopLane:0,powerHours:6,selectedPlug:null,
  assemblyBoard:true,chase:false,shopStep:-1,shopPart:null,followEquipment:false,trace:null,reel:null,recordId:null,recordTool:'pack',
  board:true,zone:0,view:'3d',lineView:false,single:false,focus:false,roof:false,layers:false,tour:false,guide:false,
  split:false,show:[true,true,true,true],clean:false,explode:false,detail:'Pack',follow:false,
  hub:false,hubEnd:null,stops:[],torque:'pack',inspect:'',axis:null,tourTime:0,tourIndex:-1,chosen:false,hold:null})
const state=defaults()
let world,rig,engine,inspection,showAerial,showWorkshop,scale=1,W,H,dirty=true,lastPaint=-1
let exp=0,levels=[0,0,0,0],lastUI=0,priorPlay=true,selectedPart='',last=0,dragging=false
const buttons=arr=>arr.join('')
const rows=[],nodes=[]
let noticeTimeout,noticeEnd
function notice(msg,bad=false,ms=2600){
  clearTimeout(noticeTimeout);clearTimeout(noticeEnd)
  display('alerts',!!msg)
  text('alerts',msg)
  toggle($('alerts'),'warning',bad)
  $('alerts').classList.remove('fade')
  noticeTimeout=setTimeout(()=>{
    $('alerts').classList.add('fade')
    noticeEnd=setTimeout(()=>display('alerts',false),350)
  },ms)
}
function syncClock(){
  state.hold=productionTime(state.t,state.stops)
  state.scenario=holdAt(state.t,state.stops)?.type||0
}
function downloadReport(one=false){
  const line=lineAt(state.t,state.stops,state.selectedLine)
  const record=one?vehicleRecord(line,state.recordId):null
  if(one&&!record){notice('该车已不在当前班次内，请重新选择。',true);return}
  const csv=shiftCSV(line,record?[record]:undefined)
  const url=URL.createObjectURL(new Blob([csv],{type:'text/csv;charset=utf-8'}))
  const a=document.createElement('a')
  a.href=url
  a.download='总装仿真_'+(line.line?'B':'A')+'线_'+(record?record.serial:stamp(state.t).replaceAll(':',''))+'.csv'
  document.body.appendChild(a);a.click();a.remove()
  setTimeout(()=>URL.revokeObjectURL(url),2000)
}
function build(){
  html('campusnav',SECTORS.map(({name},i)=>'<button data-sector="'+i+'">'+(i?'<small>'+sectorCode(i)+'</small>':'')+name+'</button>').join(''))
  for(const [i,area] of SECTORS.entries()){
    if(!i)continue
    const marker=document.createElement('button')
    marker.className='siteTag';marker.dataset.sector=i;marker.id='sector'+i;marker.hidden=true
    marker.innerHTML='<small>'+sectorCode(i)+'</small>'+area.name
    $('tags').appendChild(marker)
  }
  html('rows',buttons(STATIONS.map(s=>`<button data-st="${s.i}" title="${s.code} · 查看该工位"><span>${s.no} ${s.name}</span><strong></strong><em></em><i></i></button>`)))
  html('choices',buttons(STATIONS.map(s=>`<button data-st="${s.i}"><code>${s.code}</code>${s.name}<span>›</span></button>`)))
  html('process',buttons(STATIONS.map(s=>`<button data-st="${s.i}"><i><b>${s.no}</b></i><span>${s.name}</span><small></small></button>`)))
  html('zones',buttons(ZONES.map((z,i)=>`<button data-zone="${i}">${z}</button>`)))
  html('layers',buttons(['屋架与照明','墙体与门窗','高架与物流','主装设备'].map((s,i)=>`<label><input type="checkbox" data-layer="${i}">${s}</label>`)))
  rows.push(...$$('#rows button'));nodes.push(...$$('#process button'))
  for(const st of STATIONS){
    const b=document.createElement('button')
    b.id='tag'+st.i;b.dataset.st=st.i;b.className='tag';b.hidden=true
    b.innerHTML=st.code+' · '+st.name+'<span>RUNNING</span>'
    $('tags').appendChild(b)
  }
  for(const [key,details] of Object.entries(DETAILS)){
    const b=document.createElement('button')
    b.id='dot'+key;b.dataset.part=key;b.title=details[0];b.className='dot';b.hidden=true
    b.setAttribute('aria-label',details[0]);$('tags').appendChild(b)
  }
}
function size(){
  dirty=true
  scale=Math.min(innerWidth/1600,innerHeight/900)*(+$('uiSize').value/100)
  W=innerWidth/scale;H=innerHeight/scale
  toggle($('ui'),'compactNav',W<1950)
  Object.assign($('ui').style,{width:W+'px',height:H+'px',transform:'scale('+scale+')'})
  rig?.resize();engine?.size();inspection?.resize()
  if(rig&&state.campus===0&&!state.manualBird)frameBird(0)
}
function closePop(){
  display('menu',false);display('about',false)
  $('campusnav').classList.remove('open')
  $('shopMenu').setAttribute('aria-expanded','false')
  $('brand').setAttribute('aria-expanded','false')
  $('stations').setAttribute('aria-expanded','false')
}
function showMenu(id,trigger){
  const open=$(id).hidden
  closePop()
  display(id,open)
  $(trigger).setAttribute('aria-expanded',String(open))
}
function setDetail(force=false){
  const key=state.detail
  display('details',state.explode&&!!key)
  if(!key||!state.explode||(!force&&selectedPart===key))return
  selectedPart=key
  const [title,info,...stats]=DETAILS[key]
  html('details',`<button class="close" data-act="closePart" aria-label="关闭部件信息">×</button><small>部件信息</small><h3>${title}</h3><p>${info}</p><dl>${stats.map(pair=>{const [a,b]=pair.split('|');return '<dt>'+a+'</dt><dd>'+b+'</dd>'}).join('')}</dl><small>纯电总装结构示意 · 参数为演示设定</small>`)
}
function refresh(){
  dirty=true
  syncClock()
  const s=state
  const outdoors=s.campus>=0
  const aerial=s.campus===0&&s.aerialBoard
  const workshop=isWorkshop(s.campus)&&!s.trace
  const shopBoard=workshop&&s.sitePanel
  const siteData=s.campus===0?s.aerialBoard:s.sitePanel
  toggle($('ui'),'in-campus',outdoors)
  toggle($('ui'),'aerial-board',aerial)
  toggle($('ui'),'in-workshop',workshop)
  display('campusBoard',aerial)
  display('workshopBoard',shopBoard)
  display('shopMenu',workshop)
  display('siteChase',!workshop||s.campus===8)
  display('board',s.board)
  document.title=outdoors?(s.campus===0?$('aerialHeading').textContent:SECTORS[s.campus].name+' · 新能源整车工厂'):$('title').querySelector('h1').textContent
  $('plant').setAttribute('aria-label',outdoors?'可旋转缩放的新能源整车工厂 · '+SECTORS[s.campus].name:'可旋转缩放的双线纯电总装车间')
  const dataButton=document.querySelector('[data-act="board"]')
  text('siteAngle',s.campus===0?'切换方向':s.siteAngle?'返回全景':s.campus===8?'计时门':HALLS.includes(s.campus)?'工位特写':
    s.campus===6&&s.selectedPlug!==null?String(s.selectedPlug+1).padStart(2,'0')+' 号枪':'近景')
  dataButton.textContent=workshop?(HALLS.includes(s.campus)?'车间数据':'区域数据'):outdoors?'厂区数据':'数据看板'
  const cover=document.querySelector('[data-act="roof"]')
  cover.textContent=outdoors?'厂房外观':'屋架'
  cover.hidden=outdoors&&s.campus>0&&s.campus!==4&&!HALLS.includes(s.campus)
  text('aboutTitle',outdoors?'新能源整车工厂':'纯电总装车间')
  html('aboutText',outdoors?'十一个分区 · 七个生产区域<br>点击厂房进入专属看板。选择工位切换镜头，点击工艺时间轴暂停查看对应动作。读数均为本地仿真。':'172 米双线厂房 · 24 台机械臂<br>每条线 8 个工位，节拍 75 秒。看板使用模拟数据，按所选产线显示。')
  text('aboutPick',outdoors?'单击建筑':'双击工位')
  text('aboutAction',outdoors?'查看分区':'进入单机')
  traceStrip($('vinTrace'),s.trace)
  active($('siteTrace'),!!s.trace||!!s.reel)
  const kits=s.campus===10||s.campus===11
  text('siteTrace',s.reel?'退出连播':s.trace?'退出追溯':kits?'配套追溯':'单车追溯')
  $('siteTrace').title=s.trace||s.reel?'返回原工位和时间':kits?'按当前配套车号查看电池、电驱和总装合装':'从白车身开始，复盘同一车号的十个生产节点'
  display('sitePanel',s.campus===4&&s.sitePanel)
  if(outdoors){
    if(s.campus===4&&s.sitePanel&&$('sitePanel').dataset.area!==String(s.campus)){
      $('sitePanel').dataset.area=s.campus
      html('sitePanel',panelTitle(s.campus))
    }
    $$('#campusnav button').forEach(el=>active(el,+el.dataset.sector===s.campus))
    active($('siteChase'),s.chase)
    active(document.querySelector('[data-act="bird"]'),s.campus===0)
  }
  if(!s.board)s.inspect=''
  const trail=locationTrail(s)
  renderTrail($('locationTrail'),trail)
  toggle($('place'),'deep',trail.length>2)
  toggle($('ui'),'has-board',s.board||aerial||shopBoard)
  toggle($('ui'),'isolated',s.single)
  toggle($('ui'),'clean',s.clean)
  toggle($('shade'),'off',!(s.board||aerial||shopBoard)||s.clean)
  display('restore',s.clean)
  display('layerPanel',s.layers)
  display('guideCard',s.guide)
  display('hubControls',s.selected===5&&(s.single||s.focus)&&!s.guide&&!s.explode&&!s.tour&&!s.follow&&!s.layers&&!s.trace)
  text('hubView',s.hub?'退出特写':'轮毂特写')
  active($('hubView'),s.hub)
  const strip=$('strip')
  if(Boolean(strip.dataset.local)!==s.hub||!strip.children.length){
    if(s.hub)strip.dataset.local='1'
    else delete strip.dataset.local
    strip.innerHTML=(s.hub?hubSteps.map(([title,start,end],i)=>
      '<span style="flex:'+(i===0?end:i===hubSteps.length-1?1-start:end-start)+'">'+title+'</span>').join(''):
      '<span>移交</span><span>RFID锁止</span><span>拆门 / 座舱 / 电池合装 / 四轮 / 标定</span><span>扭矩复核</span><span>待序</span>')+'<i></i>'
  }
  text('dockClockLabel',s.reel?'连播进度':'演示时钟')
  $('scrub').setAttribute('aria-label',s.reel?'拖动工艺连播进度':s.hub?'拖动轮毂拧紧进度':s.trace?'拖动追溯工序进度':'拖动演示时间')
  $('scrub').step=s.hub||s.reel?'.01':'.1'
  const st=STATIONS[s.selected]
  const atStation=s.focus||s.single||s.follow
  $$('#choices button, #rows button').forEach(el=>el.setAttribute('aria-current',String(atStation&&+el.dataset.st===s.selected)))
  $$('#choices button').forEach(el=>active(el,atStation&&+el.dataset.st===s.selected))
  $$('[data-line]').forEach(el=>active(el,+el.dataset.line===s.selectedLine))
  $$('[data-zone]').forEach(el=>active(el,!atStation&&!s.lineView&&+el.dataset.zone===s.zone))
  $$('[data-scenario]').forEach(el=>active(el,+el.dataset.scenario===s.scenario))
  $$('[data-view]').forEach(el=>active(el,el.dataset.view===s.view))
  $$('[data-act].switch').forEach(el=>active(el,s[el.dataset.act]))
  if(outdoors)active(dataButton,siteData)
  $$('[data-layer]').forEach(el=>el.checked=s.show[el.dataset.layer])
  text('extra',s.single?(s.explode?'收拢拆分':'爆炸拆分'):'跟随工件')
  active($('extra'),s.explode||s.follow)
  active(document.querySelector('[data-act="all"]'),!s.single)
  active(document.querySelector('[data-act="single"]'),s.single)
  document.querySelector('[data-act="splitAll"]').textContent=s.split?'合拢车间':'四层展开'
  text('play',s.playing?'Ⅱ 暂停':'▶ 播放')
  text('playstate',s.playing?'播放中':s.explode?'已拆分':'已暂停')
  toggle($('playstate'),'stop',!s.playing)
  $('speed').value=String(s.speed)
  $('speed').disabled=$('play').disabled=$('scrub').disabled=s.explode
  if(s.guide){
    html('guideCard',`<h3>${st.code} · ${st.name}<button data-act="guide" aria-label="关闭工艺说明">×</button></h3><p>${st.info}</p><div class="step">${st.no} / 08 <button data-st="${(st.i+1)%8}">下一工位 →</button></div>`)
  }
  setDetail()
  updateStats()
}
function updateStats(){
  const s=state
  const line=lineAt(s.t,s.stops,s.selectedLine)
  const totals=lineTotals(line)
  const reading=stationReading(line,s.selected)
  const {phase,p,hold}=line
  const status=s.hub?fastening(p).label:reading.label
  if(s.selected===5)text('hubStatus',status)
  const st=STATIONS[s.selected]
  text('elapsed',clock(s.reel?.elapsed??s.t));text('vehicle',serial(line,s.selected,s.selectedLine))
  text('count',line.wip+' 台');text('done',totals.total+' 台')
  text('work',s.explode?'已暂停 · 查看部件':hold?(line.fault?'CH-40 · #07 轴偏低':'QA-80 · 前视复标')+' · 联锁中':st.name+' · '+status)
  if(!dragging){
    const max=Math.max(1200,(Math.floor(s.t/1200)+1)*1200)
    const [start,end]=s.reel?[0,s.reel.duration]:s.hub?s.hubRange:s.trace?[s.trace.from,s.trace.end]:[0,max]
    $('scrub').max=(end-start).toFixed(2)
    $('scrub').value=((s.reel?.elapsed??s.t)-start).toFixed(2)
  }
  $('scrub').style.setProperty('--pct',100*Number($('scrub').value)/Number($('scrub').max)+'%')
  $('strip').lastElementChild.style.left=((s.hub?p:phase/TAKT)*100)+'%'
  if(s.campus>=0){
    const stats=siteStats(s,world.campus)
    const aerial=s.campus===0&&s.aerialBoard
    const data=isWorkshop(s.campus)&&!s.trace&&s.sitePanel?showWorkshop(s,stats):null
    html('siteInfo',s.trace?traceReading(s,line):aerial?aerialBar(stats,world.campus):data?workshopBar(s,data):siteBar(stats))
    if(aerial)showAerial(s,stats)
    else if(s.campus===4&&s.sitePanel)$('sitePanel').querySelector('.siteRows').innerHTML=siteRows(stats.items)
  }
  if(s.board)showPanels(s,line,totals,rows,nodes)
}

function traceReading(s,line){
  const {from,end}=s.trace
  const seconds=Math.max(0,end-s.t)
  const step=traceVisit(s.trace)
  const status=step.sector===5?transferStatus(line,step.slot):s.t>s.trace.origin.t?'后续预演':s.trace.component?'配套工序':'单车工序'
  return '<span>仿真时钟 <b>'+stamp(s.t)+'</b></span><span>'+status+' <b>'+step.name+'</b></span>'+
    '<span>当前工序 <b>'+(s.t-from).toFixed(1)+' s</b></span><span>剩余 <b>'+seconds.toFixed(1)+' s</b></span>'+
    '<span>选择上方节点或拖动滑条回放</span>'
}
function openVisit(trace,index){
  const win=trace.windows[index]
  if(!win)return
  const s=state,visit=traceVisit({...trace,index})
  if(visit.sector)area(visit.sector,1,null)
  else station(visit.slot,trace.lane)
  Object.assign(s,{trace:{...trace,index,...win},t:win.at,playing:false,selectedLine:trace.lane,
    board:false,sitePanel:false,inspect:'',roof:false})
  syncClock()
  rig.visit(visit,trace.lane)
}
function leaveTrace(){
  const s=state,origin=s.trace?.origin
  if(!origin)return
  s.trace=null
  if(origin.campus>=0)area(origin.campus,origin.siteAngle,.93)
  else if(origin.focus||origin.single){
    s.single=origin.single
    station(origin.selected,origin.selectedLine,.84)
  }else if(origin.lineView)showLine(origin.selectedLine)
  else setZone(origin.zone,.93)
  Object.assign(s,origin)
  if(s.chase)rig.chase(trackCar(),0,true)
  else if(s.campus>0&&s.shopStep>=0&&!s.roof)rig.equipment(s)
  syncShopLink()
  syncClock()
}
function startTrace(stored=false){
  const s=state
  const kits=s.campus===10||s.campus===11
  const trace=stored?pickTrace(s,s.selectedLine,s.recordId):kits?pickComponentTrace(s):pickTrace(s,HALLS.includes(s.campus)&&s.shopLane?1:undefined)
  const first=trace.startIndex>=0?trace.startIndex:trace.windows.findIndex(Boolean)
  if(first<0){notice(trace.skipped?.includes('联锁中')?'该车号的后续工序正在等待联锁解除。':'开屏前的仿真记录没有回放画面。');return}
  trace.origin={...s,trace:null,follow:false,hub:false,hubEnd:null,tour:false,view:'3d'}
  openVisit(trace,first)
}
function manual(){
  if(state.reel){leaveReel(false);refresh()}
  state.followEquipment=false
  if(state.campus===0)state.manualBird=true
  if(state.chase||state.tour||state.follow||state.view!=='3d'){
    state.chase=false
    state.tour=false;state.follow=false;state.view='3d';refresh()
  }
}
function leaveExplosion(){
  if(!state.explode)return
  state.explode=false;state.playing=priorPlay
  selectedPart=''
}
function leaveLayers(){
  if(!state.layers)return
  state.layers=state.split=state.roof=false
  state.show=[true,true,true,true]
}
function clearMovement(){
  if(state.reel)leaveReel(true)
  leaveExplosion()
  state.trace=null
  state.tour=state.follow=state.hub=state.lineView=false
  state.hubEnd=null
  state.view='3d'
}
function exitSite(){
  if(state.campus<0)return
  Object.assign(state,{campus:-1,chase:false,shopStep:-1,shopPart:null,followEquipment:false,roof:false,board:state.assemblyBoard})
  syncShopLink()
}
function frameBird(duration){
  state.manualBird=false
  rig.campus(0,state.siteAngle,state.view,duration,state.aerialBoard?{width:W,height:H}:null)
}
function syncShopLink(){
  const s=state
  if(s.trace||s.reel||s.tour||location.hash==='#studio')return
  const hash=isWorkshop(s.campus)?shopHash(s.campus,s.shopStep,s.shopLane,s.selectedPlug,s.shopPart):s.campus<0?'#assembly':''
  if(location.hash!==hash)history.replaceState(history.state,'',location.href.split('#')[0]+hash)
}
function trackCar(){
  const car=world.campus.testCars[Math.max(0,state.shopStep)]
  return lapPoint(state.t+car.offset,car.lane)
}
function focusShop(index,lane=state.shopLane,plug=null,duration=.87,part=null){
  const s=state
  if(!isWorkshop(s.campus))return
  if(index<0){area(s.campus,0,duration);return}
  clearMovement()
  showEquipment(index,lane,plug,duration,part)
  syncShopLink()
}
function showEquipment(index,lane,plug,duration,part){
  const s=state
  Object.assign(s,{shopStep:index,shopLane:lane,siteAngle:1,chase:s.campus===8,
    shopPart:part,followEquipment:s.campus===5&&index===1||part!=null&&(s.campus===10||s.campus===11),roof:false})
  if(s.campus===6)s.selectedPlug=plug
  if(s.chase)rig.chase(trackCar(),0,true)
  else rig.equipment(s,duration)
}
function startReel(){
  const s=state
  if(!isWorkshop(s.campus)||s.trace)return
  const reel=workshopReel(s,siteStats(s,world.campus),world.campus)
  if(!reel.clips.length){
    notice('当前联锁尚未解除，切换到 B 线可查看连播。',true)
    return
  }
  reel.origin={t:s.t,playing:s.playing,speed:s.speed,shopLane:s.shopLane,shopStep:s.shopStep,
    shopPart:s.shopPart,selectedPlug:s.selectedPlug,chase:s.chase,followEquipment:s.followEquipment,
    siteAngle:s.siteAngle,view:s.view,roof:s.roof}
  reel.camera=rig.bookmark()
  clearMovement()
  Object.assign(s,{reel,playing:true,speed:1,roof:false})
  moveReel(0)
  if(reel.blocked)notice('联锁未解除，只播放可以到达的工序。',true)
  else if(reel.shifted)notice('本车首道工序早于演示起点，连播从首台可完整回放的车辆开始。')
}
function leaveReel(restore){
  const s=state,r=s.reel
  if(!r)return
  s.reel=null
  if(restore){
    Object.assign(s,r.origin)
    rig.to(...r.camera,0)
  }else{
    s.playing=false;s.speed=r.origin.speed
  }
  syncClock()
  syncShopLink()
}
function moveReel(position){
  const s=state,r=s.reel
  const {index,elapsed,t,clip}=frameInReel(r,position)
  const cut=index!==r.index
  Object.assign(r,{index,elapsed})
  s.t=t
  if(cut)showEquipment(clip.step,s.shopLane,clip.plug,0,clip.part)
  const end=elapsed>=r.duration
  if(end)s.playing=false
  if(cut||end)refresh()
}
function seekShop(d){
  const s=state
  if(s.reel&&d.event===undefined){
    const r=s.reel
    if(d.phase!==undefined)moveReel(r.clips[+d.phase].start)
    else if(d.restart!==undefined){s.playing=true;moveReel(0)}
    else{
      const shot=r.clips[r.index]
      s.playing=false
      moveReel((shot.start+shot.end)/2)
    }
    return
  }
  if(s.reel)leaveReel(false)
  const cycle=workshopCycle(s,siteStats(s,world.campus),world.campus)
  if(!cycle)return
  const restart=d.restart!==undefined
  const still=d.highlight!==undefined?cycle.highlight:null
  const next=still?still.time:restart?cycle.from:d.event!==undefined?+d.event:cycle.entries[+d.phase]?.time
  if(!(next>=0&&Number.isFinite(next)))return
  s.t=next;s.tour=false;s.playing=restart
  syncClock()
  if(still)focusShop(still.step,s.shopLane,still.plug,.55,s.shopPart)
}
function scrubProfile(el,key){
  const s=state
  if(!isWorkshop(s.campus)||s.trace)return
  if(s.reel)leaveReel(false)
  const cycle=workshopCycle(s,siteStats(s,world.campus),world.campus)
  if(!cycle)return
  const {phase,duration}=cycle
  const delta=duration>=86400?60:duration>=600?1:.05
  const point=key?({ArrowLeft:phase-delta,ArrowRight:phase+delta,ArrowDown:phase-delta,ArrowUp:phase+delta,
    Home:0,End:duration})[key]:Number(el.value)
  if(!Number.isFinite(point))return
  s.t=cycle.seek(point);s.tour=false;s.playing=false
  refresh()
}
function area(index,angle=0,duration=1.45,keepTour=false){
  if(index===4&&!keepTour){setZone(0);return}
  const s=state
  const entering=s.campus!==index
  if(!keepTour)clearMovement()
  leaveLayers()
  Object.assign(s,{campus:index,siteAngle:angle,shopStep:-1,shopPart:null,followEquipment:false,guide:false,single:false,focus:false,
    view:'3d',roof:index===0,board:false,chase:false,follow:false})
  if(entering&&isWorkshop(index))s.sitePanel=true
  if(duration===null)return
  if(index===0){
    frameBird(duration)
  }else if(angle&&isWorkshop(index)&&index!==8){
    const step=index===6&&s.selectedPlug!=null?Math.floor(s.selectedPlug/20):mainStep(index)
    focusShop(step,s.shopLane,s.selectedPlug,duration)
  }else rig.campus(index,angle,'3d',duration,null,s.selectedPlug)
  syncShopLink()
}
function setZone(index,duration){
  exitSite();clearMovement();leaveLayers()
  Object.assign(state,{zone:index,focus:false,single:false,guide:false,roof:false,inspect:''})
  rig.zone(index,duration)
}
function showLine(line){
  exitSite();clearMovement();leaveLayers()
  Object.assign(state,{selectedLine:line,lineView:true,zone:0,focus:false,single:false,guide:false,roof:false,inspect:''})
  rig.line(line)
}
function returnTo(destination){
  const s=state
  const {campus,selected,selectedLine}=s
  closePop()
  notice('')
  if(s.trace)leaveTrace()
  if(destination==='production'){
    s.inspect='production'
  }else if(destination==='torque'){
    s.axis=null
  }else{
    // A close-up temporarily hides the rails. Restore the user's dashboard
    // setting when navigating up, even if the camera started on a trace.
    if(destination==='home'){s.clean=false;area(0)}
    if(destination==='sector'||destination==='shopLine')area(campus)
    if(destination==='shopStation')focusShop(s.shopStep)
    if(destination==='assembly')setZone(0)
    if(destination==='line')showLine(selectedLine)
    if(destination==='station'){
      s.single=s.guide=false
      station(selected,selectedLine)
    }
    if(s.campus<0)s.board=s.assemblyBoard
  }
  refresh()
}
function station(i,l=state.selectedLine,duration){
  exitSite();clearMovement();leaveLayers()
  if(i===5||i===3){state.torque=i===5?'wheel':'pack';state.axis=null}
  Object.assign(state,{selected:i,selectedLine:l,focus:true,chosen:true,roof:false,inspect:''})
  rig.station(i,l,state.single,duration)
}
function scenario(index){
  clearMovement();leaveLayers()
  const s=state
  const prior=s.scenario
  const next=command(s.t,s.stops,index)
  s.t=next.t;s.stops=next.stops;s.roof=false
  s.inspect='';s.axis=null
  syncClock()
  if(index){
    station(index===1?3:7,0)
    notice(index===1?'CH-40  ·  #07 低扭矩，A 线联锁':'QA-80  ·  前视相机复标中',index===1)
  }else{
    if(!s.single&&!prior)setZone(0)
    else station(s.selected)
    if(prior)notice('复核通过  ·  已恢复标准工况')
  }
}
function beginFollow(){
  const s=state
  s.follow=s.focus=true;s.lineView=s.tour=s.hub=s.roof=false;s.hubEnd=null;s.view='3d';s.inspect=''
  const line=lineAt(s.t,s.stops,s.selectedLine)
  s.followCycle=line.cycle;s.followStart=s.selected
  rig.follow(STATIONS[s.selected].x+line.travel*10,1.788,-LINES[s.selectedLine],true)
}
function toggleExplode(){
  const s=state
  if(s.explode){
    leaveExplosion()
    rig.station(s.selected,s.selectedLine,true)
  }else{
    s.hub=false;s.hubEnd=null
    priorPlay=s.playing
    Object.assign(s,{playing:false,explode:true,board:false,guide:false,detail:'Pack',view:'3d'})
    rig.explode(s.selected,s.selectedLine)
  }
}
async function act(key){
  const s=state
  if(key!=='clean')notice('')
  if(key==='studio'){inspection.open();return}
  if(s.reel&&key==='trace')key='reel'
  if(s.reel&&!['play','clean','full','reel','board'].includes(key))leaveReel(true)
  if(s.trace&&!['play','clean','full','trace','endTrace'].includes(key))s.trace=null
  switch(key){
    case 'reel':s.reel?leaveReel(true):startReel();break
    case 'trace':s.trace?leaveTrace():startTrace();break
    case 'endTrace':leaveTrace();break
    case 'reviewVin':startTrace(true);break
    case 'exportVin':downloadReport(true);break
    case 'campus':
      if(s.campus<0)area(0)
      else setZone(0)
      break
    case 'bird':area(0);break
    case 'shopStation':focusShop(s.shopStep);break
    case 'shopOverview':area(s.campus);break
    case 'plantState':{
      const stop=holdAt(s.t,s.stops)
      if(!stop){area(4);break}
      station(stop.id,0)
      s.board=true
      if(stop.type===1)s.torque='pack'
      break
    }
    case 'angle':area(s.campus,1-s.siteAngle,.97);break
    case 'chase':
      if(s.chase){area(8,1);break}
      if(s.campus!==8)area(8)
      focusShop(Math.max(0,s.shopStep))
      break
    case 'overview':case 'all':
      setZone(0);break
    case 'single':
      clearMovement()
      s.single=true;s.board=false
      station(s.chosen?s.selected:3)
      break
    case 'wheel':case 'replay':{
      if(s.hub&&key==='wheel'){station(5);break}
      if(s.scenario&&!s.selectedLine){
        notice('A 线联锁中。请先恢复标准工况，或在 B 线查看拧紧。',true)
        break
      }
      s.board=false;s.hub=true;s.view='3d';s.focus=true
      const paused=s.t-productionTime(s.t,s.stops,s.selectedLine)
      let [start,end]=hubRange(s.t-paused,s.selectedLine).map(t=>t+paused)
      if(!s.selectedLine){
        const lastStop=s.stops.filter(h=>h.end!==null&&h.end<=s.t).at(-1)
        if(lastStop&&lastStop.end>=start){start+=TAKT;end+=TAKT}
      }
      s.hubRange=[start,end]
      if(key==='replay'||s.t<start||s.t>=end){
        s.t=start
        s.playing=true
      }
      s.hubEnd=end
      rig.wheel(s.selectedLine)
      break
    }
    case 'extra':
      if(s.single)toggleExplode()
      else if(s.follow)s.follow=false
      else{
        leaveLayers()
        beginFollow()
      }
      break
    case 'play':
      if(!s.explode){
        if(s.reel&&!s.playing&&s.reel.elapsed>=s.reel.duration)moveReel(0)
        if(s.trace&&!s.playing&&s.t>=s.trace.end-.001)s.t=s.trace.from
        if(s.hub&&!s.playing){
          const [start,end]=s.hubRange
          if(s.t>=end-.001)s.t=start
          s.hubEnd=end
        }
        s.playing=!s.playing
      }
      break
    case 'board':
      if(s.campus===0){s.aerialBoard=!s.aerialBoard;if(!s.manualBird)frameBird(.54);break}
      if(s.campus>=0){s.sitePanel=!s.sitePanel;break}
      if(s.explode)leaveExplosion()
      leaveLayers();s.guide=false;s.assemblyBoard=s.board=!s.board
      if(s.single&&s.board&&!s.hub)rig.station(s.selected,s.selectedLine,true)
      break
    case 'tour':
      if(s.tour){s.tour=false;break}
      if(s.campus>=0){
        s.tour=s.playing=true;s.chase=false
        s.tourIndex=-1;s.tourTime=0
        break
      }
      setZone(0)
      s.playing=s.tour=true
      s.tourIndex=-1;s.tourTime=0
      break
    case 'guide':
      if(s.guide){s.guide=false;break}
      s.board=false;station(s.selected);s.guide=true
      break
    case 'roof':
      if(s.campus>=0){
        s.tour=s.chase=false;s.roof=!s.roof;s.view='3d'
        if(s.campus>0)rig.standard('3d',s)
        break
      }
      if(s.focus||s.single||s.lineView||s.zone||s.explode||s.hub)setZone(0)
      s.inspect=''
      s.tour=false;s.roof=!s.roof;s.show[0]=s.roof
      if(s.roof&&!s.layers)rig.to([0,6.455,0],[58,55,92])
      if(!s.roof&&!s.layers)rig.standard('3d',s)
      break
    case 'layers':
      if(!s.layers){
        setZone(0);s.board=false;s.layers=true
        s.show=[s.roof,true,true,true]
        rig.to([0,2,0],[52,66,99],1.2)
      }else{leaveLayers();setZone(0)}
      break
    case 'splitAll':
      s.split=!s.split
      s.roof=s.split
      s.show=[s.split,true,true,true]
      if(s.split)rig.to([0,20,0],[55,62,138],1.15)
      else rig.to([0,2,0],[52,66,99])
      break
    case 'full':
      try{
        if(!document.fullscreenElement)await document.documentElement.requestFullscreen()
        else await document.exitFullscreen()
      }catch{notice('当前窗口不支持网页全屏，可在浏览器中按 F11。')}
      break
    case 'download':downloadReport();break
    case 'clean':s.clean=!s.clean;break
    case 'closePart':s.detail=null;break
    case 'reset':{
      const bird=s.campus>=0
      Object.assign(s,defaults())
      if(bird)area(0)
      else rig.zone(0)
      break
    }
  }
  refresh()
}
function interactions(){
  $('leftDetail').addEventListener('input',e=>{
    if(e.target.id!=='vinFind')return
    state.historyFilter={...state.historyFilter,query:e.target.value,page:0}
    updateStats()
  })
  $('ui').addEventListener('click',e=>{
    const b=e.target.closest('button')
    if(!b)return
    if(b.id==='stations'){showMenu('menu','stations');return}
    if(b.id==='brand'){showMenu('about','brand');return}
    if(b.id==='shopMenu'){
      const open=!$('campusnav').classList.contains('open')
      closePop()
      toggle($('campusnav'),'open',open)
      b.setAttribute('aria-expanded',String(open));return
    }
    const d=b.dataset
    if(state.reel&&d.view)leaveReel(false)
    if(d.destination){returnTo(d.destination);return}
    if(d.shoplane!==undefined){
      state.shopLane=+d.shoplane
      if(isWorkshop(state.campus)&&state.shopStep>=0)focusShop(state.shopStep,state.shopLane,null,.87,state.shopPart)
      syncShopLink();refresh();return
    }
    if(d.equipment!==undefined){closePop();focusShop(+d.equipment);refresh();return}
    if(d.weld!==undefined||d.marker!==undefined){
      if(state.reel)leaveReel(false)
      const n=+(d.weld??d.marker)
      const {time,shopStep,shopPart}=markerTarget(state,siteStats(state,world.campus),world.campus,n)
      if(!Number.isFinite(time)||time<0)return
      closePop()
      state.t=time;state.playing=false;syncClock()
      focusShop(shopStep,state.shopLane,null,.51,shopPart)
      if(state.campus===8&&n===19)notice('本圈已完成，车辆通过计时线。')
      refresh();return
    }
    if(d.driver!==undefined||d.rack!==undefined||d.container!==undefined){
      closePop()
      const part=+(d.driver??d.rack??d.container)
      const step=d.driver!==undefined?3:d.container!==undefined?2:0
      focusShop(step,state.shopLane,null,.61,step===state.shopStep&&part===state.shopPart?null:part)
      refresh();return
    }
    if(d.socket!==undefined){closePop();focusShop(+d.socket<20?0:1,state.shopLane,+d.socket);refresh();return}
    if(d.phase!==undefined||d.restart!==undefined||d.event!==undefined||d.highlight!==undefined){seekShop(d);refresh();return}
    if(d.hours!==undefined){state.powerHours=+d.hours;updateStats();return}
    if(d.plug!==undefined){
      state.selectedPlug=state.selectedPlug===+d.plug?null:+d.plug
      updateStats();return
    }
    if(d.plantLine!==undefined){
      closePop()
      setZone(0)
      const n=d.plantVin===undefined?null:+d.plantVin
      Object.assign(state,{board:true,selectedLine:+d.plantLine,inspect:n===null?'production':'record',
        historyFilter:emptyFilter(),recordId:n,recordTool:'pack'})
      refresh();return
    }
    if(d.visit!==undefined&&state.trace){openVisit(state.trace,+d.visit);refresh();return}
    if(d.history){
      const filter=state.historyFilter
      state.historyFilter=d.history==='retry'?{...filter,rework:!filter.rework,page:0}:
        {...filter,page:filter.page+(d.history==='prev'?-1:1)}
      updateStats();return
    }
    if(d.record!==undefined){
      state.recordId=+d.record;state.recordTool='pack';state.inspect='record'
      refresh();return
    }
    if(d.recordtool!==undefined){state.recordTool=d.recordtool;refresh();return}
    if(d.inspect!==undefined||d.axis!==undefined){
      if(b.id==='axisFault'){state.board=true;state.torque='pack'}
      if(d.inspect==='production'&&state.inspect!=='record')state.historyFilter=emptyFilter()
      state.inspect=d.inspect??'torque'
      state.axis=b.id==='axisFault'?6:d.axis===undefined?null:+d.axis
      refresh();return
    }
    if(d.torque!==undefined){state.torque=d.torque;state.axis=null;refresh();return}
    if(d.boardline!==undefined){
      const l=+d.boardline
      const detail=state.inspect==='record'?'production':state.inspect
      if(state.single||state.focus)station(state.selected,l)
      else if(state.lineView){
        state.selectedLine=l
        rig.standard(state.view,state)
      }
      else state.selectedLine=l
      state.inspect=detail
      refresh();return
    }
    if(d.line!==undefined){
      const l=+d.line
      if(state.single||state.focus)station(state.selected,l)
      else showLine(l)
      refresh();return
    }
    closePop()
    if(d.act){act(d.act);return}
    if(d.sector!==undefined){
      if(b.closest('#campusBoard')){
        state.sitePanel=true
        if(+d.sector===4)state.selectedLine=state.shopLane
      }
      const locate=b.id==='plantConnected'&&state.selectedPlug!==null
      area(+d.sector,locate?1:0)
    }
    if(d.zone!==undefined)setZone(+d.zone)
    if(d.st!==undefined)station(+d.st)
    if(d.view){
      state.view=d.view;state.tour=state.follow=state.hub=state.chase=false;state.hubEnd=null
      if(state.trace&&d.view==='3d')rig.visit(traceVisit(state.trace),state.trace.lane)
      else if(state.campus===0)frameBird(1.1)
      else if(d.view==='3d'&&state.campus>0&&state.shopStep>=0)focusShop(state.shopStep,state.shopLane,state.selectedPlug,.87,state.shopPart)
      else rig.standard(d.view,state)
    }
    if(d.scenario!==undefined)scenario(+d.scenario)
    if(d.part){state.detail=d.part;setDetail(true)}
    refresh()
  })
  $('layers').addEventListener('change',e=>{
    const i=+e.target.dataset.layer
    state.show[i]=e.target.checked
    if(i===0)state.roof=e.target.checked
    refresh()
  })
  $('quality').onchange=e=>{engine.size(+e.target.value);dirty=true}
  $('uiSize').oninput=e=>{text('uiZoom',e.target.value+'%');size()}
  $('speed').onchange=e=>{state.speed=+e.target.value;refresh()}
  $('workshopBoard').addEventListener('input',e=>{
    if(e.target.id==='wsScrub')scrubProfile(e.target)
  })
  $('workshopBoard').addEventListener('keydown',e=>{
    if(e.target.id==='wsScrub'&&/^(Arrow(Left|Right|Up|Down)|Home|End)$/.test(e.key)){
      e.preventDefault()
      scrubProfile(e.target,e.key)
    }
  })
  $('scrub').addEventListener('input',e=>{
    if(state.reel){
      moveReel(Number(e.target.value))
    }else if(state.trace){
      state.t=clamp(state.trace.from+Number(e.target.value),state.trace.from,state.trace.end)
    }else if(state.hub){
      const [start,end]=state.hubRange
      state.t=clamp(start+Number(e.target.value),start,end)
      state.hubEnd=end
    }else{
      state.t=Number(e.target.value)
      state.hubEnd=null
    }
    state.tour=state.follow=false
    syncClock()
    refresh()
  })
  $('scrub').onpointerdown=()=>dragging=true
  window.addEventListener('pointerup',()=>{if(dragging){dragging=false;refresh()}})
  window.addEventListener('pointercancel',()=>dragging=false)
  document.addEventListener('keydown',e=>{
    if(inspection.active){inspection.key(e);return}
    if(e.target.id==='vinFind'&&e.code==='Escape'&&e.target.value)return
    if((e.target.matches('input,select')&&!['Space','Escape'].includes(e.code))||e.ctrlKey||e.metaKey||e.altKey)return
    if(e.code==='Space'){e.preventDefault();act('play')}
    if(e.code==='KeyI'&&!e.repeat){closePop();act('studio');return}
    if(e.code==='KeyF')act('full')
    if(e.code==='KeyH')act('clean')
    if(e.key==='Escape'){
      if(!$('menu').hidden||!$('about').hidden||$('campusnav').classList.contains('open')){closePop();return}
      if(state.inspect&&state.board){state.inspect='';refresh();return}
      const action=backAction(state)
      if(action)act(action)
      return
    }
    if(e.key==='0'){closePop();act('campus')}
    if(/^[1-8]$/.test(e.key)){
      const i=+e.key-1,shop=WORKSHOPS[state.campus]
      if(shop&&!shop.steps[i])return
      closePop()
      if(shop)focusShop(i)
      else station(i)
      refresh()
    }
  })
  let start,clickTimer
  const canvas=$('plant')
  canvas.addEventListener('pointerdown',e=>{closePop();start=[e.clientX,e.clientY]})
  canvas.addEventListener('pointerup',e=>{
    if(inspection.active||!start||e.button!==0||state.clean||state.layers||state.single||state.hub||Math.hypot(e.clientX-start[0],e.clientY-start[1])>5)return
    if(state.campus>=0){
      if(isWorkshop(state.campus)&&!state.trace){
        const hit=rig.pickEquipment(e.clientX,e.clientY,state,world.campus)
        if(hit){focusShop(hit.index,hit.lane,hit.plug);refresh();return}
      }
      const sector=rig.pickCampus(e.clientX,e.clientY)
      if(sector&&sector!==state.campus){area(sector);refresh()}
      return
    }
    const hit=rig.pick(e.clientX,e.clientY)
    if(hit){
      clearTimeout(clickTimer)
      clickTimer=setTimeout(()=>{if(!inspection.active&&!state.single){station(hit.i,hit.l);refresh()}},188)
    }
  })
  canvas.addEventListener('dblclick',e=>{
    if(inspection.active||state.campus>=0||state.clean||state.layers||state.single||state.hub)return
    clearTimeout(clickTimer)
    const hit=rig.pick(e.clientX,e.clientY)
    if(hit){
      state.single=true;state.board=false
      station(hit.i,hit.l)
      refresh()
    }
  })
  canvas.addEventListener('contextmenu',e=>e.preventDefault())
  document.addEventListener('visibilitychange',()=>{last=0})
  window.addEventListener('resize',size)
}
const offset={
  Pack:[-.24,-.59,.26],Shield:[-.682,-.709,.104],Cooler:[.991,-.45,.173],
  DriveF:[1.47,-.113,.48],DriveR:[-1.47,-.207,.436],Wheel:[0,.125,0],
  Glass:[.013,0,1.514],Cockpit:[.74,-.15,.915],Shell:[1.657,-.692,.766],
  Seats:[-.66,-.406,1.052],Door:[-.681,-.878,.761]
}
const point=new Vector3()
function locate(o,coords,el,safe=false){
  point.fromArray(coords).applyMatrix4(o.matrixWorld).project(rig.camera)
  const x=(point.x+1)*W*.5, y=(1-point.y)*H*.5
  const left=state.board?462:100,top=state.board?286:110
  const cull=point.z>1||point.z<-1||x<0||x>W||y<0||y>H||
    safe&&(x<left||x>W-left||y<top||y>H-(state.board?296:150))
  el.hidden=cull
  if(!cull)el.style.transform='translate3d('+x+'px,'+y+'px,0) translate(-50%,-50%)'
}
function markers(){
  const s=state
  const cell=world.cells[s.selectedLine][s.selected]
  $('leader').style.display='none'
  const placed=[]
  for(let i=1;i<SECTORS.length;i++){
    const tag=$('sector'+i)
    if(s.campus!==0||s.view==='front'||s.view==='side'){tag.hidden=true;continue}
    point.setFromMatrixPosition(world.campus.anchors[i].matrixWorld).project(rig.camera)
    const pos=Math.abs(point.z)<=1&&labelPosition((point.x+1)*W/2,(1-point.y)*H/2,placed,W,H,s.aerialBoard)
    tag.hidden=!pos
    if(!pos)continue
    placed.push(pos)
    tag.style.transform='translate3d('+pos.x+'px,'+pos.y+'px,0) translate(-50%,-50%)'
    tag.style.setProperty('--shift',pos.shift+'px')
    tag.style.setProperty('--lift',pos.lift+'px')
  }
  const fault=$('axisFault')
  fault.hidden=true
  if(s.scenario===1&&s.selectedLine===0&&s.selected===3&&s.focus&&!s.explode&&!s.layers){
    locate(cell.packTools[6],[0,0,-.056],fault,true)
  }
  for(let [key,coords] of Object.entries(offset)){
    const el=$('dot'+key)
    if(!s.explode||exp<.85){el.hidden=true;continue}
    const anchor=cell.car.anchors[key]
    locate(anchor,coords,el)
    toggle(el,'active',s.detail===key)
    if(s.explode&&key===s.detail&&!el.hidden){
      const px=(1+point.x)*W/2,py=(1-point.y)*H/2
      const cx=$('details').offsetLeft,cy=H*.433-69
      $('leader').removeAttribute('hidden');$('leader').style.display='block'
      $('leader').firstElementChild.setAttribute('d','M'+px+' '+py+' L'+(cx-70)+' '+cy+' H'+cx)
    }
  }
  for(const st of STATIONS){
    const el=$('tag'+st.i)
    const stopped=s.scenario&&!s.selectedLine
    const bad=stopped&&s.scenario===1&&st.i===3
    const calib=stopped&&s.scenario===2&&st.i===7
    const show=s.campus<0&&!s.explode&&!s.layers&&(stopped||s.guide||s.follow)&&(!s.single||st.i===s.selected)
    if(!show||!stopped&&st.i!==s.selected){el.hidden=true;continue}
    const c=world.cells[s.selectedLine][st.i]
    locate(c.root,[0,0,s.focus&&s.selected===st.i?3.235:5.63],el,true)
    toggle(el,'alarm',bad);toggle(el,'blue',calib||st.i===6)
    const status=bad?'TORQUE FAULT':calib?'ADAS CALIB':st.i===6?'800V EOL':'RUNNING'
    if(el.firstElementChild.textContent!==status)el.firstElementChild.textContent=status
  }
}
const tour=[['zone',0],['zone',1],['st',0],['st',1],['st',2],['st',3],['st',4],['st',5],['st',6],['st',7],['zone',2],['zone',3],['zone',4],['zone',5],['zone',6],['zone',7]]
function animate(now){
  const dt=last?Math.min(.24,(now-last)/1000):0
  last=now
  if(inspection.active){inspection.draw(dt);requestAnimationFrame(animate);return}
  const s=state
  if(s.playing&&!dragging){
    if(s.reel)moveReel(s.reel.elapsed+dt*s.speed)
    else s.t+=dt*s.speed
  }
  if(s.trace&&s.playing&&s.t>=s.trace.end){s.playing=false;s.t=s.trace.end;refresh()}
  const priorMode=s.scenario
  syncClock()
  if(priorMode!==s.scenario)refresh()
  if(s.hubEnd!==null&&s.t>=s.hubEnd){
    s.t=s.hubEnd;s.hubEnd=null;s.playing=false;refresh()
  }
  if(s.tour&&s.campus>=0){
    if(s.playing)s.tourTime+=dt
    const i=Math.floor(s.tourTime/7)%PARK_TOUR.length
    if(s.tourIndex!==i){
      s.tourIndex=i
      const j=PARK_TOUR[i]
      area(j,0,1.7,true)
      notice(sectorCode(j)+'  ·  '+SECTORS[j].name,false,1600)
      refresh()
    }
  }else if(s.tour){
    if(s.playing)s.tourTime+=dt
    const i=Math.floor(s.tourTime/6)%tour.length
    if(s.tourIndex!==i){
      s.tourIndex=i
      const [kind,j]=tour[i]
      s.focus=kind==='st'
      if(s.focus){
        s.selected=j;s.chosen=true
        rig.station(j,s.selectedLine,false,1.53)
        notice(STATIONS[j].code+'  ·  '+STATIONS[j].name,false,1900)
      }else{
        s.zone=j;rig.zone(j,1.74)
        notice(ZONES[j],false,1700)
      }
      refresh()
    }
  }
  if(s.follow){
    const line=lineAt(s.t,s.stops,s.selectedLine)
    const i=s.followStart+line.cycle-s.followCycle
    if(i<8){
      if(s.selected!==i){s.selected=i;refresh()}
      rig.follow(STATIONS[i].x+line.travel*10,1.788,-LINES[s.selectedLine])
    }else{
      s.follow=false;rig.station(7,s.selectedLine)
      notice('本车已完成总装并下线');refresh()
    }
  }
  const transition=exp!==(s.explode?1:0)||levels.some(v=>v!==(s.split?1:0))
  if(s.chase)rig.chase(trackCar(),dt,dragging||!s.playing)
  if(s.followEquipment&&s.campus>0&&!s.trace&&!s.roof&&s.view==='3d'&&!rig.isMoving)rig.equipment(s,0)
  rig.update(dt,s.tour&&s.playing)
  if(!dirty&&!transition&&!s.playing&&!rig.isMoving&&lastPaint===s.t){
    requestAnimationFrame(animate)
    return
  }
  exp=clamp(exp+(s.explode?1:-1)*dt*1.34)
  levels=levels.map((n,i)=>clamp(n+(s.split?1:-1)*dt*(1+.112*i)))
  const transfer=s.trace?traceVisit(s.trace).sector===5:s.campus===5&&s.shopStep===4&&!s.roof
  world.update(s.t,{...s,transfer,selectedLine:transfer&&!s.trace?s.shopLane:s.selectedLine,explode:ease(exp),levels:levels.map(ease),roofOn:s.roof})
  if(s.layers){
    world.walls.visible=s.show[1]
    world.log.visible=world.rails.visible=s.show[2]
    world.arms.visible=s.show[3]
  }
  engine.draw(rig.camera,s.t,rig.orbit.target)
  const seeked=(!s.playing||dragging)&&lastPaint!==s.t
  dirty=false;lastPaint=s.t
  if(!s.clean)markers()
  if(now-lastUI>114||seeked){updateStats();lastUI=now}
  requestAnimationFrame(animate)
}
function openEntry(initial=false){
  const view=entryView(location.hash)
  const shop=shopLink(location.hash)
  closePop()
  // A direct studio link needs a home view underneath it. In-app inspection
  // keeps the current camera and simulation state for the return trip.
  if(!initial&&view==='studio'){inspection.open();return}
  if(inspection.active)inspection.close()
  if(state.reel)leaveReel(true)
  state.clean=false
  if(shop){
    state.shopLane=shop.lane
    area(shop.id,0,0)
    if(shop.step>=0)focusShop(shop.step,shop.lane,shop.plug??null,initial?0:.87,shop.part??null)
  }else if(view==='assembly'){
    setZone(0,initial?0:undefined)
    state.board=true
    state.inspect=''
  }else{
    state.aerialBoard=true
    area(0,0,initial?0:undefined)
  }
  refresh()
  if(view==='studio')inspection.open()
}
async function start(){
  build();size()
  const view=entryView(location.hash)
  if(view==='assembly'){
    document.title=$('title').querySelector('h1').textContent
    document.querySelector('#loader b').textContent='纯电总装车间'
    document.querySelector('#loader span').textContent='加载车间与设备模型…'
  }else if(view==='studio'){
    document.querySelector('#loader b').textContent='整车精检'
    document.querySelector('#loader span').textContent='加载整车与部件模型…'
  }
  const track=document.querySelector('.loadTrack i'),message=document.querySelector('#loader span')
  const assets=await readAssets((loaded,total)=>{
    track.style.animation='none'
    track.style.width=100*loaded/total+'%'
    message.textContent=loaded<total?'正在加载模型 '+loaded+' / '+total:'正在布置设备与产线…'
  })
  world=createLayout()
  showAerial=createAerialBoard(world.campus)
  showWorkshop=createWorkshopBoard(world.campus)
  rig=createRig($('plant'),manual)
  rig.orbit.addEventListener('change',()=>{dirty=true})
  engine=createRenderer($('plant'),world,assets)
  inspection=createInspection({renderer:engine.renderer,assets,rig,home:()=>returnTo('home'),invalidate:()=>{dirty=true;last=0}})
  interactions()
  openEntry(true)
  window.addEventListener('hashchange',()=>openEntry())
  animate(performance.now())
  $('loader').style.opacity=0
  setTimeout(()=>display('loader',false),430)
}
start().catch(e=>{
  console.error(e)
  document.querySelector('#loader span').textContent='场景加载失败，请用支持 WebGL 2 的 Chrome 或 Edge 打开。'+e.message
})
