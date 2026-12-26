// All centres, pick volumes and shots are in the same Z-up space as Blender.
export const SECTORS=[
  {name:'厂区鸟瞰',en:'CAMPUS',bounds:[0,4,424,292,16],shots:[
    [[0,4,2],[92,-441,417]],[[0,9,0],[-264,-412,262]]],
    detail:'从北侧的冲压、焊装和涂装，到西侧车身缓存、中央双线总装，再到试车、补能和装车发运。点击建筑或区域标记进入。'},
  {name:'冲压车间',en:'STAMPING',label:'01',accent:'#f3aa1e',bounds:[74,98,88,54,14],shots:[
    [[75,94,3.774],[98.75,42.67,24.17]],[[92,90,2.389],[96.12,78.11,4.67]]],
    detail:'钢卷开卷后落料。板料在拉延、修边和整形模具之间移送，压头打开后才允许板件前进。'},
  {name:'焊装车间',en:'BODY SHOP',label:'02',accent:'#ef6835',bounds:[-30,98,88,54,14],shots:[
    [[-30,90,1.98],[-16.11,65.6,13.774]],[[-29.88,89.38,1.023],[-26.245,85.083,2.911]]],
    detail:'白车身在滑橇上定位，由两侧机器人沿门槛梁和立柱逐点焊接。夹具释放、工具收回后转序。'},
  {name:'涂装车间',en:'PAINT SHOP',label:'03',accent:'#26aca7',bounds:[-134,98,88,54,14],shots:[
    [[-134,90,2.23],[-119.3,63.15,12.747]],[[-134,90,1.64],[-130.8,83.12,3.23]]],
    detail:'底漆车身沿输送线进入喷房，两侧喷涂单元跟随车身往返。检查光廊用于观察面漆覆盖和表面反光。'},
  {name:'双线总装',en:'FINAL ASSEMBLY',label:'04',accent:'#ffbd13',bounds:[0,0,172.4,78.45,15.8],shots:[
    [[0,-2,3],[57,-119,86]],[[2,-1,2],[34,-45,23]]],
    detail:'A、B 两条总装线并行运行。进入总装看板可单独查看 8 个工位、跟随工件、拆解车辆并复盘联锁。'},
  {name:'车身缓存',en:'BODY BUFFER',label:'05',accent:'#488ed8',bounds:[-145,0,88,54,14],shots:[
    [[-145,-1,2.85],[-119,-50,29.21]],[[-146,-8,2.73],[-138.34,-17,6.11]]],
    detail:'缓存区按车身颜色和线别暂存涂装完成的车身。巷道堆垛机在货架间移位，出库滑橇与主装入口对接。'},
  {name:'补能车场',en:'CHARGING',bounds:[137,0,66,83,5],shots:[
    [[137,-7,.85],[161,-66,42]],[[127,-26.25,1.51],[134.6,-39.7,6.91]]],
    detail:'车棚下的直流充电位与北侧待发车位分开布置。每个已连接的车位由电量和充电进度计算当前功率。'},
  {name:'装车发运',en:'DISPATCH',bounds:[182,0,24,85,6],shots:[
    [[181,-1,1.24],[201,-31,15.4]],[[180,-16.64,2.15],[191.36,-23.7,6.2]]],
    detail:'发运区分三条装车通道。双层轿运车每辆可装载 6 台整车，左右两侧设限位、防护杆和轮挡。'},
  {name:'试车环道',en:'PROVING GROUND',bounds:[0,-96,350,56,6],shots:[
    [[0,-96,0],[23,-349,231]],[[0,-117,1.63],[12.91,-139.4,10.42]]],
    detail:'两条封闭环道均在南侧计时门起算。车辆在直道加速、入弯减速，车轮滚动和转向由运行距离及曲率计算。'},
  {name:'能源中心',en:'UTILITIES',bounds:[164,98,60,56,14],shots:[
    [[163,97,2.24],[198,33,47]],[[176,109,5.984],[191,92,14.983]]],
    detail:'屋顶光伏和车棚共用发电曲线，车场补能需求按已连接的充电桩逐一相加。能源数据使用本地仿真时钟。'}
]
export const HALLS=[1,2,3,5]
export const PARK_TOUR=[0,1,2,3,5,4,8,6,7,9]
export const sitePoint=([x,y,z])=>[x,z,-y]
export const sectorCode=i=>String(i).padStart(2,'0')
export function sectorAnchor(i){
  const [x,y,,,h]=SECTORS[i].bounds
  return [x+(i===7?3:0),y+(i===7?-17:i===6?10:0),h+2]
}
export const chargingRows=[-26.25,-14]
export const carparkRows=[-1.5,8,17.5,27,36.5]
export const outboundY=[-18,2,22]
export const trackStart=6.9
export const pvModulesPerTable=20
export const slotInUse=(row,n)=>(row*7+n*3)%13>1
export const chargeConnected=n=>![4,9,13,21,26,31,36].includes(n)

// Model, dashboard, web camera and Blender 26 all refer to the same zero-based socket.
export function chargingBay(n){
  if(!Number.isInteger(n)||n<0||n>=chargingRows.length*20)throw RangeError('Unknown charging bay '+n)
  return [106.11+(n%20)*3.2,chargingRows[Math.floor(n/20)]]
}
export function chargeShot(n){
  const [x,y]=chargingBay(n)
  if(!chargeConnected(n))return [[x,y+3.197,1.1],[x-1.074,y-.512,1.64]]
  // At a shared shelter edge the preceding roof has its own support post.
  // Move the eye forward into the gap without changing the point of interest.
  const col=n%20
  const eye=col>0&&col%5===0?[x-1.824,y+2.101,1.124]:[x-1.971,y+2.405,1.124]
  return [[x-1.048,y+1.939,.658],eye]
}
