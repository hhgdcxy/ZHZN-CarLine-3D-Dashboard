import {TAKT,clamp,mix} from './simulation.js'
import {SHIFT,wallTime} from './telemetry.js'
import {crossingTimes,SLOT} from './flow.js'
import {HALLS,chargeConnected} from './campusPlan.js'
import {stationPower} from './charging.js'
import {lapSpec} from './routes.js'
import {workshopCycle} from './workshopData.js'
import {detailPhase,mainStep} from './workshopPlan.js'

// Short edits of the live machinery. Each interval is in its device's own
// clock. The right-hand readings and 3D pose always use the same wall time.
export function workshopReel(s,stats,campus){
  const id=s.campus,lane=s.shopLane,line=stats.lines[lane]
  const linked=HALLS.includes(id)&&id!==1
  const follows=[2,3,10,11].includes(id)
  const current=s.shopStep<0?mainStep(id):s.shopStep
  const requested=line.cycle-(follows?current:0)
  const base=Math.max(lane?1:0,requested)
  const clips=[]
  let duration=0,blocked=false
  function add(step,label,from,to,seconds,options={}){
    const {part=null,plug=null,offset=follows?step:0}=options
    let at
    if(linked){
      const start=(base+offset)*TAKT-SHIFT.bias[lane]
      at=q=>wallTime(start+q,s.stops,lane)
      if(!Number.isFinite(at(to))){blocked=true;return}
    }else{
      const device=workshopCycle({...s,shopStep:step,shopPart:part,selectedPlug:plug},stats,campus)
      let origin=s.t-device.phase
      if(origin<0)origin+=device.duration
      at=q=>origin+q
    }
    clips.push({label,step,part,plug,start:duration,end:duration+seconds,at:p=>at(mix(from,to,p))})
    duration+=seconds
  }
  if(id===1){
    add(0,'剪切',3,6.5,3.5)
    add(1,'拉延',1,4.5,4)
    add(2,'开模',4.8,8.5,3.5)
    add(3,'送料',8.6,14.5,4)
    add(4,'出料',8.7,14.8,4)
  }else if(id===2){
    const part=s.shopStep===1&&s.shopPart!=null?s.shopPart:10
    const pulse=detailPhase(2,1,part)
    add(0,'定位夹紧',1,12,4)
    add(1,'焊钳进给',4,14,4)
    add(1,'电极通电',pulse-1.48,pulse+1.48,4.5,{part})
    add(2,'退枪',48,60,4)
    add(2,'放行',61,74.9,4)
  }else if(id===3){
    const part=s.shopPart??5,centre=detailPhase(3,1,part)
    add(0,'吹扫',6,18.2,4)
    add(1,'喷涂',19.8,Math.max(23,centre-2.2),4)
    add(1,'覆盖边界',centre-2.2,centre+2.2,4.5,{part})
    add(1,'流平',centre+2.2,53,3)
    add(2,'光廊检查',5,58,7)
  }else if(id===5){
    const c=crossingTimes[lane]
    const cross=()=>add(7,lane?'下穿':'上跨',c-6,c+6,4)
    if(!lane)cross()
    add(6,lane?'转向降层':'转向',26,40,4)
    if(lane)cross()
    const entry=SLOT.paintBridge+2
    add(5,'接车',1,28,4,{offset:SLOT.buffer-entry})
    add(1,'移库',6,67,8,{offset:SLOT.buffer-entry})
    add(2,'排序',22,47,4,{offset:SLOT.buffer+4-entry})
    add(3,'举升',5,45,5,{offset:SLOT.outbound-entry})
    add(4,'连廊',2,73,6,{offset:SLOT.bridge-entry})
  }else if(id===6){
    const selected=s.selectedPlug
    const plug=selected!=null&&chargeConnected(selected)?selected:current===1?20:0
    const row=plug<20?0:1
    const {to70,total}=stationPower(s.t,plug)
    add(row,'接枪供电',0,6,4,{plug})
    add(row,'恒功率',6,to70,5,{plug})
    add(row,'降功率',to70,total-4,6,{plug})
    add(row,'充电结束',total-4,total+3,5,{plug})
  }else if(id===7){
    add(0,'核验启动',1,14,4)
    add(0,'下层',14,23,3.5,{part:5})
    add(1,'上层',8,20,4,{part:1})
    add(2,'空位',5,13,4,{part:0})
    add(2,'回程',26,40,5)
  }else if(id===8){
    const car=campus.testCars[current]
    const {period,straight}=lapSpec(car.lane)
    const a=straight/2,b=(period-straight)/2
    add(current,'南直道',0,a,4)
    add(current,'东弯道',a,b,4)
    add(current,'北直道',b,period-b,6)
    add(current,'西弯道',period-b,period-a,4)
    add(current,'过线',period-a,period,4)
  }else if(id===9){
    add(0,'风机调速',18,28,5)
    add(2,'夜间储能',1*3600,5*3600,5)
    add(2,'早峰放电',9*3600,9*3600+5,5,{part:s.shopPart??0})
    add(3,'母线潮流',12*3600,12*3600+7,5)
    add(2,'晚峰放电',17*3600,20*3600,5)
  }else if(id===10||id===11){
    const pack=id===10,axis=s.shopStep===3&&s.shopPart!=null?s.shopPart:pack?2:6
    add(0,'定位扫描',1,28,4)
    add(1,pack?'模组入箱':'定子入壳',4,32,5.5)
    if(pack)add(1,'吸盘松开',41.5,48,3.5,{part:s.shopStep===1?s.shopPart??0:0})
    add(2,pack?'汇流排':'转子合装',9,31,5)
    add(3,pack?'上盖':'端盖',13,30,4)
    add(3,'锁付',30,46,7,{part:axis})
    add(4,pack?'接触检测':'空载试转',12,48,6)
  }
  return {duration,clips,blocked,shifted:follows&&requested!==base,elapsed:0,index:-1}
}

export function frameInReel(reel,position){
  const elapsed=clamp(position,0,reel.duration)
  const i=reel.clips.findIndex(c=>elapsed<c.end)
  const index=i===-1?reel.clips.length-1:i
  const clip=reel.clips[index]
  const t=clip.at((elapsed-clip.start)/(clip.end-clip.start))
  return {index,elapsed,t,clip}
}
