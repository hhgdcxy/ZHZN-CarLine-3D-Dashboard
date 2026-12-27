import {SLOT,colourAt,handover,TRANSFER} from './flow.js'
import {createCampus} from './campus.js'
import {Group} from 'three'
import {WHEEL,pattern,fastening} from './fastening.js'
import {readLine,paints,vin,STATIONS,clamp,span,mix} from './simulation.js'
const PI=Math.PI
const AXLES=[-1.48,1.48]
// The shield, tray and animated drive share a 2 × 8 bolt pattern in the Blender master.
export const PACK_HOLES=Array.from({length:16},(_,j)=>[-1.018+(j%8)*.291,j<8?-.788:.788])
export const LINES=[-6,7.5]
const headers=['#f16832','#f0c222','#138be0','#ff6f31','#1e93d3','#ffca1c','#ef6728','#ffbe12']
const precisionParts=new Set(['ChargeLead','ChargeStand','Operator','Technician','Crate','Truck','Forklift','AGVBase','AGVTray','Skid','Hanger','Fence','Conveyor','Cabinet','Seats','Cockpit','Shield','Cooler','Pack','DriveF','DriveR','Shell','DoorL0','DoorR0','DoorL1','DoorR1','Glass','RobotBase','RobotLink','RobotFore','RobotTool','Wheel','RobotSocket'])
function item(parent,asset,x=0,y=0,z=0,turn=0,paint=null){
  const o=new Group()
  o.name=asset||'Assembly'
  if(asset)o.userData.asset=asset
  o.userData.paint=paint
  o.position.set(x,y,z)
  o.rotation.z=turn
  parent.add(o)
  if(precisionParts.has(asset))o.userData.detail=item(o,'D_'+asset,0,0,0,0,paint)
  return o
}
const empty=(...a)=>item(a[0],null,...a.slice(1))
function sign(parent,style,text,x,y,z,w,h,turn=0){
  const o=empty(parent,x,y,z,turn)
  o.userData.sign={style,text,w,h}
  return o
}
function shade(parent,x,y,z,w,h){
  const o=empty(parent,x,y,z)
  o.userData.shadow=[w,h]
  return o
}
function part(parent,asset,x,y,z,turn=0,paint=null){
  const o=item(parent,asset,x,y,z,turn,paint)
  const dims={Operator:[.76,.68],Rack:[9.6,2.8],PartsRack:[9.6,2.8],HighBay:[10,3],Truck:[12,4.2],Cabinet:[2.42,1.32],Forklift:[4,2.3],Tug:[2.5,1.7],Packet:[4,2.8],Crate:[2.86,2.39],Feeder:[3.1,6.5],Stacker:[3.1,2]}
  if(dims[asset])shade(o,0,0,.044,...dims[asset])
  return o
}
function robot(parent,x,y,index,n){
  const dir=y<0?1:-1
  const socket=index===5
  const root=empty(parent,x,y,WHEEL.stand)
  shade(root,0,0,.01,1.73,1.72)
  const base=item(root,'RobotBase')
  const link=item(base,'RobotLink',0,0,.676)
  const fore=item(link,'RobotFore',0,0,1.22)
  const wrist=item(fore,socket?'RobotSocket':index===8?'SpotGun':'RobotTool',1.101,0,0)
  const spindles=socket?pattern.map(([a,b])=>item(wrist,'Spindle',WHEEL.driveStart,a,b)):[]
  wrist.rotation.order='YXZ'
  function pose(p,t){
    // Two-link inverse kinematics in the radial plane. The tool stays level at the hub.
    const approach=span(p,.03,.29)-span(p,.81,.988)
    const turn=p*PI*4+n*.86
    const work=socket?fastening(p):null
    const dx=socket?0:Math.cos(turn)*(.47+(.18*approach))
    const dist=socket?Math.abs(y)-work.toolTip-WHEEL.reach:mix(.46,1.35,approach)+.12*Math.sin(turn)
    const up=socket?WHEEL.conveyor+WHEEL.center-WHEEL.stand:index===4?1.89+.23*Math.cos(turn):1.34+.48*(1-approach)+.2*Math.sin(turn)
    solve(dx,dist*dir,up,socket?0:.3+.32*Math.sin(turn),socket?0:turn*.32)
    for(const spindle of spindles)spindle.rotation.x=work.angle
  }
  function solve(dx,dy,up,pitch=0,roll=0){
    const angle=Math.atan2(dy,dx)
    const h=Math.hypot(dy,dx)
    const dz=up-.676
    const a=1.22,b=1.101
    const d=clamp(Math.hypot(h,dz),.18,2.31)
    const elbow=Math.acos(clamp((a*a+b*b-d*d)/(2*a*b),-1,1))
    const shoulder=Math.atan2(dz,h)+Math.acos(clamp((a*a+d*d-b*b)/(2*a*d),-1,1))
    base.rotation.z=angle
    link.rotation.y=PI/2-shoulder
    fore.rotation.y=PI/2-elbow
    wrist.rotation.y=-link.rotation.y-fore.rotation.y+pitch
    wrist.rotation.x=roll
  }
  function aim(tx,ty,tz,reach){
    const dx=tx-root.position.x,dy=ty-root.position.y
    const factor=1-reach/Math.hypot(dx,dy)
    solve(dx*factor,dy*factor,tz-root.position.z)
  }
  return {root,pose,wrist,spindles,aim}
}
export function vehicle(parent,paint){
  const root=empty(parent)
  const bits={}
  const names=['Shell','DoorL0','DoorL1','DoorR0','DoorR1','Cockpit','Seats','Glass','Shield','Cooler','Pack','DriveF','DriveR']
  for(const n of names)bits[n]=item(root,n,0,0,0,0,paint)
  const wheels=[]
  for(const x of AXLES)for(const side of [-1,1]){
    const axle=empty(root,x,WHEEL.plane*side,WHEEL.center,side===1?0:PI)
    const w=item(axle,'Wheel')
    const bolts=pattern.map(([a,b])=>item(w,'HubBolt',a,WHEEL.seat,b))
    const brake=item(root,side>0?'BrakeL':'Brake',x,WHEEL.plane*side,WHEEL.center,side===1?0:PI)
    const disc=item(brake,'Disc')
    wheels.push({axle,w,side,bolts,brake,disc})
  }
  const anchors={...bits,Wheel:wheels[2].axle,Door:bits.DoorR0}
  function place(stage,p,travel,color,e=0){
    const mounted=k=>stage>k?1:stage<k?0:p
    const all=e>0
    const opened=span(mounted(0),.13,.74)-span(mounted(5),.25,.81)
    for(const k of names){
      const d=bits[k].userData
      d.paint=color
      if(d.detail)d.detail.userData.paint=color
    }
    const shell=bits.Shell
    shell.position.z=2.7*e
    for(const side of [1,-1])for(const j of [0,1]){
      const door=bits['Door'+(side>0?'L':'R')+j]
      door.visible=all||opened<.995
      door.position.set(0,side*(all?e*1.78:opened*1.086),all?5.06*e:.291*opened)
    }
    const interior=span(mounted(1),.04,.61)
    bits.Cockpit.visible=all||interior>0
    bits.Cockpit.position.set(.793*e,all?0:-1.81*(1-interior),all?3.927*e:.218*(1-interior))
    const seats=span(mounted(2),.043,.68)
    bits.Seats.visible=all||seats>0
    bits.Seats.position.set(-.207*e,all?0:1.88*(1-seats),all?3.979*e:.24*(1-seats))
    const under=span(mounted(3),.29,.656)
    const packShift=all?0:-(1-under)*.953
    for(const [k,lift] of [['Pack',.99],['Shield',.084],['Cooler',.54],['DriveR',1.599],['DriveF',1.599]]){
      bits[k].visible=all||mounted(3)>.232
      bits[k].position.z=all?e*lift:packShift
    }
    const glass=span(mounted(4),.071,.71)
    bits.Glass.visible=all||glass>0
    bits.Glass.position.z=all?5.345*e:1.492*(1-glass)
    const fit=fastening(all?1:mounted(5))
    for(const {axle,w,side,bolts,brake,disc} of wheels){
      brake.visible=bits.DriveF.visible
      brake.position.z=WHEEL.center+bits.DriveF.position.z
      axle.visible=all||stage>=5
      axle.position.y=side*(WHEEL.plane+(all?.895*e:fit.wheelGap))
      axle.position.z=WHEEL.center+1.441*e
      disc.rotation.y=w.rotation.y=side*(Math.max(0,stage-5)+travel)*10/WHEEL.center
      for(const bolt of bolts){
        bolt.position.y=WHEEL.seat+fit.protrusion
        bolt.rotation.y=-fit.angle
      }
    }
  }
  return {root,bits,anchors,wheels,place}
}
function assemblyCell(parent,st,line){
  const {i,x}=st,y=LINES[line]
  const root=empty(parent,x,y,0)
  const machinery=empty(root)
  const portal=item(machinery,'Portal',0,0,0,0,headers[i])
  item(machinery,'LineServices')
  const board=sign(machinery,'station',i,0,-3.026,5.171,3.69,.72)
  const status=sign(machinery,'status',i,0,-3.226,4.411,3.12,.553)
  item(machinery,i===3?'PitRollers':'Conveyor')
  shade(machinery,0,0,.033,13.3,4.38)
  for(let side of [-1,1]){
    for(const xx of [-2.5,2.5])item(machinery,'Fence',xx,side*3.656,0,side>0?PI:0)
  }
  const bots=[]
  if([0,1,2,4,5].includes(i)){
    for(let side of [-1,1])for(let at of (i===5?AXLES:[i===0?-.09:i===1?.689:i===2?-.578:.218])){
      bots.push(robot(machinery,at,(i===5?2.696:2.365)*side,i,bots.length))
    }
  }
  const heads=[]
  if([0,1,2].includes(i)){
    for(let side of [-1,1]){
      const trolley=item(machinery,'Crate',-2.946,side*2.415,0)
      trolley.scale.set(.67,.64,.592)
    }
  }
  const cradles=[]
  if(i===5){
    for(const side of [-1,1]){
      const turn=side<0?PI:0
      for(let j=0;j<3;j++){
        item(machinery,'Wheel',-4.055+j*.767,side*1.944,.372,turn)
        shade(machinery,-4.055+j*.767,side*1.944,.045,.85,.57)
      }
      for(const x of AXLES){
        const base=item(machinery,'HubSlide',x,0,0,turn)
        const carrier=item(base,'HubCarrier')
        const fingers=[item(carrier,'HubFork'),item(carrier,'HubFork')]
        cradles.push({base,carrier,fingers})
      }
    }
  }
  if(i===6){
    item(machinery,'EOL')
    for(const sign of [-1,1])heads.push(item(machinery,'TestHead',sign*2.097,.647,2.391))
  }
  if(i===7)item(machinery,'ADASCabin')
  const target=i===7?item(machinery,'Target',3.394,0,1.638):null
  const skid=i===3?item(machinery,'Skid'):null
  const tray=i===3?item(machinery,'AGVTray'):null
  const scissors=[],packTools=[]
  if(i===3){
    item(machinery,'AGVBase',0,0,-.16)
    for(const [x,y] of PACK_HOLES)packTools.push(item(tray,'TorqueSpindle',x,y,.13,0,'#eaad18'))
    item(machinery,'Hanger')
    for(let s of [-1,1])for(let j=0;j<2;j++)for(let a of [-1,1]){
      const bar=item(machinery,'Scissor',0,s*(.792+a*.055),.488)
      scissors.push({j,a,bar})
    }
  }
  const car=vehicle(root,paints[(line*4+i)%paints.length])
  const underCar=shade(root,0,0,.571,6.47,2.497)
  const halo=empty(root)
  halo.userData.ring=true
  halo.visible=false
  const scan=empty(machinery)
  scan.userData.scan=true
  const dockLamps=empty(machinery)
  dockLamps.userData.lamps=true
  function pose(s,explode=0,single=false){
    const {p,travel,t}=s
    const bad=i===3&&s.fault
    const calib=i===7&&s.calibration
    const q=p
    const dist=single?0:travel*10
    const rise=1.311*(span(q,.03,.221)-span(q,.841,.994))
    const yCar=WHEEL.conveyor+(i===3?rise:0)-(i===7?span(travel,.3,.7)*.56:0)
    for(let b of bots)b.pose(q,t)
    if(cradles.length){
      const {forkGap,release}=fastening(q)
      for(const {carrier,fingers} of cradles){
        carrier.position.y=WHEEL.plane+forkGap
        fingers[0].position.x=-(.304+.064*release)
        fingers[1].position.x=-fingers[0].position.x
      }
    }
    if(target){
      target.position.z=1.733+1.624*(1-span(q,0,.145)+span(q,.786,.983))
      target.rotation.z=calib?.109*Math.sin(s.motionTime*.92):0
      target.position.y=calib?.165*Math.cos(s.motionTime*1.18):0
    }
    for(const head of heads)head.position.z=2.839-1.45*(span(q,.035,.316)-span(q,.703,.964))
    if(skid){
      skid.position.z=yCar
      const lower=span(q,.839,.994)
      const lift=.48+.188*span(q,.045,.221)+.953*span(q,.29,.656)-1.141*lower
      tray.position.z=lift
      const dy=(lift-.386)/2
      for(const {j,a,bar} of scissors){
        bar.position.z=.262+(j+.5)*dy
        bar.rotation.y=a*Math.asin(dy/2.662)
      }
      const lock=span(q,.656,.748)
      const reach=.13+.215*(span(q,.061,.228)-span(q,.808,.839))
      for(const [index,head] of packTools.entries()){
        head.position.z=reach
        head.rotation.z=lock*Math.PI*8
        head.userData.alert=bad&&index===6
        head.userData.paint=lock>=1?'#29d793':'#ffd029'
      }
    }
    halo.visible=(bad||calib)&&explode<.04
    halo.position.z=.067
    halo.userData.alert=bad&&explode<.01
    portal.userData.alert=bad
    status.userData.alert=bad
    scan.visible=i===7&&q>.16&&q<.865
    scan.position.set(Math.sin(s.motionTime*1.38)*2.11,0,1.429)
    dockLamps.visible=i===7&&q>.642
    dockLamps.position.set(2.464+dist,0,yCar+.66)
    const colour=colourAt(s,i)
    car.root.userData.vin=vin(s,i,line)
    underCar.visible=explode<.01&&(i!==3||dist>2.5)
    underCar.position.set(dist,0,yCar+.014)
    car.root.position.set(dist,0,mix(yCar,.066,explode))
    car.place(i,q,single?0:travel,colour,explode)
    machinery.visible=explode<.04
    board.visible=true
    return car.root
  }
  return {root,machinery,car,bots,cradles,packTools,pose,portal,status,st,line}
}


