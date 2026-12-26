import {Vector3} from 'three'
import {SECTORS,sitePoint,sectorAnchor} from './campusPlan.js'
import {clamp} from './simulation.js'

const vec=a=>new Vector3(...a)
// Fit the scene in the central opening. Label anchors need more clearance than
// the perimeter trees. At a given distance, every point limits the target's
// horizontal and vertical position to an interval on the camera plane.
export function aerialFrame({width,height},angle,mode,fov){
  const [target,eye]=SECTORS[0].shots[angle].map(sitePoint)
  const dir=({top:vec([0,1,.0001]),front:vec([1,.38,0]),side:vec([0,.389,1])}[mode]||vec(eye).sub(vec(target))).normalize()
  const right=new Vector3().crossVectors(vec([0,1,0]),dir).normalize()
  const up=new Vector3().crossVectors(dir,right)
  const unit=2*Math.tan(fov*Math.PI/360)/height
  const points=[]
  function add(coords,side,top,base){
    const p=vec(sitePoint(coords))
    points.push({x:p.dot(right),y:p.dot(up),z:p.dot(dir),
      w:(width*.5-side)*unit,h:(height*.5-top)*unit,b:(height*.5-base)*unit})
  }
  const [cx,cy,w,h]=SECTORS[0].bounds
  for(const x of [-w/2,w/2])for(const y of [-h/2,h/2])add([cx+x,cy+y,0],350,151,187)
  for(let i=1;i<SECTORS.length;i++){
    const [x,y,w,h,z]=SECTORS[i].bounds
    for(const dx of [-w/2,w/2])for(const dy of [-h/2,h/2]){
      add([x+dx,y+dy,0],350,151,187)
      add([x+dx,y+dy,z],350,151,187)
    }
    if(mode==='3d'||mode==='top')add(sectorAnchor(i),403,182,204)
  }
  function bounds(distance){
    let l=-Infinity,r=Infinity,bottom=-Infinity,top=Infinity
    for(const p of points){
      const d=distance-p.z
      l=Math.max(l,p.x-p.w*d);r=Math.min(r,p.x+p.w*d)
      bottom=Math.max(bottom,p.y-p.h*d);top=Math.min(top,p.y+p.b*d)
    }
    return {l,r,bottom,top}
  }
  let lo=0,hi=1400
  for(let i=0;i<20;i++){
    const mid=(hi+lo)*.5,{l,r,bottom,top}=bounds(mid)
    if(l<=r&&bottom<=top)hi=mid
    else lo=mid
  }
  const {l,r,bottom,top}=bounds(hi)
  const at=right.multiplyScalar((l+r)*.5).addScaledVector(up,(bottom+top)*.5)
  return [at.toArray(),at.clone().addScaledVector(dir,hi).toArray()]
}
// All distances here are in unscaled UI pixels. A tag is 108 × 34 with a
// pointer to a fixed point on the roof. Slide the label first, then raise
// it if there isn't enough room, leaving its pointer on the same building.
export function labelPosition(x,y,placed,width,height,board){
  const edge=board?344:6
  const limit=edge+54
  const bottom=height-(board?179:123)
  if(x<edge||x>width-edge||y+23>bottom)return null
  for(const lift of [0,42,84]){
    const ty=y-lift
    if(ty-30<144)break
    let left=limit,right=width-limit
    for(const other of placed){
      if(Math.abs(other.y-ty)>=40)continue
      if(other.x<x)left=Math.max(left,other.x+115)
      else right=Math.min(right,other.x-115)
    }
    if(left>right)continue
    const tx=clamp(x,left,right)
    if(Math.abs(tx-x)<=44)return {x:tx,y:ty,shift:x-tx,lift}
  }
  return null
}
