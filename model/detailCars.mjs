import {vehicle} from '../src/layout.js'
import {chargingBay} from '../src/campusPlan.js'

// Replace the same distant proxies for Blender stills and the process reel.
// Keep the original local transform, including the parent hauler's rotation.
export function detailCars(campus){
  const [x,y]=chargingBay(0)
  for(const {body,colour,point} of campus.staticCars){
    const plug=Math.hypot(point.x-x,point.y-y)<.01
    const deck=body.parent.userData.asset==='Hauler'&&body.parent.position.y<0
    if(!plug&&!deck)continue
    body.visible=false
    const detail=vehicle(body.parent)
    detail.root.position.copy(body.position)
    detail.root.rotation.copy(body.rotation)
    detail.place(8,1,0,colour)
  }
}
