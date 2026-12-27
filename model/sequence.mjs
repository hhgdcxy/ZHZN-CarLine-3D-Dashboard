// Native Blender edit of one demonstration vehicle. Capture poses from the web model,
// with a separate shot clock, rather than embedding JavaScript in the saved blend.
import {writeFileSync} from 'node:fs'
import {createLayout} from '../src/layout.js'
import {readLine,TAKT,vin,mix} from '../src/simulation.js'
import {SLOT,TRANSFER,handover,colourOf} from '../src/flow.js'
import {workshopShot} from '../src/workshopPlan.js'
import {rackPose} from '../src/equipment.js'
import {chargeShot} from '../src/campusPlan.js'
import {detailCars} from './detailCars.mjs'

const unit=createLayout()
const {campus,infeed,cells}=unit
const {process}=campus
const carId=1028
const start=slot=>(carId-vin({cycle:0},slot,0))*TAKT
const getProduct=slot=>process.products.find(e=>!e.lane&&e.slot===slot)
const opts={campus:0,roofOn:false,selectedLine:0,transfer:true}
const clips=[]
let next=1

// Channels 0–8 are local transforms. 9 is animated visibility, 10 is the paint edge in metres.
const round=v=>+v.toFixed(7)
const sample=o=>[...o.position.toArray(),o.rotation.x,o.rotation.y,o.rotation.z,...o.scale.toArray(),
  +o.visible,o.userData.edge??3].map(round)
const exclude=o=>['fx','sign','shadow','scan','lamps','ring','rain'].some(key=>o.userData[key])
function clip(name,roots,count,pose,cuts,labels=[],freeze=()=>false){
  const head=next
  const entries=[],nodes=[],bindings=[],streams=[]
  const frozen=new Set(),known=new Map()
  pose(0)
  function include(o,parent,stationary=false){
    if(exclude(o)||campus.covers.includes(o))return
    const index=entries.length
    entries.push(o)
    const values=sample(o)
    if(parent>=0&&!nodes[parent][3][9])values[9]=0
    nodes.push([parent,o.userData.asset||'',o.userData.paint||'',values])
    if(stationary||freeze(o))frozen.add(o)
    for(const child of o.children)include(child,index,frozen.has(o))
  }
  for(const root of roots)include(root,-1)
  const samples=entries.map(()=>[])
  for(let i=0;i<count;i++){
    pose(i/(count-1))
    for(const [k,node] of entries.entries()){
      if(frozen.has(node))continue
      const values=sample(node)
      const parent=nodes[k][0]
      if(parent>=0&&!(samples[parent].at(-1)??nodes[parent][3])[9])values[9]=0
      samples[k].push(values)
    }
  }
  for(const [k,frames] of samples.entries()){
    if(!frames.length)continue
    for(let d=0;d<frames[0].length;d++){
      if(frames.every(f=>f[d]===frames[0][d]))continue
      const keys=[]
      for(let i=0;i<count;i++){
        const value=frames[i][d]
        if(d===9&&i&&value===frames[i-1][d])continue
        if(i&&i<count-1&&value===frames[i-1][d]&&value===frames[i+1][d])continue
        keys.push([head+i,value])
      }
      const code=JSON.stringify(keys)
      if(!known.has(code))known.set(code,streams.push(keys)-1)
      bindings.push([k,d,known.get(code)])
    }
  }
  const shots=cuts.map(([offset,...args])=>[head+offset,...args])
  clips.push({name,head,count,shots,labels,nodes,bindings,streams})
  next+=count
}
function section(id,slot,t0,t1){
  unit.update(start(slot)+t0,opts)
  return f=>{
    const t=start(slot)+mix(t0,t1,f)
    process.update(t,[readLine(t),readLine(t,1)])
  }
}

