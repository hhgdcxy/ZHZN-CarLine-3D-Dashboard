import {TAKT,span,clamp,pad,serial,readLine} from './simulation.js'
import {SHIFT,wallTime,stamp,lossTime,labelVin} from './telemetry.js'
import {SECTORS,HALLS,chargeConnected,deckSlot} from './campusPlan.js'
import {SLOT,handover,upstream,PAINT_LEVEL,TRANSFER,crossingDistance,crossingTimes} from './flow.js'
import {pressPose,pressCycle,weldPose,paintPass,E_POINTS} from './process.js'
import {inspection,rackMap,rackLabel,rackPose,shippingPose,fanPose,plantFeed,storagePose,STORAGE} from './equipment.js'
import {powerPose,powerUnit,powerCode,RUN_DOWN} from './powerline.js'
import {chargeStatus,stationPower,chargeKW} from './charging.js'
import {lapPoint,lapSpec,mod} from './routes.js'
import {pvPower} from './sitePanel.js'
import {mainStep,WORKSHOPS,partLabel,detailPhase,paintBands,weldSchedule,lapPhases} from './workshopPlan.js'

const pct=n=>Math.round(100*n)+'%'
const mm=n=>Math.round(n*1000)
const stepAt=s=>s.shopStep>=0?s.shopStep:mainStep(s.campus)
const gunAt=s=>s.selectedPlug??(s.shopStep===1?20:0)
const baseSteps={
  1:[[0,'定位'],[1.14,'下行'],[4.005,'保压'],[5.355,'开模'],[8.76,'送料'],[14.28,'复核']],
  2:[[0,'进站'],[5,'夹紧'],[11.87,'逐点通电'],[53.13,'退枪'],[59,'松夹'],[62,'转序']],
  3:[[0,'定位'],[6.622,'吹扫'],[20.017,'喷涂'],[48.517,'流平'],[56.098,'待序'],[62,'转序']],
  5:[[0,'定位'],[7,'举升'],[26,'送入连廊'],[50,'空载回程'],[62,'接车']],
  7:[[0,'轮挡'],[2,'扫描'],[27,'清单'],[31,'返回'],[40,'待命']],
  9:[[0,'夜间充电'],[21600,'晨间待机'],[28800,'上午放电'],[39600,'午间待机'],[61200,'晚峰放电'],[72000,'夜间待机']],
  10:[[0,'夹紧'],[4,'取件'],[7,'移载'],[18,'装配'],[30,'锁付'],[43,'回程'],[62,'移送']]
}
function stageNames(id,step,lane){
  if(id===5&&step===7)return lane?
    [[0,'进车'],[29,'转向降层'],[38,'驶入下层'],[crossingTimes[1],'下穿'],[74,'交接']]:
    [[0,'驶入上层'],[crossingTimes[0],'上跨'],[29,'转向'],[38,'移出'],[74,'交接']]
  if(id===5&&step<2)return [[0,'对位'],[1,'伸叉'],[9,'取车'],[14,'收叉'],[22,'移库'],[52,'入架'],[60,'落位'],[65,'收回']]
  if(id===5&&step===2)return [[0,'等待排序'],[25,'队列前移'],[45,'定位'],[62,'移交出库']]
  if(id===5&&step===4)return [[0,'进入连廊'],[TAKT/2,'通过中点']]
  if(id===5&&step===5)return [[0,'接车'],[1,'带载下降'],[20,'定位'],[24,'送入辊床'],[46,'空载回升'],[56,'等待来车']]
  if(id===5&&step===6)return [[0,'驶入'],[4,'转台复位'],[14,'对接'],[29,'车身转向'],[38,'移出滑橇'],[53,'空台待机']]
  if(id===3&&step===2)return [[0,'定位'],[6,'正扫'],[32,'换向'],[36,'复扫'],[58,'检查完成'],[62,'转序']]
  if(id===10||id===11){
    if(step===0)return [[0,'夹紧'],[5,'正扫'],[27,'换向'],[31,'复扫'],[55,'退出'],[62,'转序']]
    if(step===4)return [[0,'定位'],[10,'下降'],[26,id===11?'空载试转':'导通检测'],[42,'完成'],[43,'上升'],[62,'转序']]
    return step===3?baseSteps[10]:baseSteps[10].map(([t,label])=>[t,t===30?'落位保持':label])
  }
  return baseSteps[id]
}
export function workshopCycle(s,stats,campus){
  const id=s.campus,i=stepAt(s),lane=s.shopLane,line=stats.lines[lane]
  let duration=TAKT,phase=line.phase,stages=stageNames(id,i,lane)
  // Only an explicit keyframe request changes both the clock and the viewpoint.
  const highlight={step:i,at:detailPhase(id,i,s.shopPart),plug:null}
  if(id===5&&i===0&&s.shopPart!=null){
    const rack=rackPose(line)
    if(s.shopPart===rack.to)highlight.at=65
    if(s.shopPart===rack.from)highlight.at=9
  }
  if(id===5&&i===7)highlight.at=crossingTimes[lane]
  let toWallPoint=q=>wallTime(line.cycle*TAKT-SHIFT.bias[lane]+q,s.stops,lane)
  let title='本轮工艺'
  const start=p=>{
    const origin=s.t-p
    return q=>origin+q
  }
  if(id===1){
    phase=pressPose(s.t,lane).phase;duration=pressCycle
    toWallPoint=start(phase);title='单次冲压'
  }else if(id===7){
    duration=42;phase=shippingPose(s.t,i).phase
    toWallPoint=start(phase);title='装载核验'
  }else if(id===8){
    const car=campus.testCars[i]
    const {straight,period}=lapSpec(car.lane)
    highlight.at=period/4 // apex of the east bend
    duration=period
    phase=lapPoint(s.t+car.offset,car.lane).within
    stages=[[0,'计时线'],[straight/2,'东弯道'],[(period-straight)/2,'北直道'],[(period+straight)/2,'西弯道'],[period-straight/2,'南直道']]
    toWallPoint=start(phase);title='单圈测试'
  }else if(id===6){
    const n=gunAt(s)
    if(!chargeConnected(n)||s.shopStep===2)return null
    const power=stationPower(s.t,n)
    highlight.plug=n
    highlight.at=(power.to70+power.total)/2
    duration=power.total+193;phase=power.age
    stages=[[0,'恒功率充电'],[power.to70,'降功率充电'],[power.total,'达到目标']]
    toWallPoint=start(phase);title=pad(n+1)+' 号枪'
  }else if(id===9&&s.shopStep>=0&&i<2){
    duration=36*Math.PI
    highlight.at=duration/4
    phase=mod(s.t+i*25.2,duration)
    stages=[[0,'升速'],[duration/4,'高位回落'],[duration/2,'降速'],[duration*.75,'低位回升']]
    toWallPoint=start(phase);title='变频周期'
  }else if(id===9){
    if(s.shopStep<0)highlight.step=3
    highlight.at=highlight.step===2?9*3600:12*3600
    duration=86400;phase=mod(s.t+SHIFT.history+SHIFT.startHour*3600,duration)
    toWallPoint=start(phase);title='昼夜仿真'
  }
  if(duration-phase<1e-7)phase=0
  const boundary=stages.find(([at])=>Math.abs(phase-at)<1e-6)
  if(boundary)phase=boundary[0]
  // A cyclic device may already be mid-run at screen start. An otherwise
  // unreachable control goes to the next occurrence; history stays strictly past.
  const when=q=>{
    const t=toWallPoint(q)
    return t<0&&!HALLS.includes(id)?t+duration:t
  }
  const entries=stages.map(([at,label],index)=>({at,label,index,time:when(at),
    active:phase>=at&&phase<(stages[index+1]?.[0]??duration)}))
  const current=entries.find(e=>e.active)??entries[0]
  const occurrence=q=>{const time=when(q);return time<0?toWallPoint(q+duration):time}
  highlight.time=occurrence(highlight.at)
  const held=id!==1&&HALLS.includes(id)&&!!line.hold
  const previous=[]
  for(let cycle=0;previous.length<4&&cycle<2;cycle++){
    for(let j=entries.length-1;j>=0&&previous.length<4;j--){
      const e=entries[j],time=toWallPoint(e.at-duration*cycle)
      if(time>s.t+1e-5||!Number.isFinite(time)||time<0)continue
      previous.push({time,label:e.label,when:stamp(time),stage:e.index})
    }
  }
  // A drag must stay on this unit, even when the trace starts midway
  // through the B line or the operator has left an A-line hold unresolved.
  const linked=HALLS.includes(id)&&id!==1
  const seek=q=>{
    const point=clamp(q,0,duration-.001)
    if(!linked)return occurrence(point)
    const t=toWallPoint(point)
    if(!Number.isFinite(t))return s.stops.find(h=>h.end==null)?.start??s.t
    return Math.max(0,t)
  }
  return {duration,phase,entries,current,held,previous,title,highlight,from:when(0),at:occurrence,seek}
}

