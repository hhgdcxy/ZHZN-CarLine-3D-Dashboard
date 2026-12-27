// Distances are in metres, time in simulated seconds. Track and road centrelines match campus_site.py.
import {clamp} from './simulation.js'
export const PI=Math.PI
export const mod=(n,d)=>((n%d)+d)%d
const segment=294
const TRACK_Y=-96
export const trackLanes=[18.95,23.05]
export function lapSpec(lane){
  const radius=trackLanes[lane],low=lane===0?5.75:6.5,high=lane===0?12.25:15.5
  const avg=(high+low)/2
  const straight=segment/avg,corner=PI*radius/low
  const period=2*(straight+corner)
  return {radius,low,high,avg,straight,corner,period,length:2*segment+2*PI*radius}
}
export function lapPoint(time,lane=0){
  const {radius,low,high,avg,straight,corner,period,length}=lapSpec(lane)
  // Start the stopwatch at the chequered line in the middle of the south straight.
  const lap=Math.floor(time/period+1e-11)
  const within=Math.max(0,time-lap*period)
  const shifted=time+straight/2
  const circuit=Math.floor(shifted/period)
  const t=shifted-circuit*period
  const side=t>=period/2?-1:1
  const q=side>0?t:t-period/2
  let x,y,yaw,speed,travel
  if(q<straight){
    const phase=2*PI*q/straight
    speed=avg-(high-low)*.5*Math.cos(phase)
    travel=avg*q-(high-low)*.5*straight*Math.sin(phase)/(2*PI)
    x=side*(travel-segment/2)
    y=TRACK_Y-side*radius
    yaw=side===1?0:PI
  }else{
    const a=PI*(q-straight)/corner
    speed=low
    travel=segment+a*radius
    x=side*(segment/2+radius*Math.sin(a))
    y=TRACK_Y-side*radius*Math.cos(a)
    yaw=(side===1?0:PI)+a
  }
  const odometer=circuit*length+travel+(side<0?length/2:0)-segment/2
  const entry=clamp((q-straight+.42)/.84)
  const exit=clamp(((q<.42?q+period/2:q)-period/2+.42)/.84)
  const steer=q<.42?1-exit:entry*(1-exit)
  const distance=within===0?0:clamp(odometer-lap*length,0,length)
  return {x,y,yaw,speed,odometer,distance,steer:Math.atan2(2.96*steer,radius),
    sector:q<straight?(side===1?'南直道':'北直道'):(side===1?'东弯道':'西弯道'),lap,within,period,length}
}

// Tangential quarter turns replace instant 90 degree heading changes on the service road.
export function rectangleRoute(x0,x1,y0,y1,r){
  const a=x1-x0-r*2,b=y1-y0-r*2,arc=PI*r/2
  if(Math.min(a,b,r)<=0)throw RangeError('Road must be wide enough for the bend radius.')
  const length=2*(a+b)+4*arc
  const turns=[[x1-r,y0+r],[x1-r,y1-r],[x0+r,y1-r],[x0+r,y0+r]]
  const starts=[[x0+r,y0],[x1,y0+r],[x1-r,y1],[x0,y1-r]]
  function pose(distance){
    let s=mod(distance,length)
    for(let i=0;i<4;i++){
      const yaw=i*PI/2,d=i%2?b:a
      if(s<d)return {x:starts[i][0]+Math.cos(yaw)*s,y:starts[i][1]+Math.sin(yaw)*s,yaw}
      s-=d
      if(s<arc||i===3){
        const angle=yaw+s/r
        return {x:turns[i][0]+r*Math.sin(angle),y:turns[i][1]-r*Math.cos(angle),yaw:angle}
      }
      s-=arc
    }
  }
  return {length,pose}
}
