import * as T from 'three'
import {OrbitControls} from 'three/addons/controls/OrbitControls.js'
import {factorySurface} from './materials.js'
import {flatShadow} from './render.js'
import {vehicle} from './layout.js'
import {paints} from './simulation.js'
import {renderTrail} from './navigation.js'

// Store shots in the same metric, Z-up coordinate system as the Blender scene.
export const views=[
  {id:'front',label:'前视',name:'前脸与车身',note:'矩阵式前灯 · 贯穿灯带 · 侧向感知相机',
    eye:[6.42,-7.12,2.68],aim:[.16,0,.706],fov:22.5},
  {id:'rear',label:'后视',name:'尾部与充电口',note:'分段式尾灯 · 后扰流板 · 右后翼子板充电口',
    eye:[-5.48,-6.78,2.14],aim:[-.27,0,.72],fov:24.2},
  {id:'wheel',label:'轮组',name:'轮毂与制动',note:'245/45 R20 · 五孔轮毂 · 114.3 mm 节圆',
    eye:[2.34,-2.24,.658],aim:[1.49,-.888,.368],fov:33},
  {id:'cockpit',label:'座舱',name:'驾驶舱',note:'仪表与中控为模型示意 · 拖动查看，滚轮缩放',
    eye:[-.253,.075,1.243],aim:[.705,.083,.804],fov:57},
  {id:'seats',label:'座椅',name:'内饰与座椅',note:'车门和玻璃已隐藏 · 座椅骨架与滑轨',
    eye:[1.073,-3.39,1.604],aim:[-.16,0,.787],fov:28},
  {id:'power',label:'三电',name:'双电驱与动力电池',note:'底盘剖视 · 前后电驱 · 8 组电池模组',
    eye:[3.86,-4.77,5.82],aim:[0,0,.22],fov:26}
]
const finishes=[['深海青',0],['冰川白',9],['流光银',4],['暮夜蓝',5],['莓果紫',2],['曜石黑',1]]
const toWorld=([x,y,z])=>new T.Vector3(x,z,-y)
const $=id=>document.getElementById(id)
const powertrain=['Pack','Shield','Cooler','DriveF','DriveR']
export function inspectionVehicle(){
  const root=new T.Group()
  root.rotation.x=-Math.PI/2
  const car=vehicle(root)
  function show(view,paint){
    car.place(8,1,0,paint)
    const cut=view==='power'
    for(const [name,part] of Object.entries(car.bits)){
      const glazing=name==='Glass'||name.startsWith('Door')
      part.visible=cut?powertrain.includes(name):view!=='seats'||!glazing
    }
    for(const {axle,disc,w,brake,bolts} of car.wheels){
      axle.visible=!cut
      disc.rotation.y=w.rotation.y=0
      for(const bolt of bolts)bolt.rotation.y=0
      brake.visible=true
    }
    root.updateMatrixWorld(true)
  }
  return {root,show,car}
}
// Only the vehicle sits in this light tent. The plant renderer, geometry buffers,
// cameras and production time remain intact when the operator returns to the line.
function studioLights(scene,renderer){
  const tent=new T.Scene()
  tent.background=new T.Color(.16,.19,.235)
  const plane=new T.PlaneGeometry(1,1)
  const lights=[
    [[1,5.4,1.2],7.8,3,[3.4,3.62,4.04]], [[.4,2.2,4.9],8,.44,[5.9,6.4,6.9]],
    [[-2.9,2.1,-4.4],6.3,1.14,[4.4,5.2,6.1]], [[5.7,1.6,-1.6],1.38,4,[4.2,3.93,3.5]],
    [[-5.6,2.1,1.8],1.47,3.7,[3.9,3.7,3.47]], [[0,-2,0],15,16,[.41,.42,.43]]
  ]
  for(const [pos,w,h,color] of lights){
    const panel=new T.Mesh(plane,new T.MeshBasicMaterial({color:new T.Color(...color),side:T.DoubleSide,toneMapped:false}))
    panel.position.set(...pos)
    panel.lookAt(0,.6,0)
    panel.scale.set(w,h,1)
    tent.add(panel)
  }
  const generator=new T.PMREMGenerator(renderer)
  const target=generator.fromScene(tent,.014,.05,40)
  scene.environment=target.texture
  scene.environmentIntensity=.82
  generator.dispose()
  plane.dispose()
  for(const mesh of tent.children)mesh.material.dispose()
  const key=new T.DirectionalLight(0xfff5ec,1.72)
  key.position.set(2.6,6,3.7)
  key.castShadow=true
  key.shadow.mapSize.set(2048,2048)
  Object.assign(key.shadow.camera,{left:-3.8,right:3.8,top:3.5,bottom:-3.5,near:.5,far:17})
  key.shadow.camera.updateProjectionMatrix()
  key.shadow.normalBias=.0023
  key.shadow.bias=-.000056
  key.shadow.radius=4
  const fill=new T.DirectionalLight(0xcbe3ff,.95)
  fill.position.set(-2,4,-5)
  scene.add(key,fill,new T.HemisphereLight(0xfafcff,0xdfe5e9,.72))
}
function floor(scene){
  const group=new T.Group()
  const receiver=new T.Mesh(new T.PlaneGeometry(32,32),new T.ShadowMaterial({opacity:.17}))
  receiver.rotation.x=-Math.PI/2
  receiver.receiveShadow=true
  group.add(receiver)
  const shade=flatShadow()
  function shadow(x,y,w,h,opacity){
    const layer=new T.Mesh(new T.PlaneGeometry(w,h),shade.clone())
    layer.material.opacity=opacity
    layer.position.set(x,.001,-y)
    layer.rotation.x=-Math.PI/2
    group.add(layer)
  }
  shadow(0,0,7.86,3.38,.68)
  shadow(0,0,6.14,2.62,.77)
  for(const x of [-1.48,1.48])for(const side of [-1,1]){
    shadow(x,.851*side,1.36,.966,.88)
    shadow(x,.851*side,.46,.475,.96)
  }
  scene.add(group)
  return group
}
function makeStage(renderer,assets){
  const scene=new T.Scene()
  studioLights(scene,renderer)
  const ground=floor(scene)
  const model=inspectionVehicle()
  const mats=Object.fromEntries(['solid','lacquer','glass','clear'].map(t=>[t,factorySurface(t)]))
  const batches=[]
  const refs=new Map()
  model.root.traverse(obj=>{
    const key=obj.userData.asset
    if(!key)return
    if(!refs.has(key))refs.set(key,[])
    refs.get(key).push(obj)
  })
  for(const [key,parts] of refs){
    for(const {type,geo} of assets[key]){
      const coat=type==='solid'&&/^(D_)?(Shell|Door[LR][01])$/.test(key)
      const mesh=new T.InstancedMesh(geo,mats[coat?'lacquer':type],parts.length)
      mesh.castShadow=mesh.receiveShadow=type==='solid'
      mesh.frustumCulled=false
      scene.add(mesh)
      batches.push({mesh,parts})
    }
  }
  function show(view,finish){
    model.show(view,paints[finish])
    ground.visible=view!=='power'
    const visible=new Set()
    model.root.traverseVisible(p=>visible.add(p))
    const color=new T.Color()
    for(const {mesh,parts} of batches){
      mesh.count=0
      for(const part of parts){
        if(!visible.has(part))continue
        mesh.setMatrixAt(mesh.count,part.matrixWorld)
        mesh.setColorAt(mesh.count++,color.set(part.userData.paint||0xffffff))
      }
      mesh.visible=mesh.count>0
      if(mesh.visible)mesh.instanceMatrix.needsUpdate=mesh.instanceColor.needsUpdate=true
    }
  }
  return {scene,show}
}

