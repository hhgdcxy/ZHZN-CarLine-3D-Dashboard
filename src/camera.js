import {Vector3,PerspectiveCamera,Raycaster,Box3,Vector2} from 'three'
import {OrbitControls} from 'three/addons/controls/OrbitControls.js'
import {ease,STATIONS,clamp} from './simulation.js'
import {LINES} from './layout.js'
import {TRANSFER,SLOT} from './flow.js'
import {SECTORS,sitePoint,chargeShot} from './campusPlan.js'
import {aerialFrame} from './aerialLayout.js'
// Display coordinates are Y-up. Blender and the factory arrangement use Z-up.
const shots=[
  [[1,2,-1],[34,23,45]], [[2,2,0],[7,34,51]], [[-14,1.62,-23],[-6.9,13.86,-7.3]],
  [[-2,4,0],[21,20,25]], [[-59,3.48,28],[-29,16.7,15.8]], [[-58,1.85,-27],[-41,14,-8]],
  [[0,3,29],[14,14.93,12.51]], [[54,1.16,26],[41,14.88,8.41]]
]
const PI=Math.PI
const vec=a=>new Vector3(...a)
export function createRig(canvas,onManual){
  const camera=new PerspectiveCamera(36,innerWidth/innerHeight,.094,1750)
  const orbit=new OrbitControls(camera,canvas)
  orbit.enableDamping=true
  orbit.dampingFactor=.123
  orbit.minDistance=.48;orbit.maxDistance=1400
  orbit.maxPolarAngle=Math.PI*.495
  orbit.zoomSpeed=1.09;orbit.rotateSpeed=.605;orbit.panSpeed=.694
  let flight=null
  orbit.addEventListener('start',()=>{flight=null;onManual()})
  function resize(){
    camera.aspect=innerWidth/innerHeight
    camera.fov=36*Math.max(1,Math.min(1.63,1.65/camera.aspect))
    camera.updateProjectionMatrix()
  }
  resize()
  function to(target,eye,duration=.99){
    const end=vec(eye),at=vec(target)
    if(!duration){
      camera.position.copy(end);orbit.target.copy(at);orbit.update()
      flight=null
      return
    }
    const start=camera.position.clone(),prev=orbit.target.clone()
    const distance=end.distanceTo(start)
    flight={start,end,prev,at,time:0,duration,arc:distance>27?Math.min(distance*.19,21):0}
  }
  function zone(index,speed){
    const [at,eye]=shots[index]
    to(at,eye,speed)
  }
  function line(lane){
    // Look down the chosen conveyor from the discharge end.
    const z=-LINES[lane]
    to([12,1.5,z],[67,23,z+17])
  }
  function station(i,line=0,single=false,duration=.94){
    const x=STATIONS[i].x,z=-LINES[line]
    const peek=i===7?[-7.9,4.2,7.8]:[i===3?-5.12:5.351,i===3?4.071:3.901,single?10.414:9.109]
    if(single){
      to([x,2.557,z],[x+peek[0]*1.16,5.671,z+11.514],duration)
    }else to([x,2.003,z],[x+peek[0],peek[1],z+peek[2]],duration)
  }
  function explode(i,line){
    const x=STATIONS[i].x,z=-LINES[line]
    to([x,3.239,z],[x-5.416,6.389,z+14.529],.711)
  }
  function campus(i,angle=0,mode='3d',duration=1.37,frame=null,plug=null){
    if(i===0&&frame)return to(...aerialFrame(frame,angle,mode,camera.fov),duration)
    const pose=i===6&&angle===1&&plug!==null?chargeShot(plug):SECTORS[i].shots[angle]
    const [target,from]=pose.map(sitePoint)
    if(mode==='3d'){
      if(i===0||i===8&&angle===0){
        const [cx,cy,w,h,height]=SECTORS[i].bounds
        const at=vec(target),dir=vec(from).sub(at).normalize()
        const right=new Vector3().crossVectors(camera.up,dir).normalize()
        const up=new Vector3().crossVectors(dir,right)
        const tan=Math.tan(camera.fov*PI/360)
        at.addScaledVector(up,-(i===0?17:7))
        let distance=0
        for(const x of [-w/2,w/2])for(const y of [-h/2,h/2])for(const z of [0,height]){
          const rel=new Vector3(cx+x,z,-cy-y).sub(at)
          distance=Math.max(distance,rel.dot(dir)+Math.max(
            Math.abs(rel.dot(right))/(tan*camera.aspect*.92),Math.abs(rel.dot(up))/(tan*.758)))
        }
        return to(at.toArray(),at.clone().addScaledVector(dir,distance).toArray(),duration)
      }
      return to(target,from,duration)
    }
    const [x,y,w,h]=SECTORS[i].bounds
    const at=[x,0,-y],distance=Math.max(h,w/Math.max(.55,camera.aspect))*2.29
    const d=mode==='top'?[0,distance,.044]:mode==='front'?[distance,.38*distance,0]:[0,.389*distance,distance]
    to(at,d.map((v,k)=>at[k]+v),duration)
  }
  function facade(i,duration=1){
    const [x,y,w,h,height]=SECTORS[i].bounds
    const span=Math.max(w/(1.5*camera.aspect),h*.64)
    to([x,height*.46,-y],[x+span*.94,height+span*.71,-y+h*.5+span*1.49],duration)
  }
  function visit({slot,sector},lane){
    // Cut between non-contiguous time samples instead of flying through machines.
    const duration=0
    if(sector===2||sector===3){
      const [at,eye]=SECTORS[sector].shots[1].map(sitePoint)
      at[2]-=lane*16;eye[2]-=lane*16
      return to(at,eye,duration)
    }
    if(sector===5){
      const z=-LINES[lane]
      const out=slot===SLOT.outbound,span=slot===SLOT.bridge
      const x=out?TRANSFER.send:span?(TRANSFER.to+TRANSFER.from)*.5:TRANSFER.receive
      const y=span?7.763:out?4.932:4.113
      return to([x,y,z],[x+(span?4.71:lane?11.12:8.36),y+(span?.71:3.314),z+(span?10.371:lane?11.04:14.1)],duration)
    }
    if(slot===5)return wheel(lane,duration)
    station(slot,lane,false,duration)
  }
  function chase(p,dt,reset=false){
    const {x,y,yaw}=p
    const a=Math.cos(yaw),b=Math.sin(yaw)
    const target=[x+2.17*a,1.082,-y-2.17*b]
    const eye=[x-6.66*a+4.18*b,3.274,-y+6.66*b+4.18*a]
    const k=reset?1:1-Math.exp(-dt*11.9)
    flight=null
    camera.position.lerp(vec(eye),k)
    orbit.target.lerp(vec(target),k)
  }
  function standard(mode,options){
    if(mode==='3d'&&options.campus>0&&options.roof)return facade(options.campus)
    if(options.campus>=0)return campus(options.campus,options.siteAngle,mode,1.37,null,options.selectedPlug)
    const {selected:i,selectedLine:line,single,explode,focus,zone:region}=options
    if(mode==='3d'){
      if(options.lineView)return rig.line(line)
      if(explode) return rig.explode(i,line)
      if(focus||single)return station(i,line,single)
      return zone(region)
    }
    const at=options.lineView?[0,2,-LINES[line]]:single||focus?[STATIONS[i].x,explode?3.29:2,-LINES[line]]:shots[region][0]
    const d=(single||focus)?(explode?14.899:13.774):[81,70,41,54,46,39,28,41][region]
    const delta=mode==='top'?[0,d,.041]:mode==='front'?[d,d*.166,.01]:[0,d*.195,d]
    to(at,delta.map((v,i)=>v+at[i]))
  }
  function follow(x,y,z,force=false){
    const at=new Vector3(x,y,z)
    if(force){to(at.toArray(),[x+7.4,5.62,z+10.123],.823);return}
    if(flight)return
    at.sub(orbit.target).multiplyScalar(.135)
    camera.position.add(at);orbit.target.add(at)
  }
  function update(dt,rotate=false){
    if(flight){
      const f=flight
      f.time+=dt
      const k=ease(f.time/f.duration)
      camera.position.lerpVectors(f.start,f.end,k)
      camera.position.y+=f.arc*Math.sin(k*Math.PI)
      orbit.target.lerpVectors(f.prev,f.at,k)
      if(k===1)flight=null
    }
    orbit.autoRotate=!!rotate&&!flight
    orbit.autoRotateSpeed=.766
    orbit.update(dt)
    camera.position.y=Math.max(.52,camera.position.y)
    const range=camera.position.distanceTo(orbit.target)
    const near=range>350?9:range>140?2.5:range>55?.61:.094
    if(camera.near!==near){camera.near=near;camera.updateProjectionMatrix()}
    camera.updateMatrixWorld()
  }
  const ray=new Raycaster(),box=new Box3(),pt=new Vector3(),a=new Vector3(),b=new Vector3()
  function pick(x,y,single=false){
    if(single)return null
    ray.setFromCamera(new Vector2(x/innerWidth*2-1,1-y/innerHeight*2),camera)
    let nearest=Infinity,hit=null
    for(let l=0;l<2;l++)for(const {i,x} of STATIONS){
      const z=-LINES[l]
      box.set(a.set(x-4.63,.01,z-3.362),b.set(x+4.63,5.418,z+3.362))
      if(!ray.ray.intersectBox(box,pt))continue
      const d=ray.ray.origin.distanceToSquared(pt)
      if(d<nearest){hit={i,l};nearest=d}
    }
    return hit
  }
  function pickCampus(x,y){
    ray.setFromCamera(new Vector2(x/innerWidth*2-1,1-y/innerHeight*2),camera)
    let nearest=Infinity,hit=0
    for(let i=1;i<SECTORS.length;i++){
      const [cx,cy,w,h,z]=SECTORS[i].bounds
      box.set(a.set(cx-w/2,0,-cy-h/2),b.set(cx+w/2,z,-cy+h/2))
      if(!ray.ray.intersectBox(box,pt))continue
      const d=ray.ray.origin.distanceToSquared(pt)
      if(d<nearest){hit=i;nearest=d}
    }
    return hit
  }
  zone(0,0)
  function wheel(line,duration=0){
    // Sightline from forward of the left front wheel, between the operator and the spindle.
    const x=STATIONS[5].x+1.48,z=-LINES[line]
    to([x,.932,z+1.143],[x+1.326,1.499,z+1.987],duration)
  }
  const rig={camera,orbit,campus,facade,visit,pickCampus,chase,wheel,to,zone,line,station,explode,standard,follow,update,resize,pick,get isMoving(){return !!flight}}
  return rig
}