// A click on a diagram is a request to show a physical event. Resolve the
// actual line clock, not an interpolated chart pixel or an unrelated station.
export function markerTarget(s,stats,campus,n){
  const id=s.campus
  const shopStep=id===1?n+1:id===3?1:stepAt(s)
  const shopPart=id===1||id===8?null:n
  const cycle=workshopCycle({...s,shopStep,shopPart},stats,campus)
  const time=id===8?cycle.at(lapPhases[campus.testCars[shopStep].lane][n]):cycle.highlight.time
  return {shopStep,shopPart,time}
}

function chart(title,unit,fn,range,now,max,labels,actual){
  // Keep the final sample inside the observed cycle. A sample at exactly
  // TAKT belongs to the next body, which would reset the coverage to zero.
  const count=range===86400?96:80
  const values=Array.from({length:count+1},(_,i)=>fn(i===count&&range===TAKT?range-1e-6:i*range/count))
  return {title,unit,values,level:actual??fn(now),cursor:now/range,max,labels:labels||['0 s',range.toFixed(range%1?1:0)+' s']}
}
// One vertical edge for each completed squeeze, including simultaneous guns.
const weldCharts=WORKSHOPS[2].steps.map((_,i)=>{
  const max=E_POINTS*4,values=[0],positions=[0]
  const end=weldSchedule[i].map(p=>p.finished).sort((a,b)=>a-b)
  end.forEach((v,n)=>{positions.push(v/TAKT,v/TAKT);values.push(n,n+1)})
  positions.push(1);values.push(max)
  return {title:'单元累计焊次',unit:'次',max,positions,values,labels:['0 s',TAKT+' s']}
})
function weldCell(p,id,held){
  const tools=[]
  for(const side of [-1,1])for(const hand of [-1,1]){
    const k=weldPose(p,id,hand,side)
    tools.push({...k,fire:!held&&k.fire})
  }
  return {tools,count:tools.reduce((s,k)=>s+k.count,0),live:tools.filter(k=>k.fire).length}
}
function production(s,stats,campus,cycle){
  const id=s.campus,l=s.shopLane,line=stats.lines[l]
  const {phase:t,p,hold}=line
  const work=campus.process.status(s.t,line)
  const i=stepAt(s),lane=l?'B 线':'A 线',step=WORKSHOPS[id].steps[i]
  const result={headline:cycle.held?'联锁等待':cycle.current.label,scope:lane+' · '+step.code,source:lane+'设备'}
  if(id===1){
    const k=work.press,closed=mm(k.lift),u=k.phase
    const move=k.travel>0&&k.travel<1
    return {...result,headline:k.name,
      metrics:[['滑块开度',closed,'mm'],['同步压机',3,'台'],['单线冲次',60/pressCycle,'次/分'],['送料行程',Math.round(k.travel*100),'%']],
      rows:[k.blade>0?'剪切中':move?'送卷':'待切',k.name,k.name,k.name,move?'移送中':'辊道待命'],
      map:['模具闭合行程','选压机定格',3,['拉延下行','闭模保压','同步送料'].map((stage,n)=>{
        const label=WORKSHOPS[1].steps[n+1].code
        return [label,k.closure,label+' · '+stage,s.shopStep===n+1]
      }),'marker'],
      facts:['联动参数',[['当前动作',k.name],['剪刃下移',mm(.062*k.blade)+' mm'],['滑块基准高度',mm(k.slide)+' mm'],['送料联锁',k.closure>0?'闭锁':move?'允许送料':'等待移送']]],
      chart:chart(i===0?'剪刃行程':'滑块开度','mm',q=>{const k=pressPose(q);return mm(i===0?.062*k.blade:k.lift)},pressCycle,u,i===0?62:2100)}
  }
  if(id===2){
    const cells=[0,1,2].map(j=>weldCell(p,j,hold))
    const current=cells[i],count=E_POINTS*4
    const label=serial(line,SLOT.weld+1+i,l)
    return {...result,headline:work.weld,
      metrics:[['本线通电次数',work.points,'/ '+work.possible],['正在通电',work.firing,'把'],['本线机械臂',12,'台'],['单元焊次',current.count,'/ '+count]],
      rows:cells.map(c=>hold?'联锁':c.live?c.live+' 把通电':c.count+' / '+count),
      map:['焊钳进度',step.code+' · 选点定格',7,current.tools.flatMap((k,index)=>Array.from({length:E_POINTS},(_,a)=>{
        const n=index*E_POINTS+a
        const available=Number.isFinite(cycle.at(weldSchedule[i][n].phase))
        return [String(a+1),k.count>a?1:k.point===a&&k.fire?.5:0,'焊钳 '+(index+1)+' · 第 '+(a+1)+' 点',s.shopPart===n,!available]
      })),'weld'],
      facts:['焊接工件',[['当前车号',label],['夹紧焊钳',current.tools.filter(k=>k.opening<.0001).length+' / 4'],['本单元通电',current.live+' 把'],['焊点位置','左右门槛翻边']]],
      chart:{...weldCharts[i],level:current.count,cursor:t/TAKT}}
  }
  if(id===3){
    const k=paintPass(p),verify=inspection(line)
    const nozzleCount=campus.process.booths.filter(b=>b.lane===l).length*10
    const scan=hold?'联锁等待':verify.scanning?t<32?'正向扫描':'反向复扫':t<6?'定位':t<36?'换向':t<62?'检查完成':'移送中'
    return {...result,headline:i===2?scan:hold?'联锁等待':i===0&&k.spraying?'表面处理':work.coating,
      metrics:[['色漆覆盖',+(k.coverage*100).toFixed(1),'%'],['工作喷头',!hold&&k.spraying?nozzleCount:0,'个'],['光检往返',Math.round(50*(verify.forward+verify.back)),'%'],['喷涂工位',2,'座']],
      rows:[hold?'联锁等待':k.spraying?'预处理':t>=62?'移送中':k.label,work.coating,scan],
      map:['色漆覆盖分段','车尾 → 车头 · 选段定格',12,paintBands.map(({at,x},j)=>[
        String(j+1),clamp(k.coverage*12-j),partLabel(id,j)+' · '+mm(x)+' mm',s.shopPart===j,!Number.isFinite(cycle.at(at))
      ]),'marker'],
      facts:[s.shopPart!=null?partLabel(id,s.shopPart):'工件参数',[['当前车号',serial(line,SLOT.paint+1+i,l)],['色漆横梁',mm(k.x)+' mm'],
        s.shopPart!=null?['距选段中心',mm(Math.abs(k.x-paintBands[s.shopPart].x))+' mm']:['检查架位置',mm(verify.at)+' mm'],
        ['工件状态',t>=62?'车身移送':'工位锁定']]],
      chart:i===2?chart('光检扫描进度','%',q=>{const m=inspection(readLine(q));return Math.round(50*(m.forward+m.back))},TAKT,t,100):
        chart('色漆覆盖曲线','%',q=>+(paintPass(readLine(q).p).coverage*100).toFixed(1),TAKT,t,100)}
  }
  if(id===5){
    const r=rackPose(line),map=rackMap(line)
    const stock=map.filter(Boolean).length
    const bridgeLength=TRANSFER.to-TRANSFER.from
    const queueTravel=q=>3*span(q,25,45)+7*span(q,62,TAKT)
    const k=handover(line),u=upstream(line)
    const queue=hold?'联锁':t>=62?'移交出库':t>=25&&t<45?'队列前移':'排序待命'
    const incoming=hold?'联锁':t<1?'接车':t<20?'带载下降':t<24?'定位':t<45?'送入辊床':t<46?'离台':t<56?'空载回升':'等待来车'
    const turn=hold?'联锁':t<4?'进车':t<14?'空台复位':t<29?'对接':t<37?'转向中':t<53?'出车':l&&t<69?'回升':'待机'
    const crossing=hold?'联锁':crossingDistance(line)<2.4?(l?'下穿中':'上跨中'):t<crossingTimes[l]?'驶入':'已通过'
    return {...result,headline:hold?'联锁等待':i<2?r.action:i===2?queue:i===3?k.outlet:i===5?incoming:i===6?turn:i===7?crossing:'高架输送',
      metrics:[['在架车身',stock,'/ 36'],['移库在途',+r.loaded,'台'],['堆垛台高度',+r.height.toFixed(2),'m'],['出口台高度',+k.sendZ.toFixed(2),'m']],
      rows:[stock+' / 36',r.action,queue,work.outlet,hold?'等待':Math.round((k.bridgeX-TRANSFER.from)*100/bridgeLength)+'%',incoming,turn,crossing],
      map:['三层库位图','点选库位 · 上至下 3/2/1',12,Array.from({length:36},(_,j)=>{
        const n=j%12*3+2-Math.floor(j/12)
        return [String(Math.floor(n/3)+1),map[n]?1:0,rackLabel(n)+(map[n]?' · 已占用':' · 空位'),s.shopPart===n,false,n]
      }),'rack'],
      facts:s.shopPart!=null?['库位详情',[['当前库位',rackLabel(s.shopPart)],['占用状态',map[s.shopPart]?'车身在架':'空位'],['当前任务',s.shopPart===r.from?'取车位':s.shopPart===r.to?'入架位':'无移库任务'],['所在巷道',lane+' · SRM']]]:
        i===7?['交叉输送',[['当前车号',serial(line,SLOT.paintBridge+2,l)],['输送路径',l?'B 线 · 下层':'A 线 · 上层'],['滑橇标高',u.paint[2][2].toFixed(3)+' m'],['两层标高差',(PAINT_LEVEL-TRANSFER.top).toFixed(3)+' m']]]:
        i>=5?['接车参数',[['跟踪车号',serial(line,i===5?SLOT.buffer:SLOT.paintBridge+2,l)],['转台标高',u.elbowZ.toFixed(3)+' m'],['转台角度',Math.round(-u.turnIn*180/Math.PI)+'°'],['入口台高度',u.bufferZ.toFixed(3)+' m']]]:
        i===4?['连廊输送',[['当前车号',serial(line,SLOT.bridge,l)],['行进距离',(k.bridgeX-TRANSFER.from).toFixed(3)+' m'],['剩余距离',(TRANSFER.to-k.bridgeX).toFixed(3)+' m'],['滑橇标高',TRANSFER.top.toFixed(3)+' m']]]:
        i===3?['出库升降',[['当前车号',serial(line,SLOT.outbound,l)],['升降台高度',k.sendZ.toFixed(2)+' m'],['车身底高',k.bodyOutZ.toFixed(2)+' m'],['送出行程',(k.sendX-TRANSFER.send).toFixed(2)+' m']]]:
        i===2?['排序辊床',[['中段车号',serial(line,SLOT.buffer+4,l)],['前移距离',queueTravel(t).toFixed(2)+' m'],['剩余距离',(10-queueTravel(t)).toFixed(2)+' m'],['步距','10.00 m']]]:
        ['移库任务',[['起始货位',rackLabel(r.from)],['目标货位',rackLabel(r.to)],['伸叉距离',mm(r.fork*3.282)+' mm'],['当前承载',r.loaded?'载车':'空叉']]],
      chart:i===7?chart('距交叉口平距','m',q=>+crossingDistance({...line,phase:q}).toFixed(2),TAKT,t,32):
        i===6?chart('转台角度','°',q=>Math.round(-upstream({...line,phase:q}).turnIn*180/Math.PI),TAKT,t,90):
        i===5?chart('接车平台高度','m',q=>+upstream({...line,phase:q}).bufferZ.toFixed(3),TAKT,t,l?TRANSFER.top:PAINT_LEVEL):
        i===4?chart('连廊移送行程','m',q=>+(handover(readLine(q)).bridgeX-TRANSFER.from).toFixed(3),TAKT,t,bridgeLength):
        i===2?chart('排序辊床行程','m',q=>+queueTravel(q).toFixed(2),TAKT,t,10):
        i<2?chart('堆垛机平台高度','m',q=>+rackPose({...line,phase:q}).height.toFixed(2),TAKT,t,5):
        chart('出口升降高度','m',q=>+handover(readLine(q)).sendZ.toFixed(2),TAKT,t,7)}
  }
  const k=powerPose(line,id),drive=id===11
  const pctLift=pct(k.depth)
  const test=k.engaged?drive?k.rpm.toFixed(1)+' rpm':'检测中':t>=42?'完成':t<10?'等待':'接合中'
  const tips=drive?['转子试转',+k.rpm.toFixed(1),'rpm']:['箱内模组',k.done?8:0,'/ 8']
  const progress=k.progress,turns=(k.turn/(2*Math.PI)).toFixed(2)
  const pattern=Array.from({length:k.limit},(_,j)=>[pad(j+1),progress,'第 '+(j+1)+' 轴 · '+turns+' 圈 · 拧入 '+((RUN_DOWN-k.headGap)*1000).toFixed(2)+' mm',s.shopPart===j])
  const caseStep=i===1&&!drive
  const scan=i===0
  const parameters=scan?[['扫描位置',mm(k.scanX)+' mm'],['夹紧行程',mm(.295*k.clamp)+' mm'],['扫描状态',hold?'联锁等待':k.scanActive?'扫描中':'待命']]:
    i===4?[[drive?'联轴器底高':'探针端高',mm(k.testZ+(drive?.971:.394))+' mm'],['下降行程',mm(2.65-k.testZ)+' mm'],
      drive?['试转转速',k.rpm.toFixed(1)+' rpm']:['检测触头',hold?'联锁等待':k.engaged?'导通检测':'待命']]:
      i===3?[['累计旋转',turns+' 圈'],['拧入行程',((RUN_DOWN-k.headGap)*1000).toFixed(2)+' mm'],['锁付转速',k.driverRPM.toFixed(1)+' rpm']]:
      [['移载偏距',mm(k.toolY)+' mm'],['工具基准高',mm(k.toolZ)+' mm'],['部件基准高',mm(k.partZ)+' mm']]
  return {...result,
    metrics:[['装配行程',Math.round(k.depth*100),'%'],tips,['锁付完成',k.ready?k.limit:0,'/ '+k.limit],['线体节拍',TAKT,'s']],
    rows:hold?Array(5).fill('联锁等待'):[k.scanActive?'扫描中':k.clamp===1?'已夹紧':t>=62?'转序中':'定位中',pctLift,pctLift,Math.round(progress*100)+'%',test],
    map:caseStep?['模组入箱','点选模组 · 2 排 × 4 组',4,Array.from({length:8},(_,j)=>
      ['M'+pad(j+1),k.depth,partLabel(id,j,i)+' · 吸盘下放',s.shopPart===j,!Number.isFinite(cycle.highlight.time)]),'marker']:
      [drive?'端盖八轴':'箱盖十轴',(s.shopPart==null?'点轴号查看':pad(s.shopPart+1)+' 轴特写')+' · '+(k.ready?'已锁付':pct(progress)),drive?4:5,pattern,'driver'],
    facts:[s.shopPart!=null?partLabel(id,s.shopPart,i)+(i===3?'锁付':''):i===4?'终检参数':scan?'定位参数':'装配参数',[['配套车号',labelVin(powerUnit(line,i))],...parameters]],
    chart:i===4&&drive?chart('空载试转速度','rpm',q=>+powerPose(readLine(q),id).rpm.toFixed(1),TAKT,t,30,null,+k.rpm.toFixed(1)):
      i===3?chart('套筒转速','rpm',q=>+powerPose(readLine(q),id).driverRPM.toFixed(1),TAKT,t,42,null,+k.driverRPM.toFixed(1)):
      scan?chart('扫描行程','mm',q=>mm(powerPose(readLine(q),id).scanX+1.52),TAKT,t,3040):
      chart(i===4?'探针下降行程':'吊具下降行程','mm',q=>{const m=powerPose(readLine(q),id);return mm(2.65-(i===4?m.testZ:m.toolZ))},TAKT,t,1610)}
}

