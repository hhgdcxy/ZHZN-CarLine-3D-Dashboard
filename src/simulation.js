export const TAKT = 75
export const STATIONS = [
  ['TR-10','接车·拆门分装','拆门分装','BODY RECEIVING & DOOR OFF','RFID 锁止车身，四门拆下后按原车序号送入空中输送线。'],
  ['TR-20','线束·智能座舱','座舱装入','HARNESS & COCKPIT','铺设高低压线束，机械臂从侧面送入仪表板和智能座舱总成。'],
  ['TR-30','内饰·座椅模块','座椅紧固','INTERIOR & SEATS','白色座椅模块进入车舱，完成滑轨定位、紧固和电气连接。'],
  ['CH-40','底盘·电池合装','电池合装','SKATEBOARD MARRIAGE','吊具提升车身，双剪叉 AGV 托起电池与前后电驱，16 个拧紧轴同步锁付。'],
  ['GL-50','风挡·天幕压装','风挡涂胶','GLAZING & PANORAMIC ROOF','视觉定位风挡和天幕，双侧机械臂沿玻璃边缘完成涂胶压装。'],
  ['FN-60','四轮·车门回装','四轮拧紧','WHEEL FIT & DOOR ON','原车车门按 RFID 配对回装，送轮托架对准轮心，四台五轴拧紧机分别沿轮轴进给，预紧后定扭锁付，复核通过再退枪。'],
  ['EL-70','加注·800V电检','800V 上电','FLUID FILL & 800V EOL','侧置设备加注冷却液，对高压回路进行绝缘抽检和通电检测。'],
  ['QA-80','智驾标定·下线','智驾标定','ADAS & ROLL OFF','前视相机识别标定板，复核姿态后点亮车灯，驶离光廊。']
].map(([code,name,action,en,info],i)=>({code,name,action,en,info,i,no:'0'+(i+1),x:i*10-35}))
export const ZONES = ['全厂总览','双线主总装','电池垂直分装','跨线立体物流','AS/RS 立库','动力能源站','二层中控与计量','淋雨与斜列终检']
export const paints=['#067e9c','#323639','#813961','#278dad','#aaaeb6','#28537f','#522c69','#222837','#c7cacf','#e6e7e2','#165c71','#006888']
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x))
export const ease=x=>clamp(x)**2*(3-2*clamp(x))
export const span=(p,a,b)=>ease((p-a)/(b-a))
export const mix=(a,b,t)=>a+(b-a)*t
export const pad=(n,w=2)=>String(n).padStart(w,'0')
export const clock=(s,h=0)=>[pad((h+Math.floor(s/3600))%24),pad(Math.floor(s/60)%60),pad(Math.floor(s)%60)].join(':')
export const vin=(s,i=0,line=0)=>1000+s.cycle-i+line*800
export const serial=(s,i=0,line=0)=>'EV-'+pad(vin(s,i,line),6)
export function readLine(t,line=0,scenario=0){
  const elapsed=t+line*28
  const cycle=Math.floor(elapsed/TAKT)
  const phase=elapsed-TAKT*cycle
  const p=clamp((phase-4)/57)
  const travel=span(phase,62,75)
  const fault=scenario===1&&line===0
  const calibration=scenario===2&&line===0
  return {t,cycle,phase,p,travel,fault,calibration,line,
    status:phase<4?'RFID 锁止':phase>62?'移送交接':phase>59?'作业完成':'作业中',
    wip:STATIONS.length}
}
export const DETAILS={
  Pack:['800V 扁平动力电池包（含电芯模组）','纯电滑板底盘核心储能总成。8 组方形电芯模块通过高压母排连接，电池包在 CH-40 工位整体托举至车身底部。','带电容量|100 kWh · 8 模组','合装螺栓|16 点 · 115 N·m','热管理|底部液冷均温板'],
  Shield:['电池下护板','铝合金托盘包围电池底部，边框上的安装点与车身纵梁对准。','连接方式|周向螺栓','安装点|左右各 8 个','所在工位|CH-40'],
  Cooler:['蛇形液冷均温板','电芯下方的冷却流道将热量传递至整车热管理回路。','安装位置|模组底部','冷却方式|液冷','所在工位|CH-40'],
  DriveF:['前桥电驱总成','电机、减速器和功率控制模块集成在前桥，通过两侧半轴向前轮传递扭矩。','驱动形式|前后双电机','电气平台|800 V','峰值功率|165 kW'],
  DriveR:['后桥电驱总成','后驱动单元通过高压线束与电池包连接。与前桥共同形成双电机四驱系统。','驱动电机|永磁同步','电气平台|800 V','峰值功率|230 kW'],
  Seats:['前后座椅模块','座椅总成通过侧面门洞装入，座椅滑轨固定到底板横梁。','面料|浅色皮革','定位方式|滑轨定位','所在工位|TR-30'],
  Cockpit:['智能座舱与整车线束','座舱集成仪表板、中控显示器、方向盘与线束。线束装配完成后进行回路检测。','功能模块|双屏座舱','线束类型|高低压分路','所在工位|TR-20'],
  Glass:['全景天幕与前后风挡','涂胶完成后，双机械臂同步将曲面玻璃定位至车顶开口，保持压合。','材料|夹层玻璃','定位方式|视觉引导','所在工位|GL-50'],
  Shell:['涂装车身与承载结构','涂装车身进入总装线，底板提供座舱、座椅、电池包和驱动模块的定位基准。','结构|承载式车身','外廓长度|约 4.9 m','轴距|2,960 mm'],
  Wheel:['轮胎与合金轮辋','车轮与制动盘同轴定位，每个轮位配置一套五轴同步拧紧工具。','轮辋直径|20 英寸','轮位数量|4 组','所在工位|FN-60'],
  Door:['四门总成','拆下的车门在独立分装线上完成内饰装配，沿空中轨道返回并与原车配对。','识别方式|RFID 配对','拆门工位|TR-10','回装工位|FN-60']
}
