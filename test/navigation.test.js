import {test} from 'node:test'
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import {entryView,backAction,locationTrail} from '../src/navigation.js'
import {SECTORS,sectorCode} from '../src/campusPlan.js'
import {STATIONS,ZONES} from '../src/simulation.js'
import {VISITS} from '../src/flow.js'

test('The default page and offline opening screen both start on the campus',()=>{
  for(const hash of ['', '#campus', '#unknown'])assert.equal(entryView(hash),'campus')
  assert.equal(entryView('#assembly'),'assembly')
  assert.equal(entryView('#studio'),'studio')
  for(const file of ['src/screen.html','index.html']){
    const markup=readFileSync(file,'utf8').split('<script>')[0]
    const heading=markup.match(/<h1 id="aerialHeading">([^<]+)<\/h1>/)[1]
    assert.ok(markup.includes('<title>'+heading+'</title>'))
    assert.match(markup,/<div id="loader">.*加载厂区与设备模型/)
    assert.doesNotMatch(markup,/<section id="campusBoard"[^>]*\bhidden\b/)
    assert.match(markup,/<section id="board"[^>]*\bhidden\b/)
    assert.match(markup,/<ol [^>]*id="locationTrail"><li><span aria-current="location">厂区鸟瞰<\/span>/)
    const link=markup.match(/<button id="siteToggle"[^>]*>进入总装/)[0]
    assert.doesNotMatch(link,/aria-(pressed|current)|class="[^"]*(?:on|accent)/)
  }
})

test('Escape leaves the campus home in place and backs out of nested views in order',()=>{
  assert.equal(backAction({campus:0}),null)
  assert.equal(backAction({campus:0,clean:true}),'clean')
  assert.equal(backAction({campus:2,trace:{}}),'endTrace')
  for(const campus of [-1,1,2,3,4,5,6,7,8,9])assert.equal(backAction({campus}),'bird')
  const station={campus:-1,focus:true,single:true}
  assert.equal(backAction({...station,explode:true}),'extra')
  assert.equal(backAction({...station,hub:true}),'wheel')
  assert.equal(backAction(station),'overview')
  assert.equal(backAction({campus:-1,zone:3}),'overview')
  assert.equal(backAction({campus:-1,lineView:true}),'overview')
  assert.equal(backAction({campus:-1,roof:true}),'overview')
})

const home={label:'厂区鸟瞰',to:'home'}
const assembly={label:'04 双线总装',to:'assembly'}
const lane={label:'B 线',to:'line'}

test('The home page and overviews never inherit a station from a prior selection',()=>{
  const saved={selected:5,selectedLine:1,chosen:true}
  assert.deepEqual(locationTrail({...saved,campus:0,roof:true}),[{label:home.label}])
  for(const [i,{name}] of SECTORS.entries()){
    if(i)assert.deepEqual(locationTrail({...saved,campus:i}),[home,{label:sectorCode(i)+' '+name}])
  }
  const hall={...saved,campus:-1}
  assert.deepEqual(locationTrail(hall),[home,{label:assembly.label}])
  assert.deepEqual(locationTrail({...hall,lineView:true}),[home,assembly,{label:'B 线'}])
  for(let zone=1;zone<ZONES.length;zone++){
    assert.deepEqual(locationTrail({...hall,zone}),[home,assembly,{label:ZONES[zone]}])
  }
  assert.equal(locationTrail({...hall,layers:true,split:true,roof:true}).at(-1).label,'四层展开')
})

test('Every station has a lane parent and only the current location has no link',()=>{
  for(const selectedLine of [0,1])for(const {i,code,name} of STATIONS){
    const state={campus:-1,focus:true,selectedLine,selected:i}
    const parents=[home,assembly,{label:selectedLine?'B 线':'A 线',to:'line'}]
    const label=code+' '+name
    assert.deepEqual(locationTrail(state),[...parents,{label}])
    for(const [mode,detail] of Object.entries({single:'单机',follow:'跟随工件',guide:'工艺说明'})){
      assert.deepEqual(locationTrail({...state,[mode]:true}),[...parents,{label,to:'station'},{label:detail}])
    }
  }
  const wheel={campus:-1,focus:true,selected:5,selectedLine:1,single:true}
  assert.deepEqual(locationTrail({...wheel,hub:true}),
    [home,assembly,lane,{label:'FN-60 四轮·车门回装',to:'station'},{label:'轮毂特写'}])
  assert.equal(locationTrail({...wheel,explode:true}).at(-1).label,'爆炸拆分')
})

test('A shift record belongs to the report on its own lane, even above a focused cell',()=>{
  const state={campus:-1,selectedLine:1,focus:true,selected:3}
  const report={label:'班次详情',to:'production'}
  assert.deepEqual(locationTrail({...state,inspect:'record',recordId:1794}),
    [home,assembly,lane,report,{label:'EV-001794'}])
  for(const [inspect,label] of Object.entries({production:report.label,oee:'设备效率',electric:'绝缘检测'})){
    assert.deepEqual(locationTrail({...state,inspect}),[home,assembly,lane,{label}])
  }
})

test('Torque paths distinguish the tool and keep axis zero and the fault axis addressable',()=>{
  const state={campus:-1,selectedLine:1,inspect:'torque'}
  for(const [torque,label,axis,name] of [['pack','电池合装扭矩',6,'#07'],['wheel','轮毂锁付扭矩',0,'左前 · 1'],['wheel','轮毂锁付扭矩',19,'右后 · 5']]){
    assert.deepEqual(locationTrail({...state,torque,axis}),[home,assembly,lane,{label,to:'torque'},{label:name}])
    assert.deepEqual(locationTrail({...state,torque,axis:null}),[home,assembly,lane,{label}])
  }
})

test('Only a close-up identifies a charging bay, and the proving ground distinguishes chase from gate',()=>{
  const carpark={label:'06 补能车场',to:'sector'}
  for(let n=0;n<40;n++){
    const state={campus:6,selectedPlug:n}
    assert.deepEqual(locationTrail(state),[home,{label:carpark.label}])
    const bay=(n<20?'A':'B')+' 排 · '+String(n+1).padStart(2,'0')+' 号枪'
    assert.deepEqual(locationTrail({...state,siteAngle:1}),[home,carpark,{label:bay}])
  }
  const track={campus:8,siteAngle:1}
  assert.equal(locationTrail(track).at(-1).label,'计时门')
  assert.equal(locationTrail({...track,chase:true}).at(-1).label,'T-01 跟车试驾')
  assert.equal(locationTrail({campus:2,roof:true,siteAngle:1}).at(-1).label,'厂房外观')
})

test('Trace steps link to their actual sector or assembly station, including the transfer bridge',()=>{
  for(const [index,visit] of VISITS.entries()){
    const campus=visit.sector??-1
    const path=locationTrail({campus,siteAngle:1,selectedLine:1,focus:campus<0,selected:visit.slot,trace:{index}})
    assert.deepEqual(path.at(-1),{label:'追溯 · '+visit.name})
    if(campus>0){
      assert.deepEqual(path.slice(0,-1),[home,{label:'0'+campus+' '+SECTORS[campus].name,to:'sector'}])
    }else{
      const {code,name}=STATIONS[visit.slot]
      assert.deepEqual(path.slice(0,-1),[home,assembly,lane,{label:code+' '+name,to:'station'}])
    }
  }
})