function ancillary(s,stats,campus,cycle){
  const id=s.campus,i=stepAt(s),t=s.t
  const {connected,demand,solar,active,soc,pvPeak}=stats
  const {capacity,loaded,queued,spaces,charge}=campus.occupancy
  const step=WORKSHOPS[id].steps[i]
  const common={scope:step.code,source:step.name}
  if(id===6){
    const n=gunAt(s),plug=connected.find(p=>p.n===n),status=chargeStatus(plug)
    const group=connected.filter(p=>(p.n<20)===(n<20))
    const yard=i===2
    const map=Array.from({length:40},(_,a)=>{
      const p=connected.find(c=>c.n===a)
      return [pad(a+1),p?p.power?1:.5:0,pad(a+1)+' 号 · '+chargeStatus(p).label+(p?' · '+p.pct.toFixed(1)+'%':''),!yard&&a===n]
    })
    const lineLoad=q=>Math.round(connected.reduce((sum,p)=>sum+stationPower(q,p.n).power,0))
    return {...common,scope:yard?'待发区':pad(n+1)+' 号枪',headline:yard?'待发库存':status.label,
      metrics:[['接枪车辆',charge,'/ 40'],['正在充电',active,'台'],['实时负荷',Math.round(demand),'kW'],['平均电量',+soc.toFixed(1),'%']],
      rows:[0,1].map(row=>connected.filter(c=>Math.floor(c.n/20)===row&&c.power>0).length+' 枪工作').concat(queued+' / '+spaces),
      map:['充电枪位图','绿 充电 · 黄 已达标',10,map,'socket'],
      facts:yard?['待发库存',[['已停车辆',queued+' 台'],['空余车位',spaces-queued+' 个'],['车位使用率',pct(queued/spaces)],['已装载',loaded+' 台']]]:
        [pad(n+1)+' 号枪 · '+status.label,[['车辆电量',plug?plug.pct.toFixed(1)+'%':'—'],['本轮已充',plug?plug.energy.toFixed(1)+' kWh':'—'],
          ['预计剩余',plug?lossTime(Math.ceil(plug.remaining)):'—'],['本排接枪',group.length+' / 20']]],
      chart:!yard&&plug?chart('单枪功率','kW',q=>+stationPower(t-plug.age+Math.min(q,plug.total+192.99),n).power.toFixed(1),cycle.duration,cycle.phase,plug.fullRate,['接枪',(cycle.duration/60).toFixed(1)+' min']):
        chart('车场合计负荷','kW',q=>lineLoad(t-3600+q),3600,3600,Math.max(1,connected.reduce((a,c)=>a+c.fullRate,0)),['1 h 前','当前']),
      summary:yard?'车位使用率 '+pct(queued/spaces):status.label+' · '+chargeKW(plug),
      history:cycle?null:connected.slice().sort((a,b)=>b.power-a.power).slice(0,4).map(p=>[pad(p.n+1)+' 号枪',chargeKW(p)])}
  }
  if(id===7){
    const k=shippingPose(t,i),deck=campus.carriers[i]
    const map=Array.from({length:6},(_,j)=>{
      const {column,occupied,upper}=deckSlot(i,j)
      return [(upper?'上':'下')+(column+1),!occupied?0:column<k.checked?1:.5,
        partLabel(id,j)+' · '+(occupied?'已装载':'空位'),s.shopPart===j]
    })
    const done=map.filter(c=>c[1]===1).length
    return {...common,headline:k.state,
      metrics:[['已装车',loaded,'/ '+capacity],['剩余运力',capacity-loaded,'台'],['待发车',queued,'台'],['本车核验',done,'/ '+deck.loaded]],
      rows:campus.carriers.map((c,j)=>c.loaded+'/6 · '+(shippingPose(t,j).scanning?'扫描':'停靠')),
      map:['双层装载位','点选车位 · 绿 已核',3,map,'marker'],
      facts:[s.shopPart==null?'扫描架位置':partLabel(id,s.shopPart),[s.shopPart==null?['当前动作',k.state]:
        ['装载状态',deckSlot(i,s.shopPart).occupied?'已装载':'空位'],['纵向行程',(k.along+7.8).toFixed(2)+' m'],['已扫车位',k.checked*2+' / 6'],['空余位置',6-deck.loaded+' 个']]],
      chart:chart('核验行程','m',q=>+(shippingPose(q,0).along+7.8).toFixed(2),42,k.phase,15.6)}
  }
  if(id===8){
    const poses=campus.testCars.map(c=>lapPoint(t+c.offset,c.lane))
    const p=poses[i],lane=campus.testCars[i].lane
    const speed=k=>+(3.6*k.speed).toFixed(1)
    const distance=p.distance
    const fraction=+(20*distance/p.length).toFixed(7)
    const n=clamp(Math.ceil(fraction)-1,0,19)
    return {...common,headline:p.sector,
      metrics:[['瞬时车速',speed(p),'km/h'],['完整圈次',p.lap,'圈'],['本圈用时',+p.within.toFixed(1),'s'],['转向角',+(p.steer*180/Math.PI).toFixed(1),'°']],
      rows:poses.map(k=>speed(k)+' km/h'),
      map:['单圈里程',distance.toFixed(0)+' / '+p.length.toFixed(0)+' m',10,lapPhases[lane].map((_,j)=>[
        String((j+1)*5),clamp(fraction-j),'里程 '+(j+1)*5+'% · '+(p.length*(j+1)/20).toFixed(1)+' m',j===n
      ]),'marker'],
      facts:['试车记录',[['当前区段',p.sector],['运行里程',(p.odometer/1000).toFixed(3)+' km'],['单圈用时',p.period.toFixed(2)+' s'],['距计时线',(p.length-distance).toFixed(1)+' m']]],
      chart:chart('单圈速度','km/h',q=>speed(lapPoint(q,lane)),p.period,p.within,60)}
  }
  const feed=plantFeed(t,demand,solar)
  const fan=[0,1].map(j=>fanPose(t,j).rpm.toFixed(1)+' rpm')
  const {storage:ess}=feed
  const base={...common,headline:feed.mode,
    metrics:[['光伏出力',Math.round(solar),'kW'],['补能负荷',Math.round(demand),'kW'],[feed.mode,Math.round(Math.abs(feed.balance)),'kW'],['储能电量',+(ess.soc*100).toFixed(1),'%']],
    rows:[...fan,ess.status+' '+pct(ess.soc),feed.mode],
    map:['光伏供车占比','仅计直流补能',10,Array.from({length:10},(_,j)=>[String((j+1)*10),clamp(feed.solarShare*10-j)])]}
  if(i===2){
    return {...base,headline:'储能'+ess.status,
      map:['八舱剩余电量','选舱查看 · 均衡调度',4,campus.containers.map((_,j)=>['E'+pad(j+1),ess.soc,
        partLabel(id,j)+' · '+(ess.energy/STORAGE.units).toFixed(1)+' kWh',s.shopPart===j]),'container'],
      facts:s.shopPart==null?['储能调度',[['当前电量',ess.energy.toFixed(1)+' kWh'],['额定容量',STORAGE.capacity+' kWh'],['交流侧功率',Math.abs(ess.power).toFixed(1)+' kW'],['每舱容量',STORAGE.capacity/STORAGE.units+' kWh']]]:
        [partLabel(id,s.shopPart),[['单舱电量',(ess.energy/STORAGE.units).toFixed(1)+' kWh'],['单舱容量',STORAGE.capacity/STORAGE.units+' kWh'],
          [ess.power?'交流侧'+ess.status:'交流侧功率',(Math.abs(ess.power)/STORAGE.units).toFixed(1)+' kW'],['散热风机',ess.power?'4 台运行':'待机']]],
      chart:chart('储能荷电状态','%',q=>+(100*storagePose(t-cycle.phase+q).soc).toFixed(2),86400,cycle.phase,100,['00:00','24:00'])}
  }
  if(s.shopStep>=0&&i<2){
    const rotor=fanPose(t,i)
    return {...base,headline:cycle.current.label,
      facts:['风机参数',[['当前转速',fan[i]],['叶轮角度',mod(rotor.angle*180/Math.PI,360).toFixed(1)+'°'],['叶片数','8 片'],['调速周期',cycle.duration.toFixed(1)+' s']]],
      chart:chart('轴流风机转速','rpm',q=>+fanPose(q-i*25.2,i).rpm.toFixed(1),cycle.duration,cycle.phase,24)}
  }
  return {...base,
    facts:['光储与补能',[['光伏装机',pvPeak.toFixed(1)+' kWp'],['光伏直供',feed.direct.toFixed(1)+' kW'],['储能'+ess.status,Math.abs(ess.power).toFixed(1)+' kW'],['正在充电',active+' 台']]],
    chart:chart('日内光伏出力','kW',q=>Math.round(pvPower(t-cycle.phase+q,pvPeak)),86400,cycle.phase,pvPeak,['00:00','24:00'])}
}
export function workshopData(s,stats,campus){
  const id=s.campus,i=stepAt(s),step=WORKSHOPS[id].steps[i]
  const cycle=workshopCycle(s,stats,campus)
  const data=HALLS.includes(id)?production(s,stats,campus,cycle):ancillary(s,stats,campus,cycle)
  const detail=s.shopStep>=0?step.info:SECTORS[id].detail
  return {...data,step,detail,cycle,code:step.code,index:i,source:data.source||step.name}
}