clip('01 · 冲压成形',[campus.zones[1]],135,section(1,SLOT.floor,0,14.99),[
  [0,'拉延模闭合',[96.46,78.441,4.871],[92,90,2.831],39],
  [72,'板件移送',[89,59.82,15.33],[75,91,3.09],32]
],['10 ·'])
const nest=process.weldCells.find(c=>!c.lane&&c.id===1).nest
clip('02 · 白车身焊装',[campus.zones[2]],198,section(2,SLOT.weld+2,4,60.94),[
  [0,'焊钳进给',[-26.37,84.887,3.062],[-30,89.82,1.242],37],
  [83,'门槛梁点焊',[-28.305,87.731,1.211],[-29.344,89.042,.789],51],
  [157,'夹具释放',[-34.488,83.673,3.614],[-30,90,1.246],40]
],['11 ·'],o=>o.userData.asset==='WeldNest'&&o!==nest)
clip('03 · 表面涂装',[campus.zones[3]],174,section(3,SLOT.paint+2,14,52),[
  [0,'色漆喷涂',[-130.376,83.044,3.338],[-134,90,1.546],43],
  [122,'面漆流平',[-136.991,84.471,2.79],[-133.682,90,1.347],35]
],['12 ·'])
// The bridge and lift geometry stay put. One continuous skid runs through all three slots.
unit.update(start(SLOT.outbound)+5,opts)
const dispatch=getProduct(SLOT.outbound)
const recv=infeed.find(e=>!e.lane&&e.slot===SLOT.inbound)
const bridge=campus.routes.find(e=>!e.lane&&e.slot===SLOT.bridge).conveyor.parent
const shuttle=dispatch.product.root
const activeBridge=campus.routes.find(e=>!e.lane&&e.slot===SLOT.bridge).conveyor
bridge.remove(activeBridge)
bridge.remove(campus.observationPanels[0].front)
const receiving=recv.deck.parent
const lineRolls=unit.log.children.filter(o=>o.userData.asset==='Conveyor'&&o.position.y===-6)
const transferRoots=[campus.zones[5],bridge,receiving,...lineRolls]
const sendX=TRANSFER.send
const stop=TRANSFER.receive
function skidTransfer(f){
  const seconds=mix(4,2*TAKT+60,f)
  const s=readLine(seconds)
  const k=handover(s)
  const x=s.cycle===0?k.sendX:s.cycle===1?k.bridgeX:k.receiveX
  const z=s.cycle===0?k.bodyOutZ:s.cycle===1?TRANSFER.top:k.bodyInZ
  shuttle.position.set(x-sendX+40,0,z)
  dispatch.deck.position.z=s.cycle===0?k.sendZ:TRANSFER.low
  recv.deck.position.z=s.cycle===2?k.receiveZ:TRANSFER.top
}
clip('04 · 缓存与跨厂输送',transferRoots,252,skidTransfer,[
  [0,'出库举升',[-96.33,-21.9,8.92],[sendX+1.344,-6,4.526],34],
  [52,'高架连廊',[-99.94,-17.362,8.782],[-98.5,-6,7.399],39],
  [176,'总装接车',[-73.724,-21.48,8.474],[stop-1.221,-6,4.308],34]
],['13 ·'])
const transport=clips.at(-1)
transport.dolly=[]
for(let i=52;i<176;i++){
  skidTransfer(i/(transport.count-1))
  transport.dolly.push([transport.head+i,round(shuttle.position.x-145-TRANSFER.from)])
}
const shots=[
  [3,'05 · 底盘合装',179,4,60.84,[
    [0,'底盘与动力电池',[-10.633,-14.45,4.67],[-5,-6,2.221],37],
    [88,'剪叉举升',[-6.526,-9.16,1.401],[-5,-6,1.52],26],
    [142,'合装下降',[-10.633,-14.45,4.67],[-5,-6,2.221],37]]],
  [5,'06 · 四轮拧紧',258,4,60.91,[
    [0,'车轮送入',[19.64,-12.34,3.23],[15,-6,1.798],36],
    [86,'五轴预紧与定扭',[18.056,-8.301,1.541],[16.502,-7.207,.928],44],
    [222,'退枪复位',[19.315,-9.52,2.555],[16.13,-6.806,1.25],39]]],
  [7,'07 · 智驾与下线',153,26,74.99,[
    [0,'前视标定',[33.06,-8.461,2.988],[36.186,-6,1.783],24],
    [105,'整车下线',[51.75,-15.857,4.8],[40.932,-6,1.48],32]]]
]
for(const [i,name,count,a,b,views] of shots){
  const cell=cells[0][i]
  const pose=f=>{
    const line=readLine(start(i)+mix(a,b,f))
    line.motionTime=line.t
    cell.pose(line)
    if(cell.car.root.userData.vin!==carId)throw Error('Unexpected serial at '+name)
  }
  clip(name,[cell.root],count,pose,views,['A · '+cell.st.code])
}
const file={id:carId,colour:colourOf(carId),count:next-1,clips}
writeFileSync('model/sequence.json',JSON.stringify(file))

