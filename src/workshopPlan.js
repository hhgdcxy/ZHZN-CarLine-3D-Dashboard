import {SECTORS,HALLS,sectorCode,chargeShot,outboundY,deckSlot,storageBay} from './campusPlan.js'
import {POWER_X,POWER_STEPS,powerCode,powerPose,boltPattern} from './powerline.js'
import {CROSSING,crossingTimes} from './flow.js'
import {paintPass,weldPoint,E_POINTS} from './process.js'
import {rackLabel,shippingPose} from './equipment.js'
import {lapPoint,lapSpec} from './routes.js'
import {readLine} from './simulation.js'

// Station anchors, picking volumes and camera offsets use Blender coordinates.
// Each card selects real equipment in the plant. The time ribbon is independent
// so a camera change never changes production history or clears an interlock.
const station=(code,name,at,eye,info,phase,extent)=>({code,name,at,eye,info,phase,extent})
function powerSteps(id){
  const pack=id===10
  const notes=pack?[
    '双侧定位块夹住托盘，横向扫描头沿箱体纵向往返，核对箱口与密封边。',
    '吊具从后侧取出两排共八个模组。横梁到达箱体中心后，吸盘同步下降。',
    '铜排组件垂直贴合端子，橙色绝缘罩覆盖连接带。横梁回程与工件分离。',
    '上盖贴合后，沿两条长边布置的十个套筒同步旋转。记录的是箱盖锁付，底盘合装另有十六轴。',
    '四根弹性探针接触箱盖角部的金属基准点，完成导通检测动作后提升放行。'
  ]:[
    '定位块靠紧托盘，扫描架往返检查冷却壳体和安装基准。',
    '四爪压头托住定子，沿壳体轴线垂直压入，铜色绕组与内孔保持可见。',
    '夹头夹住转子轴端，沿定子内孔同轴下放。金属轴端留在端盖外侧。',
    '端盖中心孔越过轴端，环形锁付头的八个套筒同时就位，完成拧紧后回升。',
    '联轴器下降接合，按升速、匀速、降速运行。轴端和试验夹头的黄色标记同步转动。'
  ]
  const eyes=pack?[[2.143,-4.652,4.526],[3.43,-5.012,3.048],[-2.2,-4.41,3.126],[2.951,-4.516,2.032],[2.41,-4.31,2.624]]:
    [[1.181,-2.784,2.261],[-2.371,-3.584,1.65],[1.81,-3.561,1.749],[1.69,-2.92,1.398],[1.231,-2.219,1.046]]
  return POWER_STEPS[id].map((name,i)=>station(powerCode(id,i),name,[POWER_X[i],0,pack?1.693:i===2?2.127:i===4?2.028:1.88],eyes[i],notes[i],[13,23.4,24.6,35,32][i],[6.42,6.3,5.7]))
}
export const WORKSHOPS={
  1:{title:'板件成形',list:'冲压工序',steps:[
    station('DC-01','开卷剪切',[35.33,0,2.041],[3.714,-8.128,3.497],'卷料由开卷轴送入矫平段，剪切刃下行分料。压机打开后，各段同步送料。',4.46,[10.73,6,4.57]),
    station('P-01','板件拉延',[18,0,2.57],[4.479,-10.26,2.481],'滑块下降，平板沿模腔成形。闭模保压后滑块先回升，送料辊再前移。',3.82,[10,7.6,10]),
    station('P-02','冲切修边',[0,0,2.393],[-3.86,-9.97,1.728],'已成形板件在第二台压机定位，观察上模与加强筋的间隙和同步开模。',5.16,[10,7.6,10]),
    station('P-03','整形出料',[-18,0,2.461],[-6.184,-11.42,3.02],'第三台压机整形。送料机构只在模具打开后动作，将板件送向出料段。',10.4,[10,7.6,10]),
    station('OUT','出料辊道',[-30.29,0,1.727],[-6.144,-9.81,5.447],'出料侧展示板件短节拍。焊装线按车身节拍从备料中取件，两处计数分别统计。',12.47,[13,5.4,2.8])
  ]},
  2:{title:'白车身点焊',list:'焊接单元',steps:[20,0,-20].map((x,i)=>station('WB-'+(i+1)+'0',
    ['前段定位','中段点焊','末段放行'][i],[x,-.561,1.187],[[3.159,-5.091,2.51],[-2.404,-3.569,1.4],[4.416,-6.51,2.32]][i],
    ['夹具翻转定位，四把焊钳分别接近左右门槛翻边。上下电极闭合后才通电。',
      '每把焊钳依次完成七次通电。铜电极打开后横向退让，才移动到下一处焊点。',
      '本单元四把焊钳退出后，两侧夹具松开。滑橇沿辊床把车身送往涂装。'][i],weldPoint(i,i*3+E_POINTS).phase,[7,7.21,4.03]))},
  3:{title:'喷涂与光检',list:'涂装工序',steps:[
    station('PT-10','表面处理',[20,0,1.827],[4.263,-6.045,1.908],'往复横梁沿车身纵向运行，先吹扫，再进行表面预处理。色漆进度只统计下一工位。',12,[10.44,6.61,5.11]),
    station('PT-20','色漆喷涂',[0,0,1.616],[3.612,-6.803,1.792],'喷头沿车长方向同步移动。色漆边界与横梁位置一致，喷涂结束后进入流平。',34.6,[10.44,6.61,5.11]),
    station('PT-30','光廊检查',[-20,0,1.592],[4.324,-6.295,1.597],'检查架从前向后扫描，再反向复扫。灯带用于观察车身反光和覆盖情况。',21,[10.41,6.17,4.29])
  ]},
  5:{title:'车身排序与出库',list:'缓存设备',steps:[
    station('PBS-1','三层库位',[-16,0,3.186],[9.416,-18.263,7.313],'每条线一排十二列三层货架。查看占用、空位和正在交换的两个目标库位。',9,[78,3.04,7.426]),
    station('SRM','巷道堆垛',[0,0,2.482],[6.52,-10.74,3.79],'货叉伸入目标槽后抬升车身，收叉后沿巷道移库。横移期间车身计入在途。',35,[6.9,2.21,8.2]),
    station('PBS-2','排序辊床',[0,0,1.398],[6.002,-9.464,4.13],'已排序车身按配套车号沿九段辊床前移。两条线各自保持交接节拍。',68,[72,4.083,2.732]),
    station('LIFT','出库升降',[40,0,4.3],[-9.3,-16.8,4.43],'平台带载上升至连廊标高，车身驶离后平台空载下降，在低位接下一台车。',18,[6,4,9.2]),
    station('LINK','高架输送',[51.5,0,6.976],[1.447,-10.296,2.91],'侧板打开后可观察出库滑橇与总装接车升降台之间的空中移交。',37.5,[13.4,4.581,10]),
    station('IN','涂装接车',[-40,0,5.15],[8.81,-15.46,4.501],'涂装车身从北侧连廊进入。A 线从上方通过，B 线在转台降低一层，升降台接车后送入排序辊床。',10.5,[6.02,4,12]),
    station('ROT','转向分流',[-15,0,9.092],[8.3,-12.42,5.56],'转台接住车身后转向 90°，B 线同时降至下层。滑橇移出后，空台回到进车方向。',33,[6.06,6.06,12]),
    station('XFER','双层交叉',[...CROSSING,8.534],[16.11,-22.77,2.417],'A 线沿上层南下，B 线降层后从下方横穿。切换产线再选「动作定格」，可分别查看两条线通过交叉口的瞬间。',crossingTimes[0],[5.2,5.2,2.1])
  ]},
  6:{title:'直流充电调度',list:'补能区域',steps:[
    station('DC-A','南排充电位',[136.51,-26.25,1.48],[8.237,-19.771,6.026],'每排二十个车位。点选枪号可查看电量、功率、预计剩余时间和充电接口。',0,[65,8,4.2]),
    station('DC-B','北排充电位',[136.51,-14,1.48],[8.237,-19.771,6.026],'每个接口使用独立的充电曲线。达到目标后停止送电，空闲枪不显示虚构电量。',0,[65,8,4.2]),
    station('YARD','待发停车区',[136,12,1],[17.6,-32.6,23.53],'五排待发车位按场内实车统计，待发库存独立于直流补能车位。',0,[64,47,3])
  ]},
  7:{title:'装载与核验',list:'运输通道',steps:outboundY.map((y,i)=>station('D-0'+(i+1),'装车通道 '+(i+1),
    [180,y,2.541],[13.368,-9.132,5.342],'扫描架沿轿运车纵向移动，分上下两层核对三个装载位置。空位只计为已扫描，不计为已装车。',16,[7.3,18,6]))},
  8:{title:'动态试验',list:'试验车辆',steps:Array.from({length:4},(_,i)=>station('T-0'+(i+1),
    (i%2?'外圈':'内圈')+'试验车',[0,-117,1],[13.133,-19.7,9.62],'跟随本车观察直道加速和入弯减速。速度、转向角和里程均由环道轨迹计算。',0,[5,2.21,2]))},
  9:{title:'供能与冷却',list:'能源设备',steps:[
    station('CT-01','一号冷却塔',[170.524,110.16,6.096],[6.491,-10.514,7.035],'观察轴流风机和循环水泵，叶轮相位由当前风机转速积分得到。',0,[11.8,15.2,8.22]),
    station('CT-02','二号冷却塔',[184.823,110.16,6.096],[6.591,-10.114,7.642],'二号塔独立变频运行，转速与前一座塔错峰变化。',0,[11.8,15.2,8.22]),
    station('ESS','储能舱阵列',[164,80.749,2.133],[9.35,-25.23,12.62],'8 座储能舱合计 4 MWh。模拟夜间充电、早晚放电，双向变流效率设为 95%。舱顶风扇随充放电启停。',0,[55,12.9,5]),
    station('BUS','配电母线',[164,94.034,1.232],[5.443,-10.449,6.362],'箭头表示光伏、储能与直流补能负荷的净功率方向。结算范围不含车间、冷却等其他用电。',0,[50.23,3.1,2.1])
  ]},
  10:{title:'模组与箱体装配',list:'电池工序',steps:powerSteps(10)},
  11:{title:'电机装配与试转',list:'电驱工序',steps:powerSteps(11)}
}
export const isWorkshop=id=>!!WORKSHOPS[id]
export const mainStep=id=>({1:1,2:1,3:1,5:3,6:0,7:0,8:0,9:0,10:1,11:2})[id]
// Invert monotone displacements once. The spray head and scanner ease in and
// out and the car slows in bends, so a fraction of time is not a position.
function phaseAt(distance,lo,hi,target){
  for(let i=0;i<44;i++){
    const mid=(lo+hi)/2
    if(distance(mid)<target)lo=mid
    else hi=mid
  }
  return (lo+hi)/2
}
export const paintBands=Array.from({length:12},(_,j)=>{
  const at=phaseAt(q=>paintPass(readLine(q).p).coverage,4,61,(j+.5)/12)
  return {at,x:paintPass(readLine(at).p).x}
})
const bayPhases=Array.from({length:3},(_,j)=>phaseAt(q=>shippingPose(q,0).along,2,27,deckSlot(0,j).along))
export const lapPhases=[0,1].map(lane=>{
  const {length,period}=lapSpec(lane)
  return Array.from({length:20},(_,j)=>j===19?period:
    phaseAt(q=>lapPoint(q,lane).odometer,0,period,length*(j+1)/20))
})
export const weldSchedule=WORKSHOPS[2].steps.map((_,i)=>Array.from({length:4*E_POINTS},(_,n)=>weldPoint(i,n)))
export function detailPhase(id,step,part){
  if(part==null)return WORKSHOPS[id].steps[step].phase
  if(id===2)return weldSchedule[step][part].phase
  if(id===3)return paintBands[part].at
  if(id===7)return bayPhases[part%3]
  return WORKSHOPS[id].steps[step].phase
}
export function stationAt(id,index,lane,rack){
  const {at}=WORKSHOPS[id].steps[index]
  if(!HALLS.includes(id))return at
  const [x,y]=SECTORS[id].bounds
  if(id===5&&index<2){
    const side=lane?1:-1
    return index===0?[x+at[0],y+side*21.894,at[2]]:[x+rack.x,y+side*18.612,rack.height+1.095]
  }
  if(id===5&&index===6&&lane)return [x+8,y+7.5,8.312]
  if(id===5&&index===7)return at.slice()
  return [x+at[0],y+at[1]+(id===5?(lane?7.5:-6):(lane?8:-8)),at[2]]
}
export function workshopShot(id,index,lane,rack,plug){
  if(id===6&&plug!=null)return chargeShot(plug)
  const at=stationAt(id,index,lane,rack)
  const offset=WORKSHOPS[id].steps[index].eye.slice()
  if(id===5&&index<2&&!lane)offset[1]*=-1
  return [at,at.map((v,i)=>v+offset[i])]
}
export function partLabel(id,n,step){
  if(id===2)return (Math.floor(n/E_POINTS)+1)+' 号钳 · 第 '+(n%E_POINTS+1)+' 点'
  if(id===3)return '第 '+sectorCode(n+1)+' 喷涂段'
  if(id===5)return rackLabel(n)
  if(id===7)return (n<3?'上':'下')+'层 '+(n%3+1)+' 号位'
  if(id===9)return 'E'+sectorCode(n+1)+' 储能舱'
  if(id===10&&step===1)return 'M'+sectorCode(n+1)+' 模组'
  return '第 '+sectorCode(n+1)+' 轴'
}
export function detailShot(id,index,n,line){
  const [cx,cy]=SECTORS[id].bounds
  const side=line.line?1:-1
  if(id===3){
    const at=[cx+paintBands[n].x,cy+side*8-.38,1.771]
    return [at,[at[0]+(n<6?1:-1)*1.39,at[1]-3.91,2.618]]
  }
  if(id===7){
    const {along,z,upper}=deckSlot(index,n)
    const at=[180,outboundY[index]+along,z+.81]
    return [at,[at[0]+7.55,at[1]-2.754,at[2]+(upper?2.35:1.055)]]
  }
  if(id===9){
    const {x,y,side:face}=storageBay(n)
    const at=[cx+x,cy+y,2.73]
    return [at,[at[0]+5.81,at[1]+face*12.32,at[2]+7.02]]
  }
  if(id===10&&index===1){
    const k=powerPose(line,id),face=n<4?-1:1
    const x=(n%4-1.5)*.682,y=.408*face
    const at=[cx+POWER_X[index]+x+k.shift,cy+side*8+y+k.partY,k.partZ+.233]
    return [at,[at[0]+.583,at[1]+face*1.625,at[2]+.663]]
  }
  if(id===2){
    const {pose,hand,side:face}=weldPoint(index,n)
    const [x]=WORKSHOPS[id].steps[index].at
    const at=[cx+x+pose.x,cy+side*8+pose.y,pose.z+.008]
    return [at,[at[0]+hand*.81,at[1]+face*1.018,at[2]+.347]]
  }
  if(id===5){
    const at=[cx-35.75+6.5*Math.floor(n/3),cy+side*21.894,1.14+(n%3)*2.189]
    return [at,[at[0]+(n<18?1:-1)*1.063,at[1]-side*6.832,at[2]+.707]]
  }
  return socketShot(id,n,line)
}
// A fixed mount beside each moving driver follows the socket from pickup to
// rundown, keeping translation separate from the seven turns of the tool.
export function socketShot(id,axis,line){
  const [x,y,z]=boltPattern(id)[axis],k=powerPose(line,id)
  const [cx,cy]=stationAt(id,3,line.line)
  const centre=[cx+x,cy+y+k.toolY,z+k.toolZ+k.socketGap+.056]
  const azimuth=id===10?-.99:Math.atan2(y,x)+.38
  const offset=[Math.cos(azimuth)*.51,Math.sin(azimuth)*.51,.117]
  return [centre,centre.map((v,i)=>v+offset[i])]
}
// Direct links work in both file:// and the local web server. Use one-based numbers in URLs.
export function shopLink(hash){
  const pin=/^#shop-(02|05)\/([AB])\/([123])\/(weld|rack)\/(\d{1,2})\/(\d)$/i.exec(hash)
  if(pin){
    const id=+pin[1],lane=pin[2].toUpperCase()==='B'?1:0,step=+pin[3]-1
    const a=+pin[5]-1,b=+pin[6]-1
    if(a<0||b<0)return null
    if(id===2&&pin[4].toLowerCase()==='weld'&&a<4&&b<E_POINTS)return {id,lane,step,part:a*E_POINTS+b}
    if(id===5&&pin[4].toLowerCase()==='rack'&&step===0&&a<12&&b<3)return {id,lane,step,part:a*3+b}
    return null
  }
  const area=/^#shop-(03|07|09|10)(?:\/([AB]))?\/([123])\/(band|bay|ess|module)\/(\d{1,2})$/i.exec(hash)
  if(area){
    const id=+area[1],lane=area[2]?.toUpperCase()==='B'?1:0,step=+area[3]-1
    const kind=area[4].toLowerCase(),part=+area[5]-1
    if(HALLS.includes(id)!==!!area[2]||part<0)return null
    if(id===3&&step===1&&kind==='band'&&part<paintBands.length||
       id===7&&kind==='bay'&&part<6||
       id===9&&step===2&&kind==='ess'&&part<8||
       id===10&&step===1&&kind==='module'&&part<8)return {id,lane,step,part}
    return null
  }
  const driver=/^#shop-(10|11)\/([AB])\/4\/axis\/(\d{1,2})$/i.exec(hash)
  if(driver){
    const id=+driver[1],lane=driver[2].toUpperCase()==='B'?1:0,axis=+driver[3]-1
    return axis>=0&&axis<boltPattern(id).length?{id,lane,step:3,part:axis}:null
  }
  const connector=/^#shop-06\/plug\/(\d{1,2})$/i.exec(hash)
  if(connector){
    const plug=+connector[1]-1
    return plug>=0&&plug<40?{id:6,lane:0,step:plug<20?0:1,plug}:null
  }
  const match=/^#shop-(\d{1,2})(?:\/([AB]))?(?:\/(\d{1,2}))?$/i.exec(hash)
  if(!match)return null
  const id=+match[1],lane=match[2]?.toUpperCase()==='B'?1:0,step=match[3]?+match[3]-1:-1
  if(!isWorkshop(id)||match[2]&&!HALLS.includes(id)||match[3]&&(step<0||step>=WORKSHOPS[id].steps.length))return null
  return {id,lane,step}
}
export function shopHash(id,step,lane,plug=null,part=null){
  if(id===6&&plug!=null&&step===Math.floor(plug/20))return '#shop-06/plug/'+sectorCode(plug+1)
  let sub=''
  if(part!=null){
    if(id===3&&step===1)sub='/band/'+sectorCode(part+1)
    if(id===7)sub='/bay/'+sectorCode(part+1)
    if(id===9&&step===2)sub='/ess/'+sectorCode(part+1)
    if(id===10&&step===1)sub='/module/'+sectorCode(part+1)
    if(id===2)sub='/weld/'+(Math.floor(part/E_POINTS)+1)+'/'+(part%E_POINTS+1)
    if(id===5&&step===0)sub='/rack/'+sectorCode(Math.floor(part/3)+1)+'/'+(part%3+1)
    if((id===10||id===11)&&step===3)sub='/axis/'+sectorCode(part+1)
  }
  return '#shop-'+sectorCode(id)+(HALLS.includes(id)?lane?'/B':'/A':'')+(step>=0?'/'+(step+1):'')+sub
}
