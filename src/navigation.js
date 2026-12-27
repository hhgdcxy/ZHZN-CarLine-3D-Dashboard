import {SECTORS,HALLS,sectorCode} from './campusPlan.js'
import {WORKSHOPS,partLabel} from './workshopPlan.js'
import {STATIONS,ZONES} from './simulation.js'
import {traceVisit} from './trace.js'
import {LIMITS,axisName,labelVin} from './telemetry.js'

// The URL selects the opening view. The workshop is a drill-down from the campus.
export function entryView(hash){
  if(hash==='#assembly')return 'assembly'
  if(hash==='#studio')return 'studio'
  return 'campus'
}

export function backAction(s){
  if(s.clean)return 'clean'
  if(s.reel)return 'reel'
  if(s.trace)return 'endTrace'
  if(s.campus===0)return null
  if(s.campus>0&&s.shopPart!=null&&!s.roof)return 'shopStation'
  if(s.campus>0&&s.shopStep>=0)return 'shopOverview'
  if(s.campus>0)return 'bird'
  if(s.explode)return 'extra'
  if(s.hub)return 'wheel'
  if(s.single||s.focus||s.layers||s.roof||s.zone||s.lineView)return 'overview'
  return 'bird'
}

const readings={production:'班次详情',electric:'绝缘检测',oee:'设备效率'}
const sector=i=>sectorCode(i)+' '+SECTORS[i].name
const station=i=>STATIONS[i].code+' '+STATIONS[i].name

// Only parents have destinations. The last item is a location, never a switch.
export function locationTrail(s){
  const path=[]
  const add=(label,to)=>path.push({label,to})
  const finish=label=>{
    const current=label??path.pop().label
    return [...path,{label:current}]
  }
  add(SECTORS[0].name,'home')
  if(s.campus===0)return finish()
  if(s.campus>0){
    add(sector(s.campus),'sector')
    if(s.trace)return finish('追溯 · '+traceVisit(s.trace).name)
    if(s.chase)return finish('T-'+sectorCode(1+Math.max(0,s.shopStep??0))+' 跟车试驾')
    if(s.roof)return finish('厂房外观')
    if(!s.siteAngle)return finish()
    if(s.campus===6&&s.selectedPlug!=null){
      const n=s.selectedPlug
      return finish((n<20?'A':'B')+' 排 · '+sectorCode(n+1)+' 号枪')
    }
    const focus=WORKSHOPS[s.campus]?.steps[s.shopStep]
    if(focus){
      if(HALLS.includes(s.campus))add(s.shopLane?'B 线':'A 线','shopLine')
      if(s.shopPart!=null){
        add(focus.code+' '+focus.name,'shopStation')
        return finish(partLabel(s.campus,s.shopPart,s.shopStep))
      }
      return finish(focus.code+' '+focus.name)
    }
    return finish(s.campus===8?'计时门':'近景')
  }
  add(sector(4),'assembly')
  if(s.layers)return finish(s.split?'四层展开':'车间分层')
  const focused=s.focus||s.single||s.follow||s.hub
  if(!focused&&!s.lineView&&!s.inspect){
    return finish(s.roof?'屋架与照明':s.zone?ZONES[s.zone]:null)
  }
  add(s.selectedLine?'B 线':'A 线','line')
  if(s.inspect==='record'){
    add(readings.production,'production')
    return finish(labelVin(s.recordId))
  }
  if(s.inspect==='torque'){
    add(LIMITS[s.torque].name+'扭矩','torque')
    return finish(s.axis==null?null:axisName(s.torque,s.axis))
  }
  if(s.inspect)return finish(readings[s.inspect])
  if(!focused)return finish()
  add(station(s.selected),'station')
  if(s.trace)return finish('追溯 · '+traceVisit(s.trace).name)
  if(s.hub)return finish('轮毂特写')
  if(s.explode)return finish('爆炸拆分')
  if(s.guide)return finish('工艺说明')
  if(s.follow)return finish('跟随工件')
  return finish(s.single?'单机':null)
}

export function renderTrail(nav,path){
  const key=path.map(p=>p.label+'|'+(p.to||'')).join('/')
  if(nav.dataset.path===key)return
  nav.dataset.path=key
  nav.replaceChildren(...path.map(({label,to})=>{
    const item=document.createElement('li')
    const el=document.createElement(to?'button':'span')
    el.textContent=label
    if(to){
      el.type='button'
      el.dataset.destination=to
      el.title='返回'+label
    }else el.setAttribute('aria-current','location')
    item.append(el)
    return item
  }))
}
