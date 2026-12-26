import {test} from 'node:test'
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import {Box3,Ray,Vector3,Triangle} from 'three'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
import {createLayout} from '../src/layout.js'
import {WHEEL} from '../src/fastening.js'
import {chargeShot,chargingBay} from '../src/campusPlan.js'

// Inspect the shipped buffers after the same axis conversion as render.js.
// A transform-only test won't detect bodywork intersecting the tyre tread.
const library=new Map()
for(const key of ['vehicle','wheel_detail','machines','powertrain','car_detail','campus_transport','distance','facilities','extras']){
  const data=readFileSync(new URL('../assets/'+key+'.glb',import.meta.url))
  const {scene}=await new GLTFLoader().parseAsync(data.buffer.slice(data.byteOffset,data.byteOffset+data.byteLength),'')
  scene.updateMatrixWorld(true)
  for(const obj of scene.children){
    const meshes=[]
    obj.traverse(part=>{
      if(!part.isMesh)return
      const geo=part.geometry.clone().applyMatrix4(part.matrixWorld).rotateX(Math.PI/2)
      const pos=geo.getAttribute('position')
      meshes.push({
        material:part.material.name,
        vertices:Array.from({length:pos.count},(_,i)=>new Vector3().fromBufferAttribute(pos,i)),
        indices:geo.index.array
      })
    })
    library.set(obj.name.slice(3),meshes)
  }
}
function points(key,material){
  const result=library.get(key).filter(m=>!material||m.material==='EV_'+material).flatMap(m=>m.vertices)
  assert.ok(result.length,key+' / '+material)
  return result
}
// Clip each candidate triangle against the actual width of the tyre shoulder.
// Then test its projection in the plane of the wheel, including edge crossings.
function clipY(points,limit,sign){
  const result=[]
  for(const [j,a] of points.entries()){
    const b=points[(j+1)%points.length]
    const keep=p=>sign*(p.y-limit)>=0
    if(keep(a))result.push(a)
    if(keep(a)!==keep(b))result.push(a.clone().lerp(b,(limit-a.y)/(b.y-a.y)))
  }
  return result
}
function wheelClearance(keys){
  const origin=new Vector3(),triangle=new Triangle(),near=new Vector3()
  let min=Infinity,part
  for(const key of keys)for(const {vertices,indices} of library.get(key)){
    for(let i=0;i<indices.length;i+=3){
      const a=vertices[indices[i]],b=vertices[indices[i+1]],c=vertices[indices[i+2]]
      if(Math.max(Math.abs(a.x),Math.abs(b.x),Math.abs(c.x))<1.05||
         Math.max(Math.abs(a.y),Math.abs(b.y),Math.abs(c.y))<.737)continue
      for(const side of [-1,1]){
        const p=clipY(clipY([a,b,c],side*(WHEEL.plane-.115),side),side*(WHEEL.plane+.115),-side)
        for(const x of [-1.48,1.48]){
          origin.set(x,0,WHEEL.center)
          for(let j=2;j<p.length;j++){
            triangle.set(p[0],p[j-1],p[j])
            triangle.a.y=triangle.b.y=triangle.c.y=0
            const d=triangle.closestPointToPoint(origin,near).distanceTo(origin)
            if(d<min){min=d;part=key}
          }
        }
      }
    }
  }
  return {min,part}
}
test('The four wheel envelopes clear the floor, liners, sills and HV pack',()=>{
  const crown=points('Wheel','tyre').concat(points('D_Wheel','tread'))
  const radius=Math.max(...crown.map(p=>Math.hypot(p.x,p.z)))
  assert.ok(Math.abs(radius-WHEEL.center)<.002)
  const keys=['Shell','D_Shell','Pack','D_Pack','Shield','D_Shield','Cooler','D_Cooler']
  const {min,part}=wheelClearance(keys)
  assert.ok(min>radius+.002&&min<.4,part+' intrudes into tyre envelope, clearance '+(min-radius)+' m')
})
test('The five sockets clear the machined rim and terminate on the bolt plane',()=>{
  const tip=Math.max(...points('Spindle').map(p=>p.x))
  assert.ok(Math.abs(tip-WHEEL.socketLength)<1e-6)
  assert.ok(Math.abs(tip+WHEEL.driveStart-WHEEL.reach)<1e-6)
  for(const key of ['Wheel','D_Wheel']){
    for(const v of points(key)){
      if(v.y<WHEEL.seat-.0001)continue
      const d=Math.abs(Math.hypot(v.x,v.z)-WHEEL.pitchRadius)
      assert.ok(d>=.021,key+' interferes with the socket at '+v.toArray())
    }
  }
})
test('The charger and rear inlet coincide at every occupied bay, for stock and close-up models',()=>{
  const layout=createLayout()
  layout.update(111,{campus:0,roofOn:true})
  layout.root.updateMatrixWorld(true)
  const {charging,staticCars}=layout.campus
  const leads=[]
  layout.root.traverse(o=>{if(o.userData.asset==='ChargeLead')leads.push(o)})
  assert.equal(leads.length,charging.filter(p=>p.on).length)
  assert.ok(leads.length>0)
  // The cyan collar is centred on the plug axis. Measure the actual end ring
  // and the centre line of the charge flap instead of copying a car position.
  const ring=points('ChargeLead','turquoise')
  const centre=(vertices)=>new Vector3(...['x','y','z'].map(k=>{
    const xs=vertices.map(p=>p[k])
    return (Math.min(...xs)+Math.max(...xs))/2
  }))
  const plug=centre(ring)
  const inlet=centre(points('D_Shell','gasket').filter(v=>v.x< -1.87&&v.x> -2.1&&v.y<-.88&&v.z>.61&&v.z<.79))
  const stock=centre(points('StockEV','graphite').filter(v=>v.x< -1.83&&v.x> -2.14&&v.y<-.88&&v.z>.58&&v.z<.82))
  for(const lead of leads){
    const parked=staticCars.find(p=>Math.hypot(p.point.x-lead.position.x,p.point.y-lead.position.y)<.001)
    assert.ok(parked)
    const p=lead.localToWorld(plug.clone())
    for(const flap of [inlet,stock]){
      const q=parked.body.localToWorld(flap.clone())
      assert.ok(Math.hypot(p.y-q.y,p.z-q.z)<.001,'Plug is off axis '+p.toArray()+' / '+q.toArray())
      assert.ok(q.x-p.x>.048&&q.x-p.x<.082,'Connector is not seated')
    }
  }
})

