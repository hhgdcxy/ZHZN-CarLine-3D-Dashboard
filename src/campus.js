import {SLOT,colourOf,handover} from './flow.js'
import {stationPower,chargeStatus} from './charging.js'
import {createProcesses} from './process.js'
import {Vector3} from 'three'
import {SECTORS,HALLS,sectorAnchor,slotInUse,chargeConnected,chargingRows,chargingBay,carparkRows,outboundY,trackStart} from './campusPlan.js'
import {lapPoint,rectangleRoute,mod} from './routes.js'
import {paints,span,vin,TAKT} from './simulation.js'
import {WHEEL} from './fastening.js'
const PI=Math.PI
const stockColors=['#e6e9e7','#c1dce1','#4f626d','#172737','#00658b','#eff0ed','#b7bec2','#e8e8e2','#146e74','#1f3649','#546280','#d1baba','#dedbd1','#316fa2','#712843']
const stockColor=i=>stockColors[mod(Math.floor(i*11+i*i*.337),stockColors.length)]
export function createCampus(parent,kit){
  const {item,empty,shade,part,sign,vehicle}=kit
  const root=empty(parent)
  root.name='EV Campus'
  root.visible=false
  const groups=new Map([[root,'08 · 厂区道路与景观']])
  function region(name,x=0,y=0){
    const node=empty(root,x,y)
    groups.set(node,name)
    return node
  }
  const anchors=[],zones={},covers=[],insides=[],operations=[],testCars=[],panels=[],charging=[]
  function pv(parent,x,y,z){
    const pv=item(parent,'PVTable',x,y,z)
    panels.push(pv)
    return pv
  }
  item(root,'CampusGround')
  shade(root,0,0,-2.887,664,462)
  for(let i=1;i<SECTORS.length;i++){
    anchors[i]=empty(root,...sectorAnchor(i))
  }
  const escape=region('09 · 南侧试车环道')
  item(escape,'ProvingLoop')
  for(const s of [-1,1])sign(escape,'room','EV   /   DYNAMIC TEST',s*.538,-117,5.343,9.847,.616,s*PI/2)
  for(const i of HALLS){
    const {label,name,en,accent,bounds:[x,y]}=SECTORS[i]
    const bay=region('1'+(i<4?i-1:3)+' · '+name,x,y)
    zones[i]=bay
    item(bay,'ShopShell',0,0,0,0,accent)
    sign(bay,'hall',label+'   /   '+name+'     '+en,0,26.363,10.418,41.368,2.343)
    const cover=covers[i]=empty(bay)
    groups.set(cover,'外立面 · '+label+' '+name)
    item(cover,'ShopCover',0,0,0,0,accent)
    sign(cover,'number',label,-16.195,-28.176,10.276,5.3,3.52)
    sign(cover,'hall',name+'   /   '+en,.18,-28.093,10.211,23.94,2.839)
    for(let j=-2;j<=2;j++)for(const b of [-1,1]){
      pv(cover,16.42*j,b*6.234,13.48)
      pv(cover,16.42*j,b*12.102,13.48)
    }
    for(const s of [-1,1])for(const x of [-33,-17,0,17,33])item(cover,'RoofChiller',x,s*23.02,13.5)
    const inside=insides[i]=empty(bay)
    for(const s of [-1,1]){
      part(inside,'Operator',-4.65,15.514*s,.033,.3*s)
      part(inside,'Operator',17.62,15.27*s,.033,.53)
      for(const x of [-28,-14,0,14,28]){
        const rail=item(inside,'Rail',x,s*14.283,0)
        rail.scale.x=2.94
        part(inside,'Cabinet',x-4,s*13.519,.024,s===1?PI:0)
      }
    }
  }
  const outside=region('14 · 总装外立面')
  covers[4]=outside
  item(outside,'AssemblyFront',0,0,0,0,SECTORS[4].accent)
  sign(outside,'number','04',-24.314,-43.347,11.58,6.46,3.596)
  sign(outside,'hall','纯电总装车间   /   FINAL ASSEMBLY',-.59,-43.274,11.475,36.655,2.788)
  for(const y of [-25.77,-8.59,8.59,25.77])for(let i=-4;i<=4;i++)pv(outside,i*17.47,y,14.376)

  // Guard houses, lighting and the tree belts are shared by the aerial and close views.
  const gates=[],trucks=[]
  for(const s of [-1,1]){
    const gate=item(root,'SecurityGate',s*184,-53,0)
    for(const k of [-1,1]){
      sign(gate,'room','EV   /   LOGISTICS',k*3.26,0,5.364,11.442,.612,k*PI/2)
      const boom=item(gate,'EntryBarrier',2.823*k,.21*k,1.538,k<0?PI:0)
      gates.push({boom,x:s*184+2.823*k,side:k})
    }
  }
  let spec=0
  function tree(x,y,h=1,kind=null){
    const k=++spec
    const plant=item(root,kind||(k%5===0?'Evergreen':'AvenueTree'),x,y,.143,k*2.437)
    const sc=h*(.91+.146*Math.sin(k*4.22))
    plant.scale.set(sc,sc,sc*(1+.096*Math.cos(k*1.553)))
    shade(plant,0,0,.041,5.512,4.9)
  }
  for(const x of [-58,-21,21,58]){
    for(const v of [-13,-6.1,0,6.1,13]){
      tree(x+v,-43.34,.788)
      tree(x+v,44.49,1.024)
    }
  }
  for(const x of [-134,-30,74]){
    for(const s of [-1,1]){
      for(const v of [-11,-4,4,11])tree(x+s*23+v,67.15,.868)
    }
    for(let i=-5;i<=5;i++)tree(x+i*6.91,129.26,.946)
  }
  for(let i=-6;i<=6;i++)for(const s of [-1,1])tree(-145+i*6.311,s*38.46,.942)
  for(const s of [-1,1]){
    for(let j=0;j<20;j++)tree(s*209.21,-34+j*8.393,.927,'Evergreen')
    for(let j=0;j<9;j++){
      tree(s*201,-73.241-j*6.441,1.491)
      tree(s*188.357,-77.276-j*5.724,1.134)
    }
    for(let j=0;j<15;j++)tree(s*(9.5+12.688*j),-132.343,1+.157*Math.sin(j))
    for(let j=0;j<8;j++)tree(s*(35+j*21.45),-65.2,.69,'Hedge')
    for(let j=0;j<6;j++)tree(s*(44+j*16.517),-96,.935,'Hedge')
    for(const x of [-165,-109,-76,-37,0,37,76,109,159,193])item(root,'StreetLight',x,s<0?-60.22:48.94,0,0)
  }
  for(const x of [-188,-90.51,14.847,118.729,194.46]){
    for(const y of [73,97,121])item(root,'StreetLight',x,y,0,PI/2)
  }
  for(const x of [-180,-127,-72,-18,34,86,144,181])item(root,'StreetLight',x,-126.43,0)
  // A continuous, two-lane proving loop. Each vehicle drives its own tyres from distance travelled.
  for(let i=0;i<4;i++){
    const lane=i%2,offset=trackStart+(i===1?22:i===2?43:i===3?64:0)
    const car=vehicle(escape)
    car.place(8,1,0,paints[[0,9,6,8][i]])
    const base=shade(car.root,0,0,.022,6.535,2.677)
    const entry={car,lane,offset,base}
    testCars.push(entry)
    operations.push(t=>{
      const p=lapPoint(t+offset,lane)
      entry.pose=p
      car.root.position.set(p.x,p.y,.004)
      car.root.rotation.z=p.yaw
      for(const {axle,w,side,disc,brake} of car.wheels){
        const steer=axle.position.x>0?p.steer:0
        axle.rotation.z=brake.rotation.z=(side<0?PI:0)+steer
        disc.rotation.y=w.rotation.y=side*p.odometer/WHEEL.center
      }
    })
  }
  // Delivery aprons, stationary stock and transporter decks.
  const staticCars=[]
  function parked(parent,x,y,z,yaw,n,cast=true){
    const body=item(parent,'StockEV',x,y,z,yaw,stockColor(n))
    if(cast)shade(parent,x,y,z+.047,6.4,2.76).rotation.z=yaw
    staticCars.push({body,colour:stockColor(n),yaw:yaw+parent.rotation.z,point:body.getWorldPosition(new Vector3())})
    return body
  }
  const lot=region('15 · 充电与待发车场')
  const carriers=region('16 · 装车与配送')
  item(carriers,'OutboundLot')
  sign(carriers,'room','车辆发运   /   DISPATCH',185.311,-39.072,2.854,5.624,.527)
  const occupancy={queued:0,spaces:0,loaded:0,capacity:0,charge:0}
  const decks=[]
  for(const [row,y] of carparkRows.entries()){
    for(let i=0;i<20;i++){
      const x=106.11+i*3.2
      item(lot,'LotSpace',x,y,0)
      occupancy.spaces++
      if(!slotInUse(row,i))continue
      parked(lot,x,y-.1,.015,PI/2,row*20+i+66)
      occupancy.queued++
    }
    for(const x of [103.37,169.5])item(lot,'StreetLight',x,y+1.723,0,PI/2)
  }
  for(const [row,y] of chargingRows.entries()){
    for(let j=0;j<4;j++){
      const x=112.51+16*j
      const canopy=item(lot,'ChargeShelter',x,y,0)
      pv(canopy,0,0,3.856)
      sign(canopy,'room','DC  /  '+(row?'B':'A')+'0'+(j+1)+'     CHARGING',0,-2.933,3.602,10.854,.396)
    }
    for(let i=0;i<20;i++){
      const n=row*20+i,on=chargeConnected(n)
      const [x]=chargingBay(n)
      item(lot,'LotSpace',x,y,.001)
      const pedestal=item(lot,'ChargeStand',x,y)
      const display=sign(pedestal,'charger',n,0,3.136,1.192,.468,.329)
      let lead=null
      if(on){
        occupancy.charge++
        // Reverse into the bay. The charge inlet is on the rear right quarter panel.
        parked(lot,x,y,.017,-PI/2,130+n)
        lead=item(lot,'ChargeLead',x,y,0,0,stockColor(130+n))
      }
      charging.push({n,on,pedestal,lead,display})
      operations.push(t=>{
        const reading=on?stationPower(t,n):null
        const {color}=chargeStatus(reading)
        pedestal.userData.paint=color
        if(lead)lead.userData.paint=color // The separate flap retains the car's paint.
        display.userData.reading=reading
      })
    }
  }
  for(const [i,y] of outboundY.entries()){
    const tractor=item(carriers,'Hauler',180,y,0,PI/2,['#146b98','#ea772d','#17898f'][i])
    const deck={tractor,capacity:0,loaded:0}
    decks.push(deck)
    shade(tractor,1.418,0,.044,23.654,4.25)
    for(const z of [1.085,3.199])for(const x of [-5.25,0,5.25]){
      occupancy.capacity++
      deck.capacity++
      if(i===2&&z>2&&x<=0)continue
      parked(tractor,x,0,z,0,108+occupancy.loaded,false)
      occupancy.loaded++
      deck.loaded++
    }
    part(carriers,'Operator',177.211,y+2.68,0,-.96)
    part(carriers,'Operator',182.46,y-7.5,0,.78)
    for(const s of [-1,1]){
      for(const j of [-1,0,1])item(carriers,'Rail',180+3.899*s,y+j*5.838,0,PI*.5)
      part(carriers,'Crate',189.258,y+2.67*s,0)
    }
  }
  // Use a fixed-size pool for close-ups, independent of how many spaces the lot has.
  // Static poses are given in Blender coordinates, before the display root rotates to Y-up.
  const pool=Array.from({length:10},()=>{
    const car=vehicle(root)
    car.root.visible=false
    return car
  })
  const nearby=[]
  function refine(eye,quality){
    if(!root.visible)return
    nearby.length=0
    for(const p of staticCars){
      p.body.visible=true
      const v=p.point
      p.d2=(v.x-eye.x)**2+(v.y+eye.z)**2+(v.z-eye.y)**2
      if(p.d2<[13,19,26][quality]**2)nearby.push(p)
    }
    nearby.sort((a,b)=>a.d2-b.d2)
    for(const [i,c] of pool.entries()){
      const target=i<[2,5,10][quality]&&nearby[i]
      c.root.visible=!!target
      if(!target)continue
      target.body.visible=false
      if(c.target===target)continue
      c.target=target
      c.place(8,1,0,target.colour)
      c.root.position.copy(target.point)
      c.root.rotation.z=target.yaw
      c.root.updateMatrixWorld(true)
    }
  }
  for(const side of [-1,1]){
    const belt=side<0?rectangleRoute(-204.84,204.84,-55.83,141.81,11.85):rectangleRoute(-199.16,199.16,-50.17,136.17,9.34)
    const count=side<0?7:4
    for(let i=0;i<count;i++){
      const truck=part(carriers,'Truck',0,0,.019)
      trucks.push({truck,side})
      operations.push(t=>{
        const p=belt.pose((i+.134)*belt.length/count-side*3.786*t)
        truck.position.set(p.x,p.y,.019)
        truck.rotation.z=p.yaw+(side>0?PI:0)
      })
    }
  }
  operations.push(()=>{
    for(const {boom,x,side} of gates){
      let gap=30
      for(const m of trucks){
        if(m.side===side&&m.truck.position.y<-47)gap=Math.min(gap,Math.abs(m.truck.position.x-x))
      }
      boom.rotation.x=side*(1-span(gap,9.43,17.6))*1.489
    }
  })
  const power=region('17 · 能源中心',164,98)
  item(power,'UtilityPad')
  part(power,'Energy',-14.37,12.63,.126)
  for(const x of [6.524,20.823]){
    const station=item(power,'CoolingCell',x,12.16,.142)
    const rotor=item(station,'CoolingFan',0,0,7.317)
    operations.push(t=>{rotor.rotation.z=.673*t+x})
  }
  for(let j=0;j<4;j++)for(const s of [-1,1]){
    item(power,'GridBattery',(j-1.5)*13.569,-17.241+s*3.971,.141,0,j<2?'#20b394':'#269ad2')
    if(j!==0)part(power,'Operator',(j-1.5)*13.569,-11.31,.145,.432)
  }
  for(const s of [-1,1])sign(power,'room',s<0?'ESS   /   储能站':'COOLING   /   冷却水站',s*21.888,-26.943,1.931,10.336,.993)
  const bridges=region('18 · 跨厂输送连廊')
  const routes=[],observationPanels=[]
  function skywalk(x,y,length,yaw,lane,firstSlot,kind,tint){
    const hall=empty(bridges,x,y,0,yaw)
    const front=empty(hall)
    if(firstSlot===SLOT.bridge){
      observationPanels.push({front,lane})
      groups.set(front,'外立面 · 总装接车连廊')
    }
    const spanCount=Math.round(length/16)
    for(let j=0;j<spanCount;j++){
      const unit=length/spanCount
      const at=unit*(j+.5)-length/2
      item(hall,'SkyBridge',at,0,0).scale.x=unit/16
      item(front,'BridgeFront',at,0,0,0,tint).scale.x=unit/16
      item(hall,'BridgeBack',at,0,0,0,tint).scale.x=unit/16
    }
    for(const s of [-1,1])item(hall,'BridgePier',s*(length*.5-.744),0,0)
    if(length>35)for(const x of [-16.48,16.48])item(hall,'BridgePier',x,0,0)
    if(kind!=='floor')sign(front,'room',kind==='body'?'BIW   /   焊装转运':'PBS   /   涂装车身',0,-2.271,9.228,9.142,.447)
    for(let j=0;j<spanCount;j++){
      const conveyor=empty(hall,0,0,6.617)
      const modules=kind==='floor'?['StampedFloor']:['BodySkid','BodyFloor','BodyFrame',...(kind==='paint'?['BareSkins']:[])]
      const product=modules.map(name=>item(conveyor,name,0,0,0,0,'#c1cad0'))
      const slot=firstSlot+j
      operations.push((_,lines)=>{
        const s=lines[lane]
        const n=vin(s,slot,lane)
        conveyor.userData.vin=n
        conveyor.position.x=slot===SLOT.bridge?handover(s).bridgeX-x:length*((j+s.phase/TAKT)/spanCount-.5)
        if(kind==='paint')for(const m of product)m.userData.paint=colourOf(n)
      })
      routes.push({conveyor,lane,kind,slot,product})
    }
  }
  for(let l=0;l<2;l++){
    skywalk(22,l?106:90,16.3,PI,l,SLOT.floor,'floor','#ffc938')
    skywalk(-82,l?106:90,16.3,PI,l,SLOT.whiteBridge,'body','#ff6933')
    skywalk(l?-137:-160,49.11,44.64,-PI/2,l,SLOT.paintBridge,'paint','#3cb39e')
    skywalk(-93.79,l?7.5:-6,15.479,0,l,SLOT.bridge,'paint','#f8bd17')
  }
  const process=createProcesses(insides,kit)
  function update(t,lines,opt={}){
    const index=opt.campus??-1
    root.visible=index>=0&&!opt.single
    if(!root.visible)return
    for(const {front,lane} of observationPanels)front.visible=!(opt.transfer&&lane===opt.selectedLine)
    for(const i of [...HALLS,4]){
      const paired=opt.transfer&&(i===4||i===5)
      const closed=opt.snapshot||!!opt.roofOn||(!paired&&index!==i&&index!==0)
      covers[i].visible=closed
      if(insides[i])insides[i].visible=opt.snapshot||!closed
    }
    for(const op of operations)op(t,lines,opt)
    process.update(t,lines)
  }
  return {root,process,groups,anchors,zones,covers,insides,panels,occupancy,carriers:decks,testCars,charging,staticCars,pool,gates,trucks,routes,observationPanels,refine,update}
}
