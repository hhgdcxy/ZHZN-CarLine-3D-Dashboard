import {HALLS,SECTORS,sectorCode} from './campusPlan.js'
import {stamp} from './telemetry.js'
import {WORKSHOPS,partLabel} from './workshopPlan.js'
import {workshopData} from './workshopData.js'

const num=(n,unit)=>n+' '+unit
const $=id=>document.getElementById(id)
function set(el,value){
  const v=String(value)
  if(el.textContent!==v)el.textContent=v
}
function update(el,html){
  if(el.dataset.content===html)return
  el.dataset.content=html
  el.innerHTML=html
}
function selected(el,yes){
  el.classList.toggle('selected',yes)
  el.setAttribute('aria-pressed',String(yes))
}
function mount(root,id){
  const meta=WORKSHOPS[id],sec=SECTORS[id]
  const dual=HALLS.includes(id)
  root.dataset.room=id
  const tabs=dual?'<div class="miniTabs" aria-label="车间产线"><button data-shoplane="0">A 线</button><button data-shoplane="1">B 线</button></div>':'<span>点击定位</span>'
  root.innerHTML=`
    <div class="displayTitle"><h1 id="workshopHeading">${sec.name} · ${meta.title}看板</h1>
      <small>${sectorCode(id)} &nbsp; / &nbsp; ${sec.en} &nbsp; OPERATIONS</small></div>
    <div class="summaryKpis">${Array.from({length:4},()=>'<div><span></span><b></b> <small></small></div>').join('')}</div>
    <div class="column leftcol">
      <section class="panel wsMach">
        <header><h2>${meta.list}</h2>${tabs}</header>
        <div class="wsMachines">
          ${meta.steps.map((step,i)=>'<button data-equipment="'+i+'" title="定位到'+step.name+'"><code>'+step.code+'</code><span>'+step.name+'</span><b></b><i>›</i></button>').join('')}
        </div>
        <div class="wsState"><span id="wsState"></span><button data-equipment="-1">返回全景 ↗</button></div>
      </section>
      <section class="panel wsDiagram">
        <header><h2 id="wsMapTitle"></h2><span id="wsMapHint"></span></header>
        <div id="wsCells"></div>
      </section>
      <section class="panel wsText">
        <header><h2>${dual?'工艺说明':'运行说明'}</h2><span id="wsScope"></span></header>
        <p id="wsDetail"></p>
        <div class="wsJump">
          <button id="wsReel" data-act="reel" title="在当前分区播放关键动作，退出后恢复原时刻">▶ 工艺连播</button>
          <button id="wsDetailGo" data-equipment></button>
        </div>
      </section>
    </div>
    <div class="column rightcol">
      <section class="panel wsProfile">
        <header><h2 id="wsChartTitle"></h2><span id="wsChartHint"></span></header>
        <div class="wsBig"><strong id="wsNow"></strong> <b id="wsUnit"></b><span id="wsNowPhase"></span></div>
        <div class="wsPlot">
        <svg role="img" viewBox="0 0 282 76" preserveAspectRatio="none">
          <defs><linearGradient id="wsGradient" x2="0" y2="100%"><stop stop-color="#ffcb20" stop-opacity=".37"/><stop offset="1" stop-color="#ffcb20" stop-opacity=".005"/></linearGradient></defs>
          <path d="M5 8H277M5 39H277M5 70H277" stroke="#c1e8fb36" stroke-dasharray="3 5"/>
          <path id="wsShade" fill="url(#wsGradient)"/>
          <path id="wsStroke" fill="none" stroke="#ffcf34" stroke-width="2.1" stroke-linejoin="round"/>
          <path id="wsCursor" stroke="#ecffff" stroke-dasharray="3 3"/>
          <circle id="wsPoint" r="4" stroke="#182d32" stroke-width="1.2" fill="#f8ffff"/>
        </svg>
        <input id="wsScrub" type="range" min="0" step="any" title="拖动曲线定格动作，方向键微调">
        </div>
        <div class="wsLegend"><span></span><span>● 当前值</span><span></span></div>
      </section>
      <section class="panel wsReadings"><header><h2 id="wsTitle"></h2><span>仿真数据</span></header>
        <dl>${'<div><dt></dt><dd></dd></div>'.repeat(4)}</dl>
      </section>
      <section class="panel wsHistory"><header><h2 id="wsLogTitle"></h2><span id="wsTime"></span></header>
        <div id="wsRecords"></div>
      </section>
    </div>
    <div id="wsRibbon" role="group" aria-label="工艺时间轴">
      <div class="wsCaption"><b></b><span></span></div>
      <div id="wsSegments"></div>
      <button data-highlight>动作定格</button>
      <button data-restart title="按当前倍速重播本轮动作">↻ 重播</button>
    </div>`
}
function drawDiagram(id,[title,hint,cols,cells,action='']){
  set($('wsMapTitle'),title)
  set($('wsMapHint'),hint)
  const el=$('wsCells')
  const key=id+'-'+cols+'-'+cells.length+'-'+action
  if(el.dataset.layout!==key){
    el.dataset.layout=key
    el.style.setProperty('--grid',cols)
    el.classList.toggle('dense',cols>7)
    el.classList.toggle('stack',cols<4)
    el.innerHTML=cells.map((c,i)=>action?'<button data-'+action+'="'+(c[5]??i)+'"></button>':'<span></span>').join('')
  }
  cells.forEach(([label,fraction,tip,active,disabled],i)=>{
    const cell=el.children[i]
    set(cell,label)
    cell.title=tip||title+' '+label+' · '+Math.round(fraction*100)+'%'
    cell.className=(active?'target ':'')+(fraction>=1?'on':fraction>0?'mid':'')
    cell.style.setProperty('--filled',Math.round(fraction*100)+'%')
    if(action){
      cell.disabled=!!disabled
      if(disabled)cell.title+=' · 联锁期间尚未到达'
      cell.setAttribute('aria-label',action==='driver'?'查看第 '+(i+1)+' 轴套筒':(action==='weld'||action==='marker'?'定格 ':'查看 ')+tip)
      cell.setAttribute('aria-pressed',String(!!active))
    }
  })
}
function drawChart(data){
  const {chart:c,cycle}=data
  const elapsed=cycle?durationText(cycle.phase,cycle.duration):''
  set($('wsChartTitle'),c.title)
  set($('wsChartHint'),cycle?.held?'联锁 · 参考曲线':cycle?cycle.title:'近一小时')
  set($('wsNow'),c.level)
  set($('wsNowPhase'),elapsed)
  set($('wsUnit'),c.unit)
  const total=c.values.length-1
  const height=v=>(70-62*Math.min(1,Math.max(0,v/c.max))).toFixed(2)
  const points=c.values.map((v,i)=>(5+272*(c.positions?.[i]??i/total)).toFixed(2)+' '+height(v))
  const path='M'+points.join('L')
  const line=$('wsStroke')
  if(line.getAttribute('d')!==path){
    line.setAttribute('d',path)
    $('wsShade').setAttribute('d',path+'V70 H5 Z')
  }
  const x=5+272*c.cursor
  $('wsCursor').setAttribute('d','M'+x+' 2 V72')
  $('wsPoint').setAttribute('cx',x)
  $('wsPoint').setAttribute('cy',height(c.level))
  const legend=line.closest('section').querySelector('.wsLegend')
  set(legend.firstElementChild,c.labels[0])
  set(legend.children[1],cycle?'↔ 拖动定格':'● 当前值')
  set(legend.lastElementChild,c.labels[1])
  line.parentNode.setAttribute('aria-label',c.title+' · 当前 '+num(c.level,c.unit))
  const range=$('wsScrub')
  range.hidden=!cycle
  if(cycle){
    range.max=String(cycle.duration)
    range.value=String(cycle.phase)
    range.setAttribute('aria-label',c.title+' · 工艺时间定位')
    range.setAttribute('aria-valuetext',elapsed+' · '+cycle.current.label+' · '+num(c.level,c.unit))
  }
}
function durationText(x,length){
  if(length>=86400)return String(Math.floor(x/3600)).padStart(2,'0')+':'+String(Math.floor(x/60)%60).padStart(2,'0')
  return length>=600?(x/60).toFixed(1)+' min':x.toFixed(1)+' s'
}
function drawTimeline(s,data){
  const {cycle}=data
  const ribbon=$('wsRibbon'),list=$('wsRecords')
  ribbon.hidden=!cycle||s.roof
  const records=cycle?.previous??[]
  set($('wsTime'),stamp(s.t))
  set($('wsLogTitle'),cycle?'动作记录':'在充功率排行')
  if(!cycle){
    update(list,data.history.map(([k,v])=>'<div><b>'+k+'</b><span>'+v+'</span></div>').join(''))
    return
  }
  if(records.length){
    const key=records.map(r=>r.time.toFixed(5)+'-'+r.label).join('|')
    if(list.dataset.items!==key||!list.querySelector('button')){
      list.dataset.items=key
      delete list.dataset.content
      list.innerHTML=records.map(r=>'<button title="回到'+r.when+'" data-event="'+r.time+'"><time>'+r.when+'</time><span>'+data.scope+'</span><b>'+r.label+'</b></button>').join('')
    }else for(const b of list.querySelectorAll('button'))set(b.children[1],data.scope)
  }else update(list,'<p>正在等待本轮首个动作</p>')
  const reel=s.reel
  const {duration,phase,entries,current,held,from}=reel?{
    duration:reel.duration,phase:reel.elapsed,from:0,
    entries:reel.clips.map((c,index)=>({at:c.start,label:c.label,index,time:c.start,active:index===reel.index})),
    current:{index:reel.index},held:false
  }:cycle
  const segments=$('wsSegments')
  const signature=entries.map(e=>e.label+e.at).join('|')
  if(segments.dataset.steps!==signature){
    segments.dataset.steps=signature
    segments.innerHTML=entries.map((e,j)=>'<button data-phase="'+j+'" style="flex:'+Math.sqrt((entries[j+1]?.at??duration)-e.at)+'"><i></i>'+e.label+'</button>').join('')
  }
  const caption=ribbon.firstElementChild
  set(caption.firstElementChild,reel?'工艺连播 '+(reel.index+1)+' / '+reel.clips.length:cycle.title)
  set(caption.lastElementChild,held?'联锁暂停':durationText(phase,duration)+' / '+durationText(duration,duration))
  const restart=ribbon.lastElementChild
  const still=ribbon.querySelector('[data-highlight]')
  set(still,reel?'本段定格':'动作定格')
  still.disabled=!reel&&!Number.isFinite(cycle.highlight.time)
  still.title=reel?'暂停在当前片段中点':still.disabled?'联锁暂停，尚未到达该动作':'定位并暂停在 '+WORKSHOPS[s.campus].steps[cycle.highlight.step].name+' 的关键帧'
  restart.disabled=from<0||!Number.isFinite(from)
  restart.title=reel?'从第一段开始连播':restart.disabled?'本轮开始早于演示起点':'按当前倍速重播本轮动作'
  for(const e of entries){
    const btn=segments.children[e.index]
    btn.disabled=e.time<0||!Number.isFinite(e.time)
    btn.title=reel?'跳转至 '+e.label:e.time<0?'早于演示起点':!Number.isFinite(e.time)?'联锁暂停，尚未到达本阶段':'暂停在 '+stamp(e.time)+' · '+e.label
    btn.setAttribute('aria-current',e.active?'step':'false')
    const end=entries[e.index+1]?.at??duration
    btn.style.setProperty('--progress',Math.max(0,Math.min(100,100*(phase-e.at)/(end-e.at)))+'%')
    btn.classList.toggle('past',e.index<current.index)
  }
}
export function createWorkshopBoard(campus){
  const root=$('workshopBoard')
  return (s,stats)=>{
    const id=s.campus
    if(root.dataset.room!==String(id))mount(root,id)
    const data=workshopData(s,stats,campus)
    const kpis=root.querySelector('.summaryKpis')
    for(const [i,[label,n,u]] of data.metrics.entries()){
      const k=kpis.children[i]
      set(k.children[0],label);set(k.children[1],n);set(k.children[2],u)
    }
    for(const b of root.querySelectorAll('[data-shoplane]')){
      const yes=+b.dataset.shoplane===s.shopLane
      b.classList.toggle('on',yes)
      b.setAttribute('aria-pressed',String(yes))
    }
    const machines=root.querySelector('.wsMachines')
    for(const [i,label] of data.rows.entries()){
      const btn=machines.children[i]
      set(btn.querySelector('b'),label)
      selected(btn,s.shopStep===i&&!s.roof)
    }
    set($('wsState'),data.scope+' · '+data.headline)
    $('wsState').classList.toggle('waiting',!!data.cycle?.held)
    drawDiagram(id,data.map)
    set($('wsScope'),s.roof?'厂房外观':s.shopStep>=0?data.code:'区域全景')
    set($('wsDetail'),data.detail)
    const reel=$('wsReel')
    selected(reel,!!s.reel)
    set(reel,s.reel?'■ 结束连播':'▶ 工艺连播')
    const more=$('wsDetailGo')
    const key=s.shopStep<0||s.roof?data.index:(s.shopStep+1)%data.rows.length
    more.dataset.equipment=key
    set(more,(s.shopStep<0||s.roof?'查看':'下一站 · ')+WORKSHOPS[id].steps[key].name+' →')
    drawChart(data)
    set($('wsTitle'),data.facts[0])
    const dl=root.querySelector('dl')
    data.facts[1].forEach(([k,v],j)=>{
      set(dl.children[j].firstElementChild,k)
      set(dl.children[j].lastElementChild,v)
    })
    drawTimeline(s,data)
    return data
  }
}
export function workshopBar(s,data){
  const where=SECTORS[s.campus].name+(HALLS.includes(s.campus)?(s.shopLane?' · B 线':' · A 线'):'')
  const view=s.roof?'厂房外观':s.shopStep<0?'区域全景':data.step.name+(s.shopPart!=null?' · '+partLabel(s.campus,s.shopPart,s.shopStep):'')
  const action=data.summary??data.headline
  const hint=s.reel?'连播片段 · '+s.reel.clips[s.reel.index].label+' · Esc 返回':'点击设备定位 · 选择时间轴阶段暂停查看'
  return '<span>仿真时钟 <b>'+stamp(s.t)+'</b></span><span>'+where+' <b>'+view+'</b></span><span>当前 <b>'+action+'</b></span>'+
    '<span>'+hint+'</span>'
}
