import {Vector3,PerspectiveCamera,Raycaster,Box3,Vector2} from 'three'
import {OrbitControls} from 'three/addons/controls/OrbitControls.js'
import {ease,STATIONS,clamp} from './simulation.js'
import {LINES} from './layout.js'
// Display coordinates are Y-up. Blender and the factory arrangement use Z-up.
const shots=[
  [[1,2,-1],[34,23,45]], [[2,2,0],[7,34,51]], [[-14,1.62,-23],[-6.9,13.86,-7.3]],
  [[-2,4,0],[21,20,25]], [[-59,3.48,28],[-29,16.7,15.8]], [[-58,1.85,-27],[-41,14,-8]],
  [[0,3,29],[14,14.93,12.51]], [[54,1.16,26],[41,14.88,8.41]]
]
const vec=a=>new Vector3(...a)
export function createRig(canvas,onManual){
  const camera=new PerspectiveCamera(36,innerWidth/innerHeight,.094,660)
  const orbit=new OrbitControls(camera,canvas)
  orbit.enableDamping=true
  orbit.dampingFactor=.123
  orbit.minDistance=.48;orbit.maxDistance=201
  orbit.maxPolarAngle=Math.PI*.495
  orbit.zoomSpeed=1.09;orbit.rotateSpeed=.605;orbit.panSpeed=.694
  let flight=null
  let lastShot=null
  orbit.addEventListener('start',()=>{flight=null;onManual()})
  function resize(){
    camera.aspect=innerWidth/innerHeight
    camera.fov=36*Math.max(1,Math.min(1.63,1.65/camera.aspect))
    camera.updateProjectionMatrix()
  }
  resize()
  function to(target,eye,duration=.99){
    const end=vec(eye),at=vec(target)
    lastShot=[target,eye]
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
  function standard(mode,options){
    const {selected:i,selectedLine:line,single,explode,focus,zone:region}=options
    if(mode==='3d'){
      if(explode) return rig.explode(i,line)
      if(focus||single)return station(i,line,single)
      return zone(region)
    }
    const at=single||focus?[STATIONS[i].x,explode?3.29:2,-LINES[line]]:shots[region][0]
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
  zone(0,0)
  function wheel(line){
    // Sightline from forward of the left front wheel, between the operator and the spindle.
    const x=STATIONS[5].x+1.48,z=-LINES[line]
    to([x,.932,z+1.143],[x+1.326,1.499,z+1.987],.899)
  }
  const rig={camera,orbit,wheel,to,zone,station,explode,standard,follow,update,resize,pick,get isMoving(){return !!flight}}
  return rig
}