// The same assembly tree is evaluated for interactive display and for the Blender master scene.
export function createLayout(){
  const root=new Group()
  const plant=empty(root), log=empty(root), arms=empty(root), rails=empty(root), roof=empty(root),walls=empty(root)
  const floor=item(root,'Floor')
  const deck=item(plant,'StationDeck'),table=item(plant,'InspectionDeck')
  const contact=shade(table,0,0,.012,5.85,3.851)
  item(walls,'Walls');item(walls,'WallServices')
  item(roof,'RoofEquipment');item(floor,'AisleMarks')
  item(roof,'Roof');item(roof,'Pillars')
  item(rails,'Overhead')
  item(log,'Tracks')
  sign(walls,'wall','LIANGYE AUTO · 04 EV FINAL ASSEMBLY',1,37.985,12.16,82.825,2.883)
  sign(walls,'sub','WAREHOUSE   ·   UTILITIES   ·   BATTERY MARRIAGE   ·   ADAS CALIBRATION',0,37.974,8.098,83.067,1.662)
  for(let [x,t] of [[-55,'POWER & UTILITIES'],[-24,'COCKPIT PREP'],[-1,'800V BATTERY MATRIX'],[24,'TIRE & TRIM FEEDER'],[57,'DISPATCH READY']]){
    sign(walls,'zone',t,x,37.841,5.661,18.18,1.562)
  }
  const cells=LINES.map((_,l)=>STATIONS.map(st=>assemblyCell(arms,st,l)))
  const moving=[],infeed=[]
  item(rails,'CraneRail')
  const crane=item(rails,'CraneTrolley',-4.965,0,9.141)
  moving.push(t=>{crane.position.y=3.28+18.81*Math.sin(t*.037)})
  for(let l=0;l<2;l++){
    const y=LINES[l]
    for(let i=0;i<4;i++)item(log,'Conveyor',-45-i*10,y,0)
    for(let i=0;i<8;i++){
      const x=-35+i*10
      const c=part(log,'Cabinet',x-3.57,y-4.891,0)
      if(l)c.rotation.z=PI
      if(i%2===0)part(log,'Operator',x-2.563,y-5.34,0,PI*.97)
      if(i%3===0)part(log,'Operator',x+1.47,y+4.758,0,-.089)
    }
    const portal=item(log,'SkidLiftFrame',TRANSFER.receive,y,0)
    sign(portal,'room',(l?'B':'A')+'   /   总装接车',0,-1.836,8.733,3.867,.421)
    const deck=item(portal,'SkidLiftDeck')
    for(let j=1;j<=-SLOT.inbound;j++){
      const product=vehicle(log)
      const u=shade(log,0,y,.037,6.3,2.576)
      const skid=j===-SLOT.inbound?item(product.root,'BodySkid'):null
      infeed.push({lane:l,slot:-j,product,skid,deck})
      moving.push((t,lines)=>{
        const s=lines[l]
        const motion=skid?handover(s):null
        const x=motion?motion.receiveX:-35-j*10+10*s.travel
        if(motion){
          deck.position.z=motion.receiveZ
          u.visible=motion.bodyInZ<1
        }
        product.root.position.set(x,y,motion?motion.bodyInZ:TRANSFER.low)
        product.root.userData.vin=vin(s,-j,l)
        product.place(-1,0,s.travel,colourAt(s,-j))
        u.position.x=x
      })
    }
    const dispatch=vehicle(log)
    const contact=shade(log,0,y,.039,6.26,2.61)
    moving.push((t,lines)=>{
      const s=lines[l],d=span(s.phase,0,41)
      dispatch.root.position.set(45+36*d,y,0)
      dispatch.root.visible=contact.visible=s.phase<41
      contact.position.x=dispatch.root.position.x
      dispatch.place(8,1,d*3.6,colourAt(s,8))
    })
    for(let j=0;j<5;j++){
      const skid=item(rails,'Carrier',0,y,6.12)
      item(skid,'DoorL0',.065,-.94,-1.223,0,paints[(j*4+l)%paints.length])
      item(skid,'DoorL1',.072,-.94,-1.223,0,paints[(j*4+l)%paints.length])
      moving.push(t=>{skid.position.x=-35+((t*.477+j*10)%50)})
    }
  }
  for(let j=-17;j<=17;j++)for(let side of [-1,1]){
    const x=j*4
    if([0,5,6,11,16,17].includes(Math.abs(j)))continue
    item(log,'Rail',x,-15.33+1.209*side,0)
  }
  for(const x of [-57,-42,-33,-26,-18,-6,7,11,23,34,52,64])part(log,'Operator',x,-13.117,0,PI+(x%4)*.326)
  for(const x of [-4,-24,16,32]){
    let cabin=part(log,'Cabinet',x,-11.223,0)
    cabin.scale.set(.741,.741,.862)
  }
  // Battery supply, glazing and wheel sequencers.
  for(let j=0;j<4;j++){
    const x=-34+20*j
    for(let s of [-1,1]){
      for(let k=0;k<2;k++)part(log,'Feeder',x+s*4.227,19.297+k*5,.02)
      for(let k=0;k<2;k++)part(log,j===3?'PartsRack':'Rack',x+4.873*s,29.194+k*4.683,.012)
      part(log,'Crate',x+s*7.161,21.187,.014)
      part(log,'Operator',x+s*6.29,16.987,.017,.32*s)
      part(log,'Cabinet',x+s*3.895,14.968,.023,.17*s)
      item(log,'Rail',x+s*6.28,14.949,0)
    }
    for(let s of [-1,1]){
      item(log,'Rail',x+s*7.57,25.741,0)
      item(log,'Rail',x+s*8.237,18.807,0,PI*.5)
    }
    const v=part(log,j===1?'Packet':'Tug',x,24,.039,PI*.5)
    moving.push(t=>{v.position.y=21.718+7.927*Math.sin(.13*t+j)})
    const onDeck=part(log,j<2?'Packet':'Pallet',x+4.227,21.22,.421,-PI*.5)
    moving.push(t=>{onDeck.position.y=21.476+3.256*Math.sin(t*.097+j*3)})
  }
  for(const x of [-29,16.5]){
    const lift=item(rails,'Pallet',x,0,7.339,PI*.5)
    moving.push(t=>{lift.position.y=2.715+17.013*Math.sin(.077*t+x)})
  }
  for(let i=0;i<3;i++){
    let x=-68+i*23
    const f=part(log,'Forklift',x,12.607,.042,0)
    moving.push(t=>{f.position.x=x+7.227*Math.sin(.095*t+i*1.3)})
  }
  for(let k=0;k<3;k++){
    const tug=part(log,'Tug',0,-12.277,.044)
    moving.push(t=>{tug.position.x=-72+(t*1.181+48*k)%144})
  }
  part(log,'Energy',-58,28,0)
  part(log,'Operator',-52,21,.025,2.35)
  part(log,'Forklift',-66,18,0,-.42)
  for(let i=0;i<4;i++){
    for(let j=0;j<5;j++)part(log,'HighBay',-75.61+j*7.718,-35.57+i*4.648,.012)
  }
  for(let j=0;j<3;j++){
    const tower=part(log,'Stacker',-60,-33.251+j*4.648,.012)
    moving.push(t=>{tower.position.x=-59.83+17.133*Math.sin(t*.109+j*2.304)})
  }
  item(log,'Banner',-60,-20.142,0,PI).scale.set(1.591,1,1.909)
  sign(log,'banner','AS/RS AUTOMATED HIGH BAY',-60,-20.073,8.658,31.459,2.439,PI)
  sign(log,'banner','AS/RS AUTOMATED HIGH BAY',-60,-20.211,8.658,31.459,2.439)
  for(let i=0;i<5;i++)for(let j=0;j<2;j++)part(log,'Crate',-32+3.85*i,-23.11-j*4.109,.031)
  for(const [x,y,a] of [[-36,-27,0],[-20,-32,-.421],[22,-29,.562],[34,-23,2.72],[52,18,-1.529]]){
    part(log,'Forklift',x,y,.038,a)
    part(log,'Operator',x+1.76,y+1.361,.04,-.4376)
  }
  part(log,'Control',0,-29,.026)
  sign(log,'room','CONTROL & METROLOGY',0,-24.438,3.323,10.049,.439,PI)
  for(let x of [-7.48,2.596,7.48])part(log,'Technician',x,-30.34,3.59)
  for(let x of [-7.483,-2.596,2.596,7.483])for(let y of [-2.143,1.728])item(log,'Monitor',x,-29+y,4.704)
  item(log,'Metrology',0,-29,4.846)
  for(let j=0;j<3;j++)for(let k=0;k<2;k++)part(log,'Rack',17+8.221*k,-34+j*5.413,.014)
  for(let x of [44,54,64]){
    const stand=empty(log,x,-27,.025,x===44?0:-PI/8)
    part(stand,x===44?'Rain':'Alignment',0,0,0)
    if(x===44){
      const rain=empty(stand)
      rain.userData.rain=true
    }
    const parked=vehicle(stand)
    parked.place(8,1,0,x===44?paints[1]:x===54?paints[6]:paints[0])
    parked.root.position.set(0,0,.185)
    parked.root.rotation.z=-PI/2
    shade(stand,0,0,.192,2.899,5.84)
    part(log,'Operator',x+3.311,-26.75,.034,-1.3)
    part(log,'Cabinet',x+2.95,-28.53,.019,.344)
  }
  item(log,'Banner',54,-32.19,0,PI)
  sign(log,'banner','EOL & BODY INSPECTION',54,-32.119,4.534,19.834,1.32,PI)
  sign(log,'banner','EOL & BODY INSPECTION',54,-32.26,4.534,19.834,1.32)
  for(let y of [20.385,25.803,31.62]){
    part(log,'Truck',70,y,.013)
    part(log,'PartsRack',50,y,.014)
    for(let k=0;k<3;k++)part(log,'Crate',57+3.11*k,y,.034)
  }
  const campus=createCampus(root,{empty,item,shade,sign,part,robot,vehicle})
  function update(t,opt={}){
    const {scenario=0,single=false,selected=0,selectedLine=0,explode=0,levels=[0,0,0,0],roofOn=false}=opt
    const lines=[readLine(opt.hold??t,0,scenario),readLine(t,1)]
    for(const s of lines){
      s.motionTime=t
      s.hold=!!(s.fault||s.calibration)
    }
    campus.update(t,lines,opt)
    const outside=campus.root.visible
    const closed=outside&&campus.covers[4].visible&&!opt.snapshot
    floor.visible=!single
    plant.visible=single
    if(single){
      plant.position.set(STATIONS[selected].x,LINES[selectedLine],0)
      deck.visible=explode<.04
      table.visible=!deck.visible
    }
    walls.visible=!(single||explode>0)
    arms.visible=!closed
    log.visible=rails.visible=walls.visible&&!closed
    log.position.z=levels[1]*12.3
    rails.position.z=levels[2]*19
    walls.position.z=levels[1]*7.9
    walls.position.y=levels[1]*5.8
    roof.position.z=levels[3]*23
    roof.visible=!single&&(outside?campus.covers[4].visible:roofOn)
    arms.position.z=levels[0]*3.5
    for(const [l,row] of cells.entries()){
      for(const c of row){
        const focus=c.st.i===selected&&l===selectedLine
        c.root.visible=!single||focus
        if(c.root.visible&&arms.visible)c.pose(lines[l],focus?explode:0,single)
      }
    }
    if(log.visible)for(const fn of moving)fn(t,lines)
    return lines[selectedLine]
  }
  return {root,plant,floor,log,arms,rails,roof,walls,cells,campus,infeed,update}
}
