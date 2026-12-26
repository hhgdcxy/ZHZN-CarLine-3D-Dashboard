import {mix,span,clamp,paints,TAKT,pad,vin} from './simulation.js'
import {SLOT,colourAt,colourOf,handover,TRANSFER} from './flow.js'
import {mod} from './routes.js'
const PI=Math.PI
const metal='#bac9d0'
const undercoat='#c8c6bc'
const TOP=1.752
const pressStroke=2.1
export const pressCycle=15
export function pressPose(t,lane=0){
  const phase=mod(t+lane*7.5,pressCycle)
  const p=phase/pressCycle
  const closure=span(p,.076,.267)-span(p,.357,.543)
  const travel=span(p,.584,.952)
  const name=p<.076?'板件定位':p<.267?'滑块下行':p<.357?'闭模保压':p<.543?'开模回升':p<.584?'取件确认':p<.952?'同步送料':'定位复核'
  const lift=pressStroke*(1-closure)
  return {phase,closure,travel,lift,name,slide:TOP+.204+lift,formed:p>=.241}
}
const weldStart=.138,weldEnd=.793
export const E_POINTS=7
export function weldPose(p,id,hand,side){
  // Each cap pair straddles the horizontal sill flange at z=.209 in the body frame.
  const offset=(id%3)*.017+(side>0?.016:0)+(hand>0?.011:0)
  const approach=span(p,.022,.115)-span(p,.862,.969)
  const u=clamp((p-offset-weldStart)/(weldEnd-weldStart))*E_POINTS
  const point=Math.min(E_POINTS-1,Math.floor(u))
  const local=u-point
  const f=span(local,.761,.904)
  const clampOn=span(local,.034,.21)-span(local,.482,.66)
  const active=u>0&&u<E_POINTS
  const fire=active&&local>.234&&local<.352
  // The tool withdraws transversely between points. It never slides along a closed flange.
  const retreat=.124*(span(local,.661,.76)-span(local,.912,.998))
  const target=hand*(.075+.15*(point+Math.min(1,E_POINTS-point-1)*f))
  const x=mix(hand*.621,target,approach)
  const y=side*mix(1.789,.947+retreat,approach)
  const z=mix(1.561,.56+.209,approach)
  const count=point+(local>=.352?1:0)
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
  const updates={1:[],2:[],3:[],5:[]}
  const pressLines=[],weldCells=[],booths=[],racks=[],stackers=[],products=[]
  function pressLine(lane){
    const room=rooms[1]
    const row=empty(room,0,lane?8:-8)
    const coil=item(row,'SteelCoil',37.7,0,2.392)
    item(row,'Decoiler',37.7,0,0,0,'#f5ad24')
    for(const [x,w] of [[28.06,10.18],[9,8.37],[-9,8.37],[-30.95,15.92]]){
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
        if(x===2||x===-18||x===17)continue
        item(row,'Fence',x,y,0,y>0?PI:0)
      }
    }
    const sheets=[]
    for(const [i,x] of [30.3,18,0,-18,-35.9].entries()){
      const blank=i<2?item(row,'SteelBlank'):null
      const formed=i>0?item(row,'StampedFloor'):null
      const next=[18,0,-18,-35.9,-45.15][i]
      sheets.push({blank,formed,x,next})
    }
    const line={row,coil,machines,sheets}
    pressLines.push(line)
    updates[1].push(t=>{
      const k=pressPose(t,lane)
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
          s.formed.visible=(i!==1||k.formed)&&(i!==4||x>-42.63)
          s.formed.position.set(x,0,TOP)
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
    for(let i=-4;i<=4;i++){
      item(row,'Conveyor',i*10,0,0)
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
          flash.visible=pose.fire
          flash.rotation.x=p*171
        }
      })
    }
    for(const [i,x] of [40,20,0,-20,-40].entries()){
      const product=body(kit,row),slot=SLOT.weld+i
      products.push({lane,slot,product})
      updates[2].push((_,lines)=>{
        const {travel}=lines[lane]
        product.root.userData.vin=vin(lines[lane],slot,lane)
        product.root.position.set(x-20*travel,0,.56)
        product.root.visible=Math.abs(product.root.position.x)<44.6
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
    for(let j=-4;j<=4;j++)item(row,'Conveyor',j*10,0,0)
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
          spray.visible=k.spraying
        })
      }else{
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
        product.root.position.set(x-20*s.travel,0,.56)
        product.root.visible=Math.abs(product.root.position.x)<44.6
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
        const loaded=mod(n*31+16,11)>1
        racks.push({lane,n,loaded})
        if(!loaded)continue
        const stock=body(kit,rack,colourOf(n+18),true)
        stock.root.position.z=.404+j*2.189
      }
    }
    const mast=item(deck,'BodyStacker',0,-side*3.282,.026)
    const tray=item(mast,'BodyLift',0,0,1.127)
    const carrier=body(kit,tray,colourOf(141+lane*8),true)
    stackers.push({mast,tray,lane,carrier})
    updates[5].push((_,lines)=>{
      const s=lines[lane],u=s.phase/TAKT
      mast.position.x=-29.25+52*(span(u,.04,.351)-span(u,.584,.914))
      tray.position.z=.541+4.243*(span(u,.068,.324)-span(u,.613,.866))
    })
    for(let i=-4;i<4;i++)item(row,'Conveyor',i*10,0,0)
    item(row,'Conveyor',36.02,0,0).scale.x=.21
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
        const x=liftPose?liftPose.sendX-TRANSFER.send+40:-40+j*10+s.travel*10
        product.root.position.set(x,0,liftPose?liftPose.bodyOutZ:TRANSFER.low)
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
  function update(t,lines){
    for(const id of [1,2,3,5]){
      if(!rooms[id].visible)continue
      for(const f of updates[id])f(t,lines)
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
    const count=racks.filter(r=>r.loaded).length
    return [['库存占用',count+' / '+racks.length+' 台'],['可用库位',racks.length-count+' 个'],['堆垛机',stackers.length+' 台'],
      ['A 线出口','EV-'+pad(vin(a,SLOT.outbound,0),6)],['B 线出口','EV-'+pad(vin(b,SLOT.outbound,1),6)],[key+'升降台',k.outlet]]
  }
  return {update,status,readings,pressLines,weldCells,booths,racks,stackers,products}
}
