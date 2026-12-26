import {span,TAKT} from './simulation.js'
// Dimensions in metres shared across the four independent wheel / spindle pairs.
export const WHEEL={plane:.852, center:.365, conveyor:.56, pitchRadius:.05715, seat:.122,
  stand:.032, reach:.55, driveStart:.428, socketLength:.122, threadStroke:.019}
export const pattern=Array.from({length:5},(_,j)=>{
  const a=j*2*Math.PI/5
  return [WHEEL.pitchRadius*Math.cos(a),WHEEL.pitchRadius*Math.sin(a)]
})
// The detailed view uses only this cycle's working window, at 10 ms resolution.
export const HUB_FROM=4,HUB_TO=60.91
export function hubRange(t,line=0){
  const offset=line*28
  let t0=Math.floor((t+offset)/TAKT)*TAKT-offset
  if(t0+HUB_FROM<0)t0+=TAKT
  return [t0+HUB_FROM,t0+HUB_TO]
}
export const hubSteps=[
  ['送轮定位',.037,.283],['套筒进给',.283,.457],['五轴预紧',.457,.68],
  ['定扭锁付',.68,.77],['扭矩复核',.77,.803],['退枪',.803,.965]
]
export function fastening(p){
  // Dock the rim before advancing. The yellow marks belong to the five separate spindles.
  const wheelGap=.556*(1-span(p,.037,.283))
  const approach=span(p,.295,.457)
  const retract=span(p,.803,.965)
  const pre=span(p,.48,.673)
  const finish=span(p,.69,.764)
  const angle=(7*pre+.475*finish)*Math.PI*2
  const protrusion=WHEEL.threadStroke*(1-angle/(7.475*2*Math.PI))
  const gap=.739*(1-approach+retract)
  const toolTip=WHEEL.plane+WHEEL.seat+protrusion+gap
  // The carrier rolls the tyre into position. Open the rollers before pulling the fork clear.
  const release=span(p,.283,.33)-span(p,.863,.949)
  const forkGap=wheelGap+.556*span(p,.33,.49)
  const label=p<.037?'轮毂待装':p<.283?'送轮定位':p<.457?'套筒进给':p<.48?'螺栓对位':p<.68?'五轴预紧':p<.77?'定扭锁付':p<.803?'扭矩复核':p<.965?'套筒退出':'拧紧完成'
  return {wheelGap,forkGap,release,angle,protrusion,gap,toolTip,label}
}
