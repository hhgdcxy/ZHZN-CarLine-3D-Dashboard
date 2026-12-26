import {test} from 'node:test'
import assert from 'node:assert/strict'
import {createLayout,PACK_HOLES} from '../src/layout.js'
import {command,lineAt,axisResults} from '../src/telemetry.js'
import {readLine} from '../src/simulation.js'
import {Vector3} from 'three'
import {readFileSync,readdirSync} from 'node:fs'
const point=new Vector3()
test('Each scene part resolves to exactly one GLB object, including all close-up kits',()=>{
  const objects=new Set()
  for(const file of readdirSync('assets').filter(f=>f.endsWith('.glb'))){
    const data=readFileSync('assets/'+file)
    assert.equal(data.slice(0,4).toString(),'glTF')
    assert.equal(data.readUInt32LE(4),2)
    assert.equal(data.readUInt32LE(8),data.length)
    const gltf=JSON.parse(data.slice(20,20+data.readUInt32LE(12)).toString())
    for(const i of gltf.scenes[gltf.scene].nodes){
      const key=gltf.nodes[i].name.slice(3)
      assert.ok(!objects.has(key),'Duplicate '+key)
      objects.add(key)
    }
  }
  const plant=createLayout(),used=new Set()
  plant.root.traverse(o=>{if(o.userData.asset)used.add(o.userData.asset)})
  for(const key of used)assert.ok(objects.has(key),'Unknown asset '+key)
  assert.equal(plant.cells.flat().reduce((n,c)=>n+c.bots.length,0),24)
  assert.equal(plant.cells.flat().length,16)
})
test('CH-40 tools follow all 16 shield centres during lift and locking; #07 is the abnormal channel',()=>{
  const world=createLayout(),c=world.cells[0][3]
  const alarm=command(108,[],1)
  const record=lineAt(alarm.t,alarm.stops)
  const tools=axisResults(record)
  for(let i=0;i<300;i++){
    const p=i/300
    c.pose({...record,p,travel:0})
    c.root.updateMatrixWorld()
    c.packTools.forEach((o,j)=>{
      assert.equal(o.userData.alert,!tools.valid[j])
      if(p<.233||p>.808)return
      const [x,y]=PACK_HOLES[j]
      const target=point.set(x,y,.095).applyMatrix4(c.car.bits.Shield.matrixWorld)
      const end=o.getWorldPosition(new Vector3())
      assert.ok(target.distanceTo(end)<1e-6,'Head '+(j+1)+' misses the shield during '+p)
    })
  }
  c.pose(readLine(121.64))
  assert.equal(c.packTools.filter(o=>o.userData.alert).length,0)
})
test('Rotor and caliper stay on the axle during wheel delivery and only the rotor turns during transfer',()=>{
  const world=createLayout(),cell=world.cells[0][5]
  for(const t of [1,4,5,7,12,16,19,29,36,49,59,66,72]){
    const line=readLine(t)
    cell.pose(line);world.root.updateMatrixWorld()
    for(const {brake,disc,axle,w,side} of cell.car.wheels){
      assert.equal(brake.rotation.y,0)
      assert.equal(disc.rotation.y,w.rotation.y)
      assert.equal(brake.position.y,.852*side)
      if(t<6)assert.ok(Math.abs(axle.position.y-brake.position.y)>.5)
      if(t>21)assert.ok(Math.abs(axle.position.y-brake.position.y)<1e-6)
    }
  }
})
test('Full line, isolated, exploded, layered and fault poses all have finite world transforms',()=>{
  const world=createLayout()
  let visible=0
  for(const opts of [{},{single:true,selected:5},{single:true,selected:3,explode:1},{roofOn:true,levels:[1,1,1,1]},{scenario:1,hold:121.64},{scenario:2,hold:110.72}]){
    for(let t=0;t<153;t+=5){
      world.update(t,opts);world.root.updateMatrixWorld()
      world.root.traverseVisible(o=>{
        assert.ok(o.matrixWorld.elements.every(Number.isFinite))
        if(o.userData.asset)visible++
      })
      assert.equal(world.floor.visible,!opts.single)
    }
  }
  assert.ok(visible>100000)
})