export function createInspection({renderer,assets,rig,invalidate,home}){
  const panel=$('studio')
  let stage,camera,orbit,returnLabel,returnTitle,dirty=true,active=false,index=0,finish=0
  const setPressed=(button,flag)=>button.setAttribute('aria-pressed',String(flag))
  const mark=()=>{dirty=true}
  function spin(value){
    orbit.autoRotate=value&&views[index].id!=='cockpit'
    setPressed($('studioSpin'),orbit.autoRotate)
    mark()
  }
  function resize(){
    if(!active)return
    const shot=views[index]
    camera.aspect=innerWidth/innerHeight
    const fit=Math.min(shot.id==='cockpit'?1.85:3.9,Math.max(.94,1.74/camera.aspect))
    camera.fov=2*Math.atan(Math.tan(shot.fov*Math.PI/360)*fit)*180/Math.PI
    camera.updateProjectionMatrix()
    mark()
  }
  function show(){
    const shot=views[index]
    const exterior=shot.id==='front'||shot.id==='rear'
    panel.dataset.view=shot.id
    panel.classList.toggle('studio-closeup',['wheel','seats','cockpit'].includes(shot.id))
    $('studioIndex').textContent='EV 04  /  0'+(index+1)+'  —  0'+views.length
    $('studioHeading').textContent=shot.name
    document.title=shot.label+' · 整车精检 · 新能源整车工厂'
    renderTrail($('studioTrail'),[{label:'厂区鸟瞰',to:'home'},{label:'整车精检',to:'front'},{label:shot.label}])
    $('studioNote').textContent=shot.note
    $('studioSpin').disabled=shot.id==='cockpit'
    $('studioFinish').hidden=!exterior
    $('studioPaint').textContent=finishes[finish][0]
    for(const b of panel.querySelectorAll('[data-finish]'))setPressed(b,+b.dataset.finish===finish)
    for(const b of panel.querySelectorAll('[data-shot]'))setPressed(b,+b.dataset.shot===index)
    stage.show(shot.id,finishes[finish][1])
    mark()
  }
  function select(i){
    index=(i+views.length)%views.length
    const shot=views[index]
    const inside=shot.id==='cockpit'
    spin(false)
    orbit.enableDamping=false
    orbit.update()
    orbit.minDistance=inside?.55:.175
    orbit.maxDistance=inside?1.12:16
    orbit.enablePan=!inside
    orbit.minPolarAngle=inside?.91:.025
    orbit.maxPolarAngle=inside?1.66:Math.PI*.495
    orbit.minAzimuthAngle=inside?-2.03:-Infinity
    orbit.maxAzimuthAngle=inside?-1.02:Infinity
    camera.position.copy(toWorld(shot.eye))
    orbit.target.copy(toWorld(shot.aim))
    resize()
    orbit.update()
    orbit.enableDamping=true
    show()
  }
  for(const [i,shot] of views.entries()){
    const b=document.createElement('button')
    b.dataset.shot=i
    b.title=shot.name+' ('+(i+1)+')'
    b.textContent=shot.label
    b.onclick=()=>select(i)
    $('studioShots').append(b)
  }
  for(const [i,[name,color]] of finishes.entries()){
    const b=document.createElement('button')
    b.dataset.finish=i
    b.title=name
    b.setAttribute('aria-label',name)
    b.style.setProperty('--chip',paints[color])
    b.onclick=()=>{finish=i;show()}
    $('studioFinish').append(b)
  }
  function open(){
    if(active)return
    if(!stage){
      stage=makeStage(renderer,assets)
      camera=new T.PerspectiveCamera(32,1,.012,64)
      orbit=new OrbitControls(camera,renderer.domElement)
      orbit.rotateSpeed=.57
      orbit.panSpeed=.53
      orbit.autoRotateSpeed=1.02
      orbit.dampingFactor=.114
      orbit.addEventListener('change',mark)
      orbit.addEventListener('start',()=>spin(false))
    }
    active=true
    returnTitle=document.title
    returnLabel=$('plant').getAttribute('aria-label')
    rig.orbit.enabled=false
    orbit.enabled=true
    document.body.classList.add('studio-active')
    panel.hidden=false
    $('plant').setAttribute('aria-label','可旋转缩放的 EV 04 整车精检模型')
    select(0)
    $('studioClose').focus({preventScroll:true})
  }
  function close(){
    if(!active)return
    active=false
    spin(false)
    orbit.enabled=false
    rig.orbit.enabled=true
    document.body.classList.remove('studio-active')
    panel.hidden=true
    document.title=returnTitle
    $('plant').setAttribute('aria-label',returnLabel)
    if(location.hash==='#studio')history.replaceState(null,'',location.href.split('#')[0])
    invalidate()
    $('studioOpen').focus({preventScroll:true})
  }
  $('studioSpin').onclick=()=>spin(!orbit.autoRotate)
  $('studioReset').onclick=()=>select(index)
  $('studioClose').onclick=close
  $('studioTrail').onclick=e=>{
    const target=e.target.closest('button')?.dataset.destination
    if(target==='home'){close();home()}
    if(target==='front')select(0)
  }
  function key(e){
    if(e.metaKey||e.altKey||e.ctrlKey)return
    if(e.repeat&&(e.code==='KeyI'||e.code==='Space')){e.preventDefault();return}
    if(e.key==='Escape'||e.code==='KeyI')close()
    else if(e.key==='ArrowLeft')select(index-1)
    else if(e.key==='ArrowRight')select(index+1)
    else if(/^[1-6]$/.test(e.key))select(+e.key-1)
    else if(e.code==='Space')spin(!orbit.autoRotate)
    else return
    e.preventDefault()
  }
  function draw(dt){
    orbit.update(dt)
    if(!dirty)return
    const current=renderer.toneMapping
    renderer.toneMapping=T.AgXToneMapping
    try{renderer.render(stage.scene,camera)}
    finally{renderer.toneMapping=current}
    dirty=false
  }
  return {open,close,draw,key,resize,get active(){return active}}
}