test('Fixed calipers on opposite sides trail the axle by the same distance',()=>{
  const world=createLayout()
  const {wheels}=world.cells[0][5].car
  const centres=wheels.map(({brake})=>{
    brake.updateMatrix()
    const mesh=points(brake.userData.asset,'red')
    return mesh.reduce((c,p)=>c.add(p.clone().applyMatrix4(brake.matrix)),new Vector3()).divideScalar(mesh.length)
  })
  for(const [i,{brake}] of wheels.entries()){
    const p=centres[i]
    const q=centres.find(v=>v.y*p.y<0&&Math.sign(v.x)===Math.sign(p.x))
    assert.ok(p.x<brake.position.x-.12)
    assert.ok(p.distanceTo(new Vector3(q.x,-q.y,q.z))<1e-6)
  }
})

test('Distance meshes keep their pivots, silhouette bounds and paint channels',()=>{
  const proxies=[...library.keys()].filter(name=>name.startsWith('L_'))
  assert.equal(proxies.length,11)
  const triangles=key=>library.get(key).reduce((n,m)=>n+m.indices.length/3,0)
  const paint=key=>library.get(key).some(m=>m.material==='EV_paint')
  for(const key of proxies){
    const source=key.slice(2)
    assert.ok(library.has(source),key+' has no full-resolution part')
    const shell=new Box3().setFromPoints(points(key))
    const original=new Box3().setFromPoints(points(source))
    for(const side of ['min','max']){
      for(const axis of ['x','y','z']){
        const offset=Math.abs(shell[side][axis]-original[side][axis])
        assert.ok(offset<.02,key+' '+side+' '+axis+' shifted '+offset+' m')
      }
    }
    assert.ok(triangles(key)<triangles(source),key+' did not reduce geometry')
    assert.equal(paint(key),paint(source),key+' changes the paint channel')
  }
})

test('Each charging camera and its sight lines clear the actual shelter columns',()=>{
  const layout=createLayout()
  const canopy=[]
  layout.root.traverse(o=>{if(o.userData.asset==='ChargeShelter')canopy.push(o.position)})
  assert.equal(canopy.length,8)
  const shell=[]
  for(const {vertices,indices} of library.get('ChargeShelter')){
    for(let i=0;i<indices.length;i+=3){
      shell.push(new Triangle(...[0,1,2].map(j=>vertices[indices[i+j]])))
    }
  }
  const near=new Vector3(),hit=new Vector3(),ray=new Ray()
  for(const {n,on} of layout.campus.charging){
    const [x,y]=chargingBay(n)
    const [at,eye]=chargeShot(n).map(p=>new Vector3(...p))
    const targets=[at]
    for(const u of [-1,0,1])for(const v of [-1,0,1]){
      targets.push(on?new Vector3(x-1.081+.072*u,y+1.986,.716+.042*v)
        :new Vector3(x+.224*u,y+3.128,1.192+.15*v))
      if(on)targets.push(new Vector3(x-1.13+.02*u,y+1.966+.022*v,.604+.064*u))
    }
    for(const origin of canopy){
      if(origin.distanceTo(eye)>13)continue
      const camera=eye.clone().sub(origin)
      for(const tri of shell){
        const gap=tri.closestPointToPoint(camera,near).distanceTo(camera)
        assert.ok(gap>.11,'Camera inside a column, charger '+(n+1))
      }
      for(const target of targets){
        ray.origin.copy(camera)
        ray.direction.subVectors(target,eye).normalize()
        for(const tri of shell){
          if(!ray.intersectTriangle(tri.a,tri.b,tri.c,false,hit))continue
          assert.ok(hit.distanceTo(camera)>eye.distanceTo(target),'Pillar blocks charger '+(n+1))
        }
      }
    }
  }
})
