import {chargeReadout} from './charging.js'
import {factorySurface} from './materials.js'
import * as T from 'three'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js'
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js'
import {STATIONS} from './simulation.js'
const PI=Math.PI
export async function rawData(key,files=globalThis.EV04_FILES){
  const file=files?.[key]
  let stream
  if(typeof file==='string'){
    // The self-contained HTML embeds the same compressed bytes as base64.
    const binary=atob(file)
    const data=new Uint8Array(binary.length)
    for(let i=0;i<binary.length;i++)data[i]=binary.charCodeAt(i)
    stream=new Blob([data]).stream()
  }else{
    const response=await fetch(file?.url??'./assets/'+key+'.glb',file?{integrity:file.integrity}:undefined)
    if(!response.ok)throw Error(key+' 模型下载失败 (HTTP '+response.status+')')
    if(!file)return response.arrayBuffer()
    stream=response.body
  }
  return new Response(stream.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()
}
// Combine the materials of each Blender part into vertex data. A single draw batch can now
// display all 24 forearms or all body colours while preserving metal / roughness differences.
function finishGeometry(node,groups){
  const g=node.geometry.clone()
  const m=node.material,n=g.getAttribute('position').count
  for(const key of Object.keys(g.attributes))if(!['position','normal'].includes(key))g.deleteAttribute(key)
  const paint=['EV_paint','EV_beamColour'].includes(m.name)
  const glass=m.transparent
  const cols=new Float32Array(n*3),style=new Float32Array(n*4)
  const gain=({EV_concrete:.54,EV_aisle:.68,EV_workzone:.83,EV_wall:.90,EV_white:.925})[m.name]??1
  const tint=[m.color.r*gain,m.color.g*gain,m.color.b*gain]
  const response=[m.roughness,m.metalness,m.emissive.getHex()!==0?m.emissiveIntensity:0,paint?1:0]
  for(let i=0;i<n;i++){
    cols.set(tint,i*3)
    style.set(response,i*4)
  }
  g.setAttribute('color',new T.BufferAttribute(cols,3))
  g.setAttribute('finish',new T.BufferAttribute(style,4))
  g.applyMatrix4(node.matrixWorld)
  g.rotateX(PI*.5)
  groups[glass?m.opacity<.4?'clear':'glass':'solid'].push(g)
}
export async function readAssets(onLoad){
  const library={}
  const loader=new GLTFLoader()
  const keys=['distance','vehicle','machines','facilities','structure','mech_detail','car_detail','powertrain','interior','inspection','line_equipment','marriage','hall_detail','campus_site','campus_hall','campus_transport','campus_body','campus_weld','campus_stamp','campus_paint','campus_infra','power_shop','plant_tools','extras','wheel_detail','cradle']
  let loaded=0
  await Promise.all(keys.map(async key=>{
    const gltf=await loader.parseAsync(await rawData(key),'')
    gltf.scene.updateMatrixWorld(true)
    for(const child of gltf.scene.children){
      const groups={solid:[],glass:[],clear:[]}
      child.traverse(m=>{if(m.isMesh)finishGeometry(m,groups)})
      library[child.name.slice(3)]=Object.entries(groups).filter(([,v])=>v.length).map(([type,geos])=>{
        const geo=mergeGeometries(geos)
        geo.computeBoundingSphere()
        return {geo,type}
      })
    }
    onLoad?.(++loaded,keys.length)
  }))
  return library
}
function texture(w,h,paint){
  const canvas=document.createElement('canvas')
  canvas.width=w;canvas.height=h
  paint(canvas.getContext('2d'),w,h)
  const t=new T.CanvasTexture(canvas)
  t.colorSpace=T.SRGBColorSpace;t.anisotropy=8
  return t
}
// Each close-up meter gets one bounded texture. Repaint only when its
// rounded reading changes. Never put changing values in the static sign cache.
function meterFace(mesh,n,reading){
  const {id,label,color,pct,kw}=chargeReadout(n,reading)
  const signature=label+pct+kw
  if(mesh.userData.face===signature)return
  mesh.userData.face=signature
  const material=mesh.material
  if(!material.map){
    material.map=texture(288,202,()=>{})
    material.needsUpdate=true
  }
  const g=material.map.image.getContext('2d')
  g.fillStyle='#0b1a29'
  g.fillRect(0,0,288,202)
  g.textBaseline='middle'
  g.font='bold 21px "Microsoft YaHei",sans-serif'
  g.textAlign='left'
  g.fillStyle='#d5e9ff'
  g.fillText(id,19,28)
  g.textAlign='right'
  g.fillStyle=color
  g.fillText(label,269,28)
  g.fillStyle='#304455'
  g.fillRect(18,50,252,2)
  g.textAlign='center'
  g.font=reading?'bold 55px Arial':'bold 34px "Microsoft YaHei",sans-serif'
  g.fillStyle='#f2ffff'
  g.fillText(pct,144,98)
  g.fillStyle='#304455'
  g.fillRect(18,136,252,9)
  g.fillStyle=color
  if(reading)g.fillRect(18,136,252*reading.pct/100,9)
  g.font='bold 24px Arial'
  g.fillText(kw,144,173)
  material.map.needsUpdate=true
}
const signs=new Map()
function plate({style,text,w,h},alert=false){
  const key=style+text+alert
  if(signs.has(key))return signs.get(key)
  const W=style==='wall'||style==='sub'?4096:1024
  const H=Math.max(192,Math.round(W*h/w))
  const map=texture(W,H,(g,width,height)=>{
    g.scale(width/1000,height/200)
    const label=(s,x,y,sz,fg,max,align='left')=>{
      g.fillStyle=fg;g.textBaseline='middle';g.textAlign=align
      g.font='bold '+sz+'px "Microsoft YaHei",Arial,sans-serif'
      g.fillText(s,x,y,max)
    }
    let st=STATIONS[text]
    if(style==='station'){
      g.fillStyle='#fbfaf4';g.fillRect(0,0,1000,200)
      g.fillStyle='#ffca21';g.fillRect(0,0,195,200)
      label(st.no,97,109,129,'#121a20',168,'center')
      label(st.name,223,79,87,'#0c1822',760)
      label(st.code+'   '+st.en,226,161,34,'#706b59',756)
    }else if(style==='status'){
      g.fillStyle=alert?'#741517':'#080d13';g.fillRect(0,0,1000,200)
      label(st.code,18,55,57,'#ffcf31',395)
      label(st.name,18,142,72,'#fcfdfd',730)
      label(alert?'●  FAULT':'●  ONLINE',978,52,41,alert?'#ffdfca':'#25f19c',269,'right')
    }else if(style==='hall'||style==='number'){
      label(text,500,102,style==='number'?205:166,style==='number'?'#101c22':'#fbfcfe',985,'center')
    }else{
      const fill=style==='sub'?'#c67d19':style==='room'?'#f3f4ef':'#101c22'
      if(style==='banner'){g.fillStyle='#f6f7f1';g.fillRect(0,0,1000,200);g.fillStyle='#ffc11c';g.fillRect(0,178,1000,22)}
      label(text,500,105,174,fill,992,'center')
    }
  })
  const m=new T.MeshBasicMaterial({map,transparent:false,alphaTest:.33,side:style==='banner'?T.FrontSide:T.DoubleSide,polygonOffset:true,polygonOffsetFactor:-1})
  m.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader.replace('#include <map_fragment>',T.ShaderChunk.map_fragment.replace('vMapUv','(gl_FrontFacing ? vMapUv : vec2(1.0 - vMapUv.x,vMapUv.y))'))}
  signs.set(key,m)
  return m
}
export function flatShadow(){
  const map=texture(128,128,(g,w,h)=>{
    const r=g.createRadialGradient(64,64,2,64,64,64)
    r.addColorStop(0,'rgba(0,0,0,.86)');r.addColorStop(.55,'rgba(0,0,0,.6)');r.addColorStop(1,'rgba(0,0,0,0)')
    g.fillStyle=r;g.fillRect(0,0,w,h)
  })
  return new T.MeshBasicMaterial({map,opacity:.65,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2})
}
function sunRig(scene,renderer){
  const light=new T.DirectionalLight(0xfff5e6,1.63)
  light.position.set(-23,54,27)
  light.shadow.mapSize.set(4096,4096)
  Object.assign(light.shadow.camera,{left:-55,right:55,top:45,bottom:-45,near:.4,far:148})
  light.shadow.normalBias=.032
  light.shadow.bias=-.00021
  light.shadow.radius=1.7
  light.castShadow=true
  scene.add(light,light.target)
  scene.add(new T.HemisphereLight(0xf6fbff,0xc5d3e5,1.59))
  const room=new RoomEnvironment()
  const pmrem=new T.PMREMGenerator(renderer)
  scene.environment=pmrem.fromScene(room,.04).texture
  scene.environmentIntensity=.445
  pmrem.dispose();room.dispose()
  return light
}
function effect(o){
  if(o.userData.rain){
    const pos=[]
    for(let j=0;j<430;j++){
      const x=(.75+.98*(j*.4727%1))*(j%2?1:-1),z=.34+2.51*(j*.11321%1),y=(j*.55123%1-.5)*6.65
      pos.push(x,y,z,x*.978,y+.012,z-.109)
    }
    const g=new T.BufferGeometry()
    g.setAttribute('position',new T.Float32BufferAttribute(pos,3))
    return new T.LineSegments(g,new T.LineBasicMaterial({color:0xb5f2ff,transparent:true,opacity:.79}))
  }
  if(o.userData.sign){
    const s=o.userData.sign
    const surface=s.style==='charger'?new T.MeshBasicMaterial({toneMapped:false}):plate(s)
    const plane=new T.PlaneGeometry(s.w,s.h).rotateX(PI*.5)
    // Match the -8 mm screen lettering offset baked in assemble.py. Never
    // draw in the same depth plane as the GLB's dark glass backing.
    if(s.style==='charger')plane.translate(0,-.008,0)
    return new T.Mesh(plane,surface)
  }
  if(o.userData.ring){
    const mat=new T.MeshBasicMaterial({color:0xffca0a,transparent:true,depthWrite:false,opacity:.86,side:T.DoubleSide})
    return new T.Mesh(new T.RingGeometry(3.061,3.207,96),mat)
  }
  if(o.userData.scan){
    const mat=new T.MeshBasicMaterial({color:0x39e7ff,transparent:true,depthWrite:false,opacity:.25,side:T.DoubleSide})
    return new T.Mesh(new T.PlaneGeometry(3.31,2.461).rotateY(PI*.5),mat)
  }
  if(o.userData.lamps){
    const mat=new T.MeshBasicMaterial({color:0xedffff,transparent:true,opacity:.84,side:T.DoubleSide})
    return new T.Mesh(new T.BoxGeometry(.016,1.299,.021),mat)
  }
}
export function createRenderer(canvas,layout,assets){
  const scene=new T.Scene()
  const renderer=new T.WebGLRenderer({canvas,alpha:true,antialias:true,powerPreference:'high-performance'})
  renderer.shadowMap.enabled=true
  renderer.shadowMap.type=T.PCFSoftShadowMap
  renderer.setClearColor(0x000000,0)
  scene.fog=new T.FogExp2(0xd7dad9,.00285)
  const sunlight=sunRig(scene,renderer)
  const root=layout.root
  root.rotation.x=-PI/2
  let quality=2
  const mats={lacquer:factorySurface('lacquer'),coating:factorySurface('coating'),solid:factorySurface('solid'),floor:factorySurface('floor'),glass:factorySurface('glass'),clear:factorySurface('clear')}
  const counts={},batches={},extras=[]
  root.traverse(o=>{
    const k=o.userData.asset
    if(k)counts[k]=(counts[k]||0)+1
    const fx=effect(o)
    if(fx){
      scene.add(fx);fx.matrixAutoUpdate=false
      o.userData.fx=fx;extras.push(fx)
    }
  })
  let shadowCount=0
  root.traverse(o=>{if(o.userData.shadow)shadowCount++})
  const fake=new T.InstancedMesh(new T.PlaneGeometry(),flatShadow(),shadowCount)
  fake.frustumCulled=false
  scene.add(fake)
  const batchList=[],oRange={},proxy={}
  for(const [k,n] of Object.entries(counts)){
    if(!assets[k])throw Error('缺少模型 '+k)
    // Distance bands in metres. Keep continuous outlines and moving shafts at all inspection distances.
    let range=k.startsWith('D_')?27:Infinity
    if(['D_DriveF','D_DriveR','D_Cooler','D_Pack','D_Shield','D_Cockpit','D_Seats'].includes(k))range=17
    if(['D_Operator','D_Technician','D_Crate','D_Seats','D_Cockpit','D_DriveF','D_DriveR'].includes(k))range=13
    if(k==='D_Wheel')range=15
    if(k==='D_RobotSocket'||k==='D_ChargeStand'||k==='D_ChargeLead')range=12
    if(k==='D_RobotLink'||k==='D_RobotFore'||k==='D_RobotBase')range=17
    if(['HubBolt','Spindle','Brake','BrakeL','Disc'].includes(k))range=34
    oRange[k]=[range===Infinity?Infinity:Math.min(8,range),range*.69,range].map(x=>x*x)
    function batch({geo,type}){
      const coated=['BodyFrame','BodyFloor','BareSkins'].includes(k)&&type==='solid'
      if(coated)geo.setAttribute('coatEdge',new T.InstancedBufferAttribute(new Float32Array(n),1).setUsage(T.DynamicDrawUsage))
      const lacquer=type==='solid'&&/^(D_)?(Shell|Door[LR][01])$/.test(k)
      const mesh=new T.InstancedMesh(geo,mats[k==='Floor'?'floor':coated?'coating':lacquer?'lacquer':type],n)
      mesh.name=k;mesh.frustumCulled=false
      mesh.instanceMatrix.setUsage(T.DynamicDrawUsage)
      mesh.setColorAt(0,new T.Color(1,1,1))
      mesh.instanceColor.setUsage(T.DynamicDrawUsage)
      mesh.castShadow=type==='solid'&&!k.startsWith('D_')&&!['Floor','Fence','Walls','Roof','Rail','Overhead','CampusGround','ProvingLoop','LotSpace'].includes(k)
      mesh.receiveShadow=type==='solid'
      scene.add(mesh);batchList.push(mesh)
      return mesh
    }
    batches[k]=assets[k].map(batch)
    if(assets['L_'+k]){
      const distance=k==='Shell'||k==='Truck'?34:k==='Wheel'?18:23
      proxy[k]={batches:assets['L_'+k].map(batch),range:[.5,.75,1].map(f=>(f*distance)**2)}
    }
  }
  const m=new T.Matrix4(),scratch=new T.Matrix4(),frustum=new T.Frustum(),sphere=new T.Sphere(),eye=new T.Vector3()
  const colors=new Map(),scratchPoint=new T.Vector3()
  function colour(h){
    if(!colors.has(h))colors.set(h,new T.Color(h||0xffffff))
    return colors.get(h)
  }
  function size(level=quality){
    quality=level
    const pr=Math.min(devicePixelRatio*(quality===0?.72:1),[.9,1.25,1.85][quality],Math.sqrt(4700000/(innerWidth*innerHeight)))
    renderer.setPixelRatio(pr)
    renderer.setSize(innerWidth,innerHeight,false)
    renderer.shadowMap.enabled=quality!==0
    const res=quality===2?4096:2048
    if(sunlight.shadow.mapSize.x!==res){
      sunlight.shadow.mapSize.set(res,res)
      sunlight.shadow.map?.dispose()
      sunlight.shadow.map=null
    }
  }
  size()
  // Follow the viewed bay with a tight shadow volume so tool contact remains legible.
  const targetLight=new T.Vector3(),sunOffset=new T.Vector3(-23,54,27)
  let lastExtent=-1
  function draw(camera,t,at){
    camera.updateMatrixWorld()
    frustum.setFromProjectionMatrix(m.multiplyMatrices(camera.projectionMatrix,camera.matrixWorldInverse))
    for(const batch of batchList)batch.count=0
    for(const o of extras)o.visible=false
    fake.count=0
    eye.copy(camera.position)
    layout.campus.refine(eye,quality)
    const distance=eye.distanceTo(at)
    scene.fog.density=layout.campus.root.visible?Math.min(.00165,.212/Math.max(1,distance)):.00285
    const extent=distance<4?5:distance<19?19:distance<36?36:distance<74?61:distance<158?96:distance<335?187:297
    if(lastExtent!==extent){
      const sc=sunlight.shadow.camera
      Object.assign(sc,{left:-extent,right:extent,top:extent*.89,bottom:-extent*.89,far:Math.max(148,extent*3.4)})
      sc.updateProjectionMatrix()
      sunlight.shadow.normalBias=Math.min(.038,extent*.00094)
      sunlight.shadow.bias=-Math.min(.000135,extent*.0000032)
      lastExtent=extent
    }
    const grid=extent*.024
    targetLight.set(Math.round(at.x/grid)*grid,0,Math.round(at.z/grid)*grid)
    sunlight.target.position.copy(targetLight)
    sunlight.position.copy(targetLight).addScaledVector(sunOffset,Math.max(1,extent/63))
    // Preorder visits the parent first. Skip matrices for closed halls and hidden kits.
    root.traverseVisible(o=>{
      o.updateWorldMatrix(false,false)
      const {asset,paint,shadow,fx,sign,alert,ring}=o.userData
      if(asset){
        const lod=proxy[asset]
        const limit=oRange[asset][quality]
        const d2=lod||limit<Infinity?eye.distanceToSquared(scratchPoint.setFromMatrixPosition(o.matrixWorld)):0
        if(d2>limit)return
        // Hysteresis prevents flicker when a vehicle stops at a distance boundary.
        if(lod)o.userData.low=d2>lod.range[quality]*(o.userData.low?.88:1)
        const set=lod&&o.userData.low?lod.batches:batches[asset]
        for(const b of set){
          sphere.copy(b.geometry.boundingSphere).applyMatrix4(o.matrixWorld)
          sphere.radius+=1.6
          if(!frustum.intersectsSphere(sphere))continue
          if(b.geometry.attributes.coatEdge)b.geometry.attributes.coatEdge.setX(b.count,o.userData.edge??3)
          b.setMatrixAt(b.count,o.matrixWorld)
          b.setColorAt(b.count,colour(alert?'#fb3428':paint))
          b.count++
        }
      }else if(shadow){
        scratch.makeScale(shadow[0],shadow[1],1)
        fake.setMatrixAt(fake.count++,m.multiplyMatrices(o.matrixWorld,scratch))
      }else if(fx){
        if(sign?.style==='charger'){
          const p=scratchPoint.setFromMatrixPosition(o.matrixWorld)
          if(eye.distanceToSquared(p)>225)return
          sphere.center.copy(p);sphere.radius=.31
          if(!frustum.intersectsSphere(sphere))return
          meterFace(fx,sign.text,o.userData.reading)
        }
        fx.visible=true;fx.matrix.copy(o.matrixWorld);fx.matrixWorldNeedsUpdate=true
        if(o.userData.rain)fx.matrix.elements[13]+=.26-(t*1.52%.427)
        if(sign?.style==='status')fx.material=plate(sign,!!alert)
        if(ring){
          fx.material.color.set(alert?0xff3924:0xffc711)
          fx.material.opacity=.64+.32*Math.cos(t*4)
        }
      }
    })
    for(const b of batchList){
      b.visible=b.count>0
      if(!b.visible)continue
      if(b.geometry.attributes.coatEdge)b.geometry.attributes.coatEdge.needsUpdate=true
      b.instanceMatrix.needsUpdate=b.instanceColor.needsUpdate=true
    }
    fake.instanceMatrix.needsUpdate=true
    renderer.render(scene,camera)
  }
  return {draw,size,renderer,scene}
}