// This second edit covers parallel workshop processes. It is intentionally
// separate from the single-VIN cut, whose clock and camera markers stay stable.
clips.length=0
next=1
function view(id,step,offset,label,lens=32){
  const [target,eye]=workshopShot(id,step,0,rackPose(readLine(0)),null)
  return [offset,label,eye,target,lens]
}
function room(id,t0,t1,step=-1){
  const opt={campus:id,shopStep:step,shopLane:0,view:'3d'}
  unit.update(t0,opt)
  return f=>{
    const t=mix(t0,t1,f)
    campus.update(t,[readLine(t),readLine(t,1)],opt)
  }
}
function bridgeRoots(first){
  return campus.routes.filter(e=>e.slot===first).map(e=>e.conveyor.parent)
}
// At six frames per simulated second the sockets complete at most .117 turns per frame.
clip('10 · 电池包装配',[campus.zones[10]],450,room(10,0,74.99),[
  [0,'电池双线',[70.13,141.22,17.17],[53,182.48,1.685],31],
  view(10,0,32,'箱体扫描'),
  [78,'吸具取件',[43.086,169.47,4.233],[40,175.69,2.139],31],
  view(10,1,123,'模组入箱'),view(10,2,151,'铜排落位'),
  view(10,3,174,'箱盖十轴锁付'),
  [209,'箱盖第三轴',[72.217,173.708,1.648],[72,174.181,1.493],35],
  view(10,4,244,'角部探针'),
  [286,'工具分离',[58.321,169.904,4.156],[56,175,1.79],35],
  [366,'电池托盘移送',[32.62,165.48,6.117],[52,174.98,1.593],34]
],['20 ·'])
clip('11 · 电驱装配',[campus.zones[11]],450,room(11,0,74.99),[
  [0,'电驱双线',[-31.76,139.892,18.064],[-56,181,1.913],31],
  view(11,0,40,'壳体定位'),
  [89,'定子入壳',[-74.41,170.753,3.692],[-72,175.19,2.298],35],
  view(11,2,129,'转子合装'),view(11,3,167,'端盖八轴'),
  [195,'端盖第七轴',[-39.754,174.036,2.017],[-40,174.485,1.902],34],
  view(11,4,222,'空载试转',39),view(11,4,250,'联轴器分离',29),
  [300,'转子轴端',[-54.529,172.604,3.136],[-56,175,1.793],43],
  [367,'电驱托盘移送',[-27.74,164.556,6.138],[-46.172,175.65,1.76],35]
],['21 ·'])
clip('01 · 冲压送料',[campus.zones[1],...bridgeRoots(SLOT.floor)],180,room(1,0,14.99),[
  view(1,0,0,'开卷矫平'),view(1,1,35,'下模成形'),
  [101,'三机同步送料',[94.13,57.48,15.97],[75,91,3.36],32]
],['10 ·'])
clip('02 · 焊装定位',[campus.zones[2],...bridgeRoots(SLOT.whiteBridge)],180,room(2,4,60.94),[
  [0,'夹具定位',[-14.26,77.11,6.47],[-10,90,1.283],34],
  [50,'门槛点焊',[-28.305,87.731,1.211],[-29.344,89.042,.789],51],
  [120,'焊钳退出',[-46.812,84.127,3.771],[-50,90,1.237],34]
],['11 ·'])
clip('03 · 喷涂与光检',[campus.zones[3]],210,room(3,TAKT+5,TAKT+58,2),[
  view(3,0,0,'表面预处理'),view(3,1,69,'旋杯喷涂',37),
  view(3,2,153,'车身复扫')
],['12 ·'])
clip('05 · 转向与移库',[campus.zones[5],...bridgeRoots(SLOT.paintBridge)],420,room(5,0,74.99),[
  [0,'B 线降层转向',[-128.7,-4.92,13.872],[-137,7.5,8.312],32],
  [62,'伸叉取车',[-167.469,-11.53,4.513],[-174.25,-20.69,1.284],34],
  [124,'上下层交叉',[-143.89,-15.27,10.951],[-159.631,1.66,8.534],30],
  [201,'巷道移库',[-136.444,-3.161,11.363],[-143,-19.35,4.085],21],
  [291,'入库交接',[-130.274,-9.982,8.463],[-122.25,-20.075,5.89],34]
],['13 ·'])
const site=(id,from,to)=>f=>unit.update(mix(from,to,f),{campus:id,shopLane:0})
const [port,eye]=chargeShot(0)
detailCars(campus)
clip('06 · 补能枪位',[campus.charging[0].pedestal.parent],90,site(6,10,15),[
  [0,'车棚与补能',[142,-58.931,14.61],[131.3,-19.908,1.1],34],[48,'充电接口',eye,port,30]
],['15 ·'])
clip('07 · 发运装载',[campus.carriers[0].tractor.parent],180,site(7,0,41.99),[
  view(7,0,0,'双层装载核验'),[116,'扫描架回位',[171.08,-26.11,4.641],[180,-16.462,2.531],30]
],['16 ·'])
clip('08 · 整车试验',[campus.testCars[0].car.root.parent],120,site(8,77.9,80.6),[
  [0,'试车计时门',[16.566,-130.786,6.64],[0,-116,1.4],30]
],['09 ·'])
clip('09 · 能源供应',[campus.fans[0].parent.parent],120,site(9,0,9),[
  view(9,0,0,'循环冷却'),
  [49,'储能舱热管理',[151.64,70.423,8.729],[147.4,76.644,3.721],31],
  view(9,3,86,'配电母线')
],['17 ·'])
writeFileSync('model/workshops.json',JSON.stringify({title:'分区工艺 · 双线与物流',count:next-1,clips}))
