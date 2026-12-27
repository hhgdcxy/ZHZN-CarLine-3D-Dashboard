import {mix,span,clamp,paints,TAKT,pad,vin} from './simulation.js'
import {SLOT,colourAt,colourOf,handover,TRANSFER,upstream,PAINT_LEVEL} from './flow.js'
import {mod} from './routes.js'
import {createPowerlines,powerReadings} from './powerline.js'
import {inspection,rackMap,rackPose,stocked} from './equipment.js'
const PI=Math.PI
const metal='#bac9d0'
const undercoat='#c8c6bc'
const TOP=1.752
const pressStroke=2.1
export const rackCutaway=opt=>opt.campus===5&&opt.shopStep>=0&&opt.shopStep<2&&opt.view==='3d'&&!opt.roofOn
export const pressCycle=15
export function pressPose(t,lane=0){
  const phase=+mod(t+lane*7.5,pressCycle).toFixed(8)%pressCycle
  const p=phase/pressCycle
  const closure=span(p,.076,.267)-span(p,.357,.543)
  const travel=span(p,.584,.952)
  const name=p<.076?'板件定位':p<.267?'滑块下行':p<.357?'闭模保压':p<.543?'开模回升':p<.584?'取件确认':p<.952?'同步送料':'定位复核'
  const lift=pressStroke*(1-closure)
  const blade=span(phase,3.6,4.6)-span(phase,5,6)
  return {phase,closure,travel,lift,name,blade,slide:TOP+.220+lift,formed:p>=.241}
}
const weldStart=.138,weldEnd=.793,pulseOn=.234,pulseOff=.352
export const E_POINTS=7
const weldOffset=(id,hand,side)=>(id%3)*.017+(side>0?.016:0)+(hand>0?.011:0)
export function weldPoint(id,n){
  const gun=Math.floor(n/E_POINTS),index=n%E_POINTS
  const hand=gun%2?1:-1,side=gun<2?-1:1
  const pitch=(weldEnd-weldStart)/E_POINTS
  const p0=weldStart+weldOffset(id,hand,side)+index*pitch
  const p=p0+(pulseOn+pulseOff)*.5*pitch
  return {gun,index,hand,side,phase:4+p*57,finished:4+(p0+pulseOff*pitch)*57,pose:weldPose(p,id,hand,side)}
}
export function weldPose(p,id,hand,side){
  // Each cap pair straddles the horizontal sill flange at z=.209 in the body frame.
  const offset=weldOffset(id,hand,side)
  const approach=span(p,.022,.115)-span(p,.862,.969)
  const u=clamp((p-offset-weldStart)/(weldEnd-weldStart))*E_POINTS
  const point=Math.min(E_POINTS-1,Math.floor(u))
  const local=u-point
  const f=span(local,.761,.904)
  const clampOn=span(local,.034,.21)-span(local,.482,.66)
  const active=u>0&&u<E_POINTS
  const fire=active&&local>pulseOn&&local<pulseOff
  // The tool withdraws transversely between points. It never slides along a closed flange.
  const retreat=.124*(span(local,.661,.76)-span(local,.912,.998))
  const target=hand*(.075+.15*(point+Math.min(1,E_POINTS-point-1)*f))
  const x=mix(hand*.621,target,approach)
  const y=side*mix(1.789,.995+retreat,approach)
  // Lower while clear of the outer flange, and pull away before lifting.
  const z=mix(1.561,.56+.209,span(p,.022,.09)-span(p,.89,.969))
  const count=point+(local>=pulseOff?1:0)
  return {target,x,y,z,fire,active,count,opening:.091*(1-clampOn),clampOn,point,approach}
}
export function paintPass(p){
  const prime=span(p,.046,.218)
  const fill=span(p,.281,.781)
  const edge=mix(-2.648,2.648,fill)
  const x=p<.246?mix(2.648,-2.648,prime):edge
  const spraying=p>.281&&p<.781
  const label=p<.046?'定位':p<.218?'吹扫除尘':p<.281?'喷头准备':p<.781?'色漆喷涂':p<.914?'流平静置':'等待移送'
  return {x,edge,spraying,label,coverage:clamp((edge+2.334)/4.668)}
}
function body(kit,parent,colour=metal,outer=false){
  const {empty,item}=kit
  const root=empty(parent)
  const skid=item(root,'BodySkid')
  const floor=item(root,'BodyFloor',0,0,0,0,colour)
  const frame=item(root,'BodyFrame',0,0,0,0,colour)
  const skins=outer?item(root,'BareSkins',0,0,0,0,colour):null
  const coat=(tint,edge=3)=>{
    for(const node of [floor,frame,skins])if(node){
      node.userData.paint=tint
      node.userData.edge=edge
    }
  }
  return {root,skid,floor,frame,skins,coat}
}
export function createProcesses(rooms,kit){
  const {item,empty,sign,part,shade,robot}=kit
  const updates={1:[],2:[],3:[],5:[],10:[],11:[]}
  const powerlines=createPowerlines(rooms,kit,updates)
  const pressLines=[],weldCells=[],booths=[],inspectionBars=[],racks=[],stackers=[],products=[]
  function highTrack(row,x1,y1,x2,y2,height=PAINT_LEVEL){
    const dx=x2-x1,dy=y2-y1
    const count=Math.ceil(Math.hypot(dx,dy)/4.4)
    for(let j=0;j<count;j++){
      const f=(j+.5)/count
      const parts=['ElevatedRolls']
      if(height===PAINT_LEVEL)parts.push('GalleryTies')
      else if(Math.abs(dx)>4)parts.push('GalleryPiers')
      for(const name of parts){
        item(row,name,x1+f*dx,y1+f*dy,height,Math.atan2(dy,dx)).scale.x=Math.hypot(dx,dy)/(4*count)
      }
    }
  }
  function liftAt(row,x,lane,id,key,label,high=false){
    const frame=item(row,'SkidLiftFrame',x)
    if(high)frame.scale.z=(PAINT_LEVEL+2.61)/9.22
    const roller=item(row,'SkidLiftDeck',x)
    sign(row,'room',(lane?'B':'A')+'   /   '+label,x,-1.836,8.733*frame.scale.z,3.94,.43)
    updates[id].push((_,lines)=>{roller.position.z=upstream(lines[lane])[key]})
  }
  function paintTurn(row,lane,id){
    const outgoing=id===3
    if(!outgoing){
      const gallery=empty(row)
      updates[id].push((_,lines,opt)=>{gallery.visible=!rackCutaway(opt)})
      row=gallery
    }
    const x=(lane?-137:-160)+(outgoing?134:145)
    const y=outgoing?71.43-(lane?106:90):26.79-(lane?7.5:-6)
    const slewingLift=!outgoing&&lane
    highTrack(row,-37.03,0,x-2.745,0,slewingLift?TRANSFER.top:PAINT_LEVEL)
    highTrack(row,x,Math.sign(y)*2.745,x,y)
    const bearing=item(row,'TurnBearing',x,0,PAINT_LEVEL)
    const table=item(bearing,'TurnCassette')
    const shafts=slewingLift?item(row,'TurnRams',x,0,TRANSFER.top-.83):null
    if(slewingLift)item(row,'TurnStand',x)
    else item(row,'TurnSuspension',x,0,PAINT_LEVEL)
    updates[id].push((_,lines)=>{
      const u=upstream(lines[lane])
      bearing.position.z=slewingLift?u.elbowZ:PAINT_LEVEL
      if(shafts)shafts.scale.z=bearing.position.z-.762-shafts.position.z
      table.rotation.z=outgoing?u.turnOut:u.turnIn
    })
  }
  function ends(row,lane,id){
    for(let j=-3;j<=3;j++)item(row,'Conveyor',j*10)
    for(const side of [-1,1])item(row,'Conveyor',side*36.02).scale.x=.21
    if(id===5){
      liftAt(row,-40,lane,id,'bufferZ','涂装接车',!lane)
      paintTurn(row,lane,id)
      return
    }
    liftAt(row,40,lane,id,'inboundZ',id===2?'板件接收':'白车身接收')
    highTrack(row,42.97,0,43.86,0,TRANSFER.top)
    liftAt(row,-40,lane,id,id===2?'weldDeck':'paintDeck',id===2?'焊装出库':'涂装出库',id===3)
    if(id===3)paintTurn(row,lane,id)
    else highTrack(row,-43.86,0,-42.97,0,TRANSFER.top)
  }
  function placeBody(root,s,id,i,x){
    if(i>0&&i<4){
      root.position.set(x-20*s.travel,0,TRANSFER.low)
      return
    }
    const u=upstream(s)
    const [wx,wy,z,yaw]=id===2?(i?u.fromWeld:u.toWeld):(i?u.fromPaint:u.toPaint)
    root.position.set(wx+(id===2?30:134),wy-(s.line?106:90),z)
    root.rotation.z=yaw
  }
  function pressLine(lane){
    const room=rooms[1]
    const row=empty(room,0,lane?8:-8)
    const coil=item(row,'SteelCoil',37.7,0,2.392)
    const reel=item(row,'Decoiler',37.7,0,0,0,'#f5ad24')
    const knife=item(reel,'CoilKnife')
    const side=lane?1:-1
    liftAt(row,-40.77,lane,1,'coilDeck','批次送料')
    highTrack(row,-43.86,0,-43.74,0,TRANSFER.top)
    item(row,'SheetPocket',-35.18,2.09*side,0,lane?0:PI)
    for(const [x,w] of [[28.06,10.18],[9,8.37],[-9,8.37],[-30.39,14.8]]){
      item(row,'FeedRolls',x,0,0).scale.x=w/10
    }
    const machines=[]
    for(const [i,x] of [18,0,-18].entries()){
      const bed=item(row,'PressBed',x,0,0,0,'#ffbd17')
      const ram=item(bed,'PressSlide',0,0,0,0,'#f6a91d')
      item(ram,'PressInsert')
      sign(bed,'room','P-0'+(i+1)+'   /   '+['拉延','修边','整形'][i],0,-3.623,7.917,5.45,.716)
      shade(bed,0,0,.036,13.604,9.884)
      machines.push(ram)
    }
    for(const y of [-4.252,4.252]){
      for(const x of [-38,-33,-28,-23,-18,-13,-8,-3,2,7,12,17,22,27,32,37]){
        if(x===2||x===-18||x===17||(x<=-33&&y*side>0))continue
        item(row,'Fence',x,y,0,y>0?PI:0)
      }
    }
    const sheets=[]
    for(const [i,x] of [30.3,18,0,-18,-35.18].entries()){
      const blank=i<2?item(row,'SteelBlank'):null
      const formed=i>0?item(row,'StampedFloor'):null
      const next=[18,0,-18,-35.18,-35.18][i]
      sheets.push({blank,formed,x,next})
    }
    const line={row,coil,machines,sheets,knife}
    pressLines.push(line)
    updates[1].push(t=>{
      const k=pressPose(t,lane)
      knife.position.z=-.062*k.blade
      const cycle=Math.floor((t+7.5*lane)/pressCycle)
      coil.rotation.y=-(cycle+k.travel)*4.65/1.618
      for(const m of machines)m.position.z=k.slide
      for(const [i,s] of sheets.entries()){
        const x=mix(s.x,s.next,k.travel)
        if(s.blank){
          s.blank.visible=i===0||!k.formed
          s.blank.position.set(x,0,TOP)
        }
        if(s.formed){
          s.formed.visible=i!==1||k.formed
          const divert=i===4?span(k.phase,4.6,11.69):0
          s.formed.position.set(x,side*5.44*divert,TOP-(i===4?1.19*span(k.phase,11.76,14.93):0))
          s.formed.scale.z=i===1?.16+.84*span(k.phase/pressCycle,.241,.267):1
        }
      }
    })
    for(let i=0;i<4;i++){
      const s=lane?1:-1
      item(room,'BlankStack',-37+i*6.42,s*21.424,0)
      item(room,'SteelCoil',15+i*6.013,s*21.55,1.654)
    }
    part(room,'Forklift',-7.291,lane?21.49:-21.49,.028,lane?PI:0)
  }
  function weldLine(lane){
    const room=rooms[2]
    const y=lane?8:-8
    const row=empty(room,0,y)
    ends(row,lane,2)
    for(let i=-3;i<=3;i++){
      if(i%2===0)continue
      for(const s of [-1,1])for(const x of [-2.5,2.5])item(row,'Fence',i*10+x,s*4.26,0)
    }
    for(const [id,x] of [20,0,-20].entries()){
      const nest=item(row,'WeldNest',x,0,0)
      const tools=[],clamps=[]
      for(const side of [-1,1]){
        for(const hand of [-1,1]){
          const arm=robot(nest,hand*.621,side*2.713,8,tools.length)
          arm.root.position.z=.042
          const tip=item(arm.wrist,'SpotTip')
          const flash=item(arm.wrist,'WeldFlash',.68,0,0)
          const clamp=item(nest,'BodyClamp',hand*1.827,side*1.447,.831,side>0?PI:0)
          tools.push({arm,tip,flash,side,hand})
          clamps.push(clamp)
        }
        for(const at of [-2.53,2.53])item(nest,'Fence',at,side*4.157,0,side>0?PI:0)
      }
      weldCells.push({lane,id,nest,clamps,tools})
      updates[2].push((_,lines)=>{
        const {p}=lines[lane]
        const locked=span(p,.018,.1)-span(p,.891,.963)
        for(const c of clamps)c.rotation.x=(1-locked)*1.167
        for(const tool of tools){
          const {side,hand,arm,tip,flash}=tool
          const pose=weldPose(p,id,hand,side)
          arm.aim(pose.x,pose.y,pose.z,.68)
          tip.position.z=pose.opening
          flash.visible=pose.fire&&!lines[lane].hold
          flash.rotation.x=p*171
        }
      })
    }
    for(const [i,x] of [40,20,0,-20,-40].entries()){
      const product=body(kit,row),slot=SLOT.weld+i
      products.push({lane,slot,product})
      updates[2].push((_,lines)=>{
        product.root.userData.vin=vin(lines[lane],slot,lane)
        placeBody(product.root,lines[lane],2,i,x)
      })
    }
    for(const x of [-33,-24,-15,14,23,32]){
      const bay=item(room,'BodyRack',x,21.37*(lane?1:-1),0)
      for(let j=0;j<3;j++)if(mod(x+j,4)){
        const rackCar=body(kit,bay)
        rackCar.root.position.z=.401+j*2.189
      }
    }
    part(room,'Forklift',7.2,lane?20.362:-20.362,.022,PI*.183)
  }
  function paintLine(lane){
    const room=rooms[3]
    const row=empty(room,0,lane?8:-8)
    ends(row,lane,3)
    for(const [x,number,accent] of [[20,'PT-10  /  表面处理','#3a98bc'],[0,'PT-20  /  色漆喷涂','#16baaa'],[-20,'PT-30  /  漆面检查','#ffcf3a']]){
      const booth=item(row,x===-20?'LightTunnel':'PaintBooth',x,0,0,0,accent)
      sign(booth,'room',number,0,x===-20?-3.089:-3.312,x===-20?3.816:4.379,x===-20?5.192:6.622,.592)
      shade(booth,0,0,.041,15.389,8.521)
      if(x!==-20){
        const bridge=item(booth,'SprayBridge',0,0,0,0,accent)
        const spray=item(bridge,'SprayFan')
        booths.push({lane,x,bridge,spray})
        updates[3].push((_,lines)=>{
          const k=paintPass(lines[lane].p)
          bridge.position.x=k.x
          spray.visible=k.spraying&&!lines[lane].hold
        })
      }else{
        item(booth,'OpticTracks')
        const bar=item(booth,'OpticBar')
        const pulse=item(bar,'OpticScan')
        const guard=item(booth,'OpticWindow')
        inspectionBars.push({lane,bar,pulse,guard})
        updates[3].push((_,lines,opt)=>{
          guard.visible=!(opt.shopStep===2&&opt.shopLane===lane&&opt.view==='3d')
          const verify=inspection(lines[lane])
          bar.position.x=verify.at
          pulse.visible=verify.scanning
        })
        part(row,'Operator',-16.89,-3.316,.022,.418)
        part(row,'Cabinet',-22.86,-3.643,.04)
      }
    }
    for(const [i,x] of [40,20,0,-20,-40].entries()){
      const product=body(kit,row,undercoat,true),slot=SLOT.paint+i
      products.push({lane,slot,product})
      updates[3].push((_,lines)=>{
        const s=lines[lane],colour=colourAt(s,slot)
        product.root.userData.vin=vin(s,slot,lane)
        placeBody(product.root,s,3,i,x)
        const edge=i>2?3:i<2?-3:paintPass(s.p).edge
        product.coat(colour,edge)
      })
    }
    for(const [i,x] of [-35,-26,-17,-8,8,17,26,35].entries()){
      item(room,'MixingPot',x,lane?21.11:-21.11,0,lane?0:PI,paints[(i+lane*5)%paints.length])
      if(i%2===0)part(room,'Operator',x+3.151,lane?18.482:-18.482,.016)
    }
  }
  function buffer(lane){
    const row=empty(rooms[5],0,lane?7.5:-6)
    const side=lane?1:-1
    const deck=empty(rooms[5],0,side*21.894)
    for(let i=0;i<12;i++){
      const rack=item(deck,'BodyRack',-35.75+i*6.5,0,.019)
      for(let j=0;j<3;j++){
        const n=lane*36+i*3+j
        const loaded=stocked(n)
        racks.push({lane,n,loaded})
        if(!loaded)continue
        const stock=body(kit,rack,colourOf(n+18),true)
        stock.root.position.z=.404+j*2.189
      }
    }
    const mast=item(deck,'BodyStacker',0,-side*3.282,.026)
    item(deck,'RackTracks',0,-side*3.282,.004)
    const tray=item(mast,'BodyLift',0,0,1.127)
    const forks=['ForkGuide','ForkSlide','ForkTongue'].map(name=>item(tray,name))
    const carrier=body(kit,mast,colourOf(141+lane*8),true)
    stackers.push({mast,tray,lane,carrier,forks})
    updates[5].push((_,lines)=>{
      const k=rackPose(lines[lane])
      mast.position.x=k.x
      tray.position.z=k.height
      forks.forEach((f,i)=>{f.position.y=k.y*(i+1)/3})
      carrier.root.position.set(0,k.loaded?k.y:side*3.282,Math.max(k.level,k.height))
      for(const r of racks)if(r.lane===lane)r.loaded=stocked(r.n)||r.n%36===k.location
    })
    ends(row,lane,5)
    const lift=item(row,'SkidLiftFrame',40,0,0)
    const deckRollers=item(lift,'SkidLiftDeck')
    sign(lift,'room',(lane?'B':'A')+'   /   车身出库',0,-1.836,8.733,3.867,.421)
    for(let j=0;j<9;j++){
      const product=body(kit,row,undercoat,true),slot=SLOT.buffer+j
      products.push({lane,slot,product,deck:slot===SLOT.outbound?deckRollers:null})
      updates[5].push((_,lines)=>{
        const s=lines[lane]
        const liftPose=slot===SLOT.outbound?handover(s):null
        if(liftPose)deckRollers.position.z=liftPose.sendZ
        if(!j){
          const [x,,z]=upstream(s).toBuffer
          product.root.position.set(x+145,0,z)
        }else{
          const x=liftPose?liftPose.sendX-TRANSFER.send+40:-40+j*10+3*span(s.phase,25,45)+7*s.travel
          product.root.position.set(x,0,liftPose?liftPose.bodyOutZ:TRANSFER.low)
        }
        product.root.userData.vin=vin(s,slot,lane)
        product.coat(colourAt(s,slot))
      })
    }
    for(const x of [-34,-19,5,21,35])part(row,'Operator',x,3.186*side,.04,side<0?0:PI)
    for(const s of [-1,1])for(let j=0;j<9;j++){
      const x=-40+j*10
      item(row,'Rail',x+2.34,s*2.016,0)
      item(row,'Rail',x-2.34,s*2.016,0)
    }
  }
  for(let lane=0;lane<2;lane++){
    pressLine(lane)
    weldLine(lane)
    paintLine(lane)
    buffer(lane)
  }
  function update(t,lines,opt={}){
    for(const id of [1,2,3,5,10,11]){
      if(!rooms[id].visible)continue
      for(const f of updates[id])f(t,lines,opt)
    }
  }
  // The aerial board can read a covered shop without rendering its interior.
  function status(t,s){
    const lane=s.line
    const press=pressPose(t,lane)
    let points=0,firing=0,possible=0
    for(const c of weldCells)if(c.lane===lane)for(const tool of c.tools){
      const work=weldPose(s.p,c.id,tool.hand,tool.side)
      points+=work.count
      possible+=E_POINTS
      if(work.fire&&!s.hold)firing++
    }
    const weld=s.hold?'联锁等待':s.travel>0?'滑橇移送':s.p>.88?'夹具释放':s.p<.13?'车身定位':'门槛点焊'
    const paint=paintPass(s.p)
    const coating=s.hold?'联锁等待':s.travel>0?'出房转序':paint.label
    const lift=handover(s)
    return {press,weld,points,firing,possible,coating,coverage:paint.coverage,
      outlet:s.hold?'联锁等待':lift.outlet,height:lift.sendZ}
  }
  function readings(id,t,a,b,lane=0){
    const s=lane?b:a,key=lane?'B 线':'A 线'
    const k=status(t,s)
    if(id===1){
      return [['A 线工序',pressPose(t).name],['B 线工序',pressPose(t,1).name],[key+'距闭模点',Math.round(1000*k.press.lift)+' mm'],
        ['压机数量','2 线 × 3 台'],['冲次频率',60/pressCycle+' 次/分 · 单线'],[key+'下次转序',mod(.584*pressCycle-k.press.phase,pressCycle).toFixed(1)+' s']]
    }
    if(id===2){
      return [[key+'本轮焊点',k.points+' / '+k.possible],['动作状态',k.weld],
        ['当前通电',k.firing+' 把焊钳'],[key+'中段车号','EV-'+pad(vin(s,SLOT.weld+2,lane),6)],['机器人数量',weldCells.length*4+' 台'],['焊接单元',weldCells.length+' 组']]
    }
    if(id===3){
      return [[key+'状态',k.coating],['本车喷涂进度',(100*k.coverage).toFixed(1)+'%'],
        ['色漆工位车号','EV-'+pad(vin(s,SLOT.paint+2,lane),6)],['表面处理','2 个工位'],['作业喷头','10 个 / 喷房'],['终检光廊','2 条']]
    }
    if(id===10||id===11)return powerReadings(id,s)
    const count=[...rackMap(a),...rackMap(b)].filter(Boolean).length
    return [['库存占用',count+' / '+racks.length+' 台'],['可用库位',racks.length-count+' 个'],['堆垛机',stackers.length+' 台'],
      ['A 线出口','EV-'+pad(vin(a,SLOT.outbound,0),6)],['B 线出口','EV-'+pad(vin(b,SLOT.outbound,1),6)],[key+'升降台',k.outlet]]
  }
  return {update,status,readings,pressLines,weldCells,booths,inspectionBars,racks,stackers,products,powerlines}
}
