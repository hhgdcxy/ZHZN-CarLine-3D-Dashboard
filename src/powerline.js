import {SECTORS} from './campusPlan.js'
import {clamp,mix,span,vin} from './simulation.js'

// Carrier and tool origins match model/power_shop.py, in metres above the floor.
export const POWER_X=[-32,-16,0,16,32]
export const DATUM=1.04
const TABLE=2.27, CLEAR=2.65
export const POWER_STEPS={
  10:['箱体定位','模组入箱','汇流排装配','上盖锁付','接触检测'],
  11:['壳体定位','定子入壳','转子合装','端盖拧紧','空载试转']
}
const PARTS={
  10:['PackTray','PackModules','PackLinks','PackLid'],
  11:['DriveHousing','DriveStator','DriveRotor','DriveEndCap']
}
const TOOLS={
  10:[null,'ModuleYoke','LinkYoke','PackRunner','ContactHead'],
  11:[null,'StatorPress','RotorChuck','CapRunner','DriveCoupler']
}
const rests={10:[0,.057,.285,.3295],11:[0,.118,.042,.721]}
// The displayed seven revolutions use a 1.5 mm lead per turn.
export const RUN_DOWN=.0015*7
export function powerCode(id,i){return (id===10?'BP-':'ED-')+(i+1)+'0'}
export function boltPattern(id){
  return id===10?Array.from({length:10},(_,j)=>[(j%5-2)*.632,j<5?-.819:.819,.394])
    :Array.from({length:8},(_,j)=>[.515*Math.cos(j*Math.PI/4),.515*Math.sin(j*Math.PI/4),.813])
}
// Analytic integral of a two-second run-up, plateau and two-second deceleration.
// Reversing the time slider produces the same rotor angle and actual speed.
function spin(t,start,end){
  const q=clamp(t-start,0,end-start),left=end-start-q
  return {load:Math.min(1,q/2,left/2),seconds:q<2?q*q/4:left<2?end-start-2-left*left/4:q-1}
}
export function powerPose(s,id){
  const t=s.phase
  const grip=span(t,1,4)
  const move=span(t,7,18),place=span(t,18,30)
  const lift=span(t,43,51),back=span(t,51,59)
  const partZ=mix(TABLE,CLEAR,span(t,4,7))-(CLEAR-DATUM)*place
  const toolZ=partZ+(CLEAR-DATUM)*lift-(CLEAR-TABLE)*span(t,59,62)
  const driver=spin(t,30,42),test=spin(t,26,42)
  const limit=id===10?10:8
  const progress=driver.seconds/10
  const state=t<4?'夹紧定位':t<7?'取件提升':t<18?'横梁移载':t<30?'垂直装配':t<42?'锁付检测':t<43?'终值确认':t<51?'工具提升':t<59?'横梁返回':t<62?'松夹复位':'托盘移送'
  const rotation=2*Math.PI
  return {
    state:s.hold?'联锁等待':state,limit,clamp:grip-span(t,59,62),
    scanX:-1.52+3.04*(span(t,5,27)-span(t,31,55)),scanActive:t>=5&&t<55&&!s.hold,
    partZ,partY:3*(1-move),toolZ,toolY:3*(1-move+back),
    // The EOL probe stays over the conveyor. It must clear the rotor before transfer.
    testZ:mix(CLEAR,DATUM,span(t,10,25)-span(t,43,54)),
    done:t>=30,ready:t>=42,engaged:t>=26&&t<42&&!s.hold,
    depth:place,turn:driver.seconds*rotation*.7,progress,
    headGap:RUN_DOWN*(1-progress),socketGap:RUN_DOWN*(1-progress+span(t,54,58)),
    rpm:s.hold?0:test.load*30,angle:rotation*test.seconds*.5,
    driverRPM:s.hold?0:driver.load*42,shift:16*s.travel
  }
}
export const powerSlot=cell=>cell-2
export function powerUnit(s,cell){
  // Final powertrain inspection takes place one takt before CH-40.
  return vin(s,powerSlot(cell),s.line)
}
export function powerReadings(id,s){
  const k=powerPose(s,id)
  return [[(s.line?'B':'A')+' 线状态',k.state],['终检配套车号','EV-'+String(powerUnit(s,4)).padStart(6,'0')],
    ['横梁移载',Math.round(k.toolY*1000)+' mm'],['装配行程',Math.round(100*k.depth)+'%'],
    ['拧紧轴',k.limit+' 轴'],id===10?['检测触头',k.engaged?'已接合':'待命']:['试转速度',k.rpm.toFixed(1)+' rpm']]
}
export function createPowerlines(rooms,kit,updates){
  const {item,empty,sign,part,shade}=kit
  const powerlines=[]
  function component(parent,name){
    const node=item(parent,name)
    if(name==='PackModules'||name==='DriveStator')item(node,'D_'+name)
    if(name==='PackLid'||name==='DriveEndCap'){
      node.fasteners=boltPattern(name==='PackLid'?10:11).map(([x,y,z])=>{
        const bolt=item(node,'PowerFastener',x,y,z+RUN_DOWN)
        bolt.seated=z
        return bolt
      })
    }
    return node
  }
  for(const id of [10,11])for(const lane of [0,1]){
    const room=rooms[id],tint=SECTORS[id].accent
    const row=empty(room,0,lane?8:-8)
    const cells=[],products=[]
    const parts=PARTS[id]
    for(const [i,x] of [-24,-8,8,24].entries()){
      const cart=item(row,'KitCart',x,2.592,0,0,tint)
      shade(cart,0,0,.045,3.913,2.734)
      if(id===10){
        if(i<2)item(cart,'PackModules',0,0,.742-rests[id][1])
        else if(i===2)item(cart,'PackLinks',0,0,.742-rests[id][2])
        else component(cart,'PackLid').position.z=.742-rests[id][3]
      }else{
        for(const dir of [-1,1]){
          if(i===1||i===2){
            item(cart,'DriveRotor',dir*.761,0,.7)
            item(cart,'RotorStand',dir*.761,0,.742)
          }else component(cart,i?'DriveEndCap':'DriveStator').position.set(dir*.761,0,.742-rests[id][i?3:1])
        }
      }
    }
    for(let i=-5;i<5;i++)item(row,'PowerRolls',(i+.5)*8,0,0,0,tint)
    for(const x of [-40,40])item(row,'PowerRolls',x+Math.sign(x),0,0,0,tint).scale.x=.25
    for(const [i,x] of POWER_X.entries()){
      const frame=item(row,'PowerFrame',x,0,0,0,tint)
      shade(frame,.221,1.251,.045,8.865,9.783)
      sign(frame,'room',powerCode(id,i)+'    /    '+POWER_STEPS[id][i],0,-1.996,4.715,4.534,.436)
      const signal=item(frame,'PowerSignal',3.146,-1.757,2.351)
      const cell={frame,signal,i}
      cells.push(cell)
      if(i===0){
        item(frame,'ScanTracks')
        cell.scan=item(frame,'ScanBar',0,0,0,0,tint)
        cell.trace=item(cell.scan,'ScanTrace',0,0,DATUM+(id===10?.336:.727))
        cell.clamps=[-1,1].map(dir=>item(frame,'PowerLocator',0,0,0,dir>0?0:Math.PI))
      }else{
        const beam=cell.beam=item(frame,'PowerBridge',0,0,0,0,tint)
        cell.guides=item(beam,'ToolGuides')
        const tool=cell.tool=item(beam,'ToolHead',0,0,0,0,tint)
        const tip=cell.tip=item(tool,TOOLS[id][i],0,0,0,0,tint)
        if(i===3)cell.sockets=boltPattern(id).map(([x,y,z])=>{
          const socket=item(tip,'PowerSocket',x,y,z)
          socket.seated=z
          return socket
        })
        if(i<4){
          const h=TABLE+rests[id][i]
          const table=item(frame,'ComponentFeed',0,3,h,0,tint)
          table.scale.z=h/TABLE
          item(frame,'FeedCowl',0,3,h,0,tint)
          cell.shutters=[-1,1].map(dir=>item(frame,'FeedShutter',dir*1.63,3,h+.215,dir>0?Math.PI:0))
          cell.feed=item(frame,'FeedLift',0,3,h)
          cell.piston=item(frame,'FeedPiston',0,3,h-1.188*table.scale.z)
          if(id===11&&i===2)item(cell.feed,'RotorStand')
          // A shuttle presents the next part when the tool returns to the feed side.
          cell.next=component(frame,parts[i])
        }
      }
      for(const k of [-1,1]){
        part(row,'Fence',x+k*5.45,-2.614,0)
        item(row,'Rail',x+k*5.49,3.837,0)
      }
      if(i%2===0)part(row,'Operator',x+3.176,-3.398,.04,.18)
      part(row,'Cabinet',x-4.067,2.517,.021,Math.PI)
    }
    // One additional carrier waits on the entry before the five in-process units.
    for(let i=-1;i<5;i++){
      const pallet=item(row,'PowerPallet')
      const pieces=parts.slice(0,Math.min(4,Math.max(i,0)+1)).map(name=>component(pallet,name))
      products.push({pallet,pieces,i})
    }
    const rackY=lane?21.84:-21.84
    for(const x of [-34,-22,-10,10,22,34]){
      const rack=item(room,'KittingRack',x,rackY,0,lane?0:Math.PI,tint)
      item(rack,id===10?'ModuleStock':'MotorStock')
      shade(rack,0,0,.044,9.652,2.914)
      if(x===-10||x===22)part(room,'Operator',x+2.9,rackY-(lane?3:-3),.032,lane?0:Math.PI)
    }
    part(room,'Forklift',.517,rackY,.023,lane?Math.PI:0)
    const line={id,lane,row,cells,products}
    powerlines.push(line)
    updates[id].push((_,lines)=>{
      const s=lines[lane],k=powerPose(s,id)
      for(const c of cells){
        c.signal.userData.paint=s.hold?'#ed4830':s.phase>=59?'#ffb41c':'#11d5a3'
        if(!c.i){
          c.scan.position.x=k.scanX
          c.trace.visible=k.scanActive
          c.clamps.forEach((m,i)=>{m.position.y=(i?1:-1)*mix(1.544,1.249,k.clamp)})
          continue
        }
        c.beam.position.y=c.i===4?0:k.toolY
        const z=c.i===4?k.testZ:k.toolZ
        c.tool.position.z=z
        c.guides.position.z=z+1.532
        c.guides.scale.z=4.23-c.guides.position.z
        if(c.sockets)for(const socket of c.sockets){
          // Clockwise from above for a right-hand thread. The counter on
          // the panel shows positive revolutions regardless of the Z sign.
          socket.rotation.z=-k.turn
          socket.position.z=socket.seated+k.socketGap
        }
        if(id===11&&c.i===4)c.tip.rotation.z=k.angle
        if(c.next){
          const index=span(s.phase,10,22)-span(s.phase,32,44)
          const z=TABLE-.926*index
          c.feed.position.z=z+rests[id][c.i]
          c.piston.scale.z=c.feed.position.z-.14-c.piston.position.z
          const closed=span(s.phase,18,21.5)-span(s.phase,23,27)
          for(const shutter of c.shutters){
            shutter.visible=closed>0
            shutter.scale.x=Math.max(.001,closed)
          }
          c.next.visible=s.phase>22
          c.next.position.set(0,3,z)
        }
      }
      for(const {i,pallet,pieces} of products){
        pallet.userData.vin=powerUnit(s,i)
        const x=i<0?-40+8*s.travel:POWER_X[i]+(i===4?8*s.travel:k.shift)
        pallet.position.x=x
        for(const [j,piece] of pieces.entries()){
          const incoming=i===j&&j>0
          piece.position.set(0,incoming?k.partY:0,incoming?k.partZ:DATUM)
          if(piece.fasteners)for(const bolt of piece.fasteners){
            bolt.rotation.z=incoming?-k.turn:0
            bolt.position.z=bolt.seated+(incoming?k.headGap:0)
          }
          if(i===4&&id===11&&j===2)piece.rotation.z=k.angle
        }
      }
    })
  }
  return powerlines
}
