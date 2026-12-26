import {test} from 'node:test'
import assert from 'node:assert/strict'
import {inspectionVehicle,views} from '../src/studio.js'
import {paints} from '../src/simulation.js'

test('Every pair of inspection views restores its own body, glazing and drivetrain',()=>{
  const model=inspectionVehicle()
  for(const a of views)for(const b of views){
    model.show(a.id,paints[3])
    model.show(b.id,paints[0])
    const seen=new Set()
    model.root.traverseVisible(o=>{if(o.userData.asset)seen.add(o.userData.asset)})
    for(const name of ['Shell','Glass','Seats','DoorL0','DoorL1','DoorR0','DoorR1','Cockpit','Wheel']){
      const glazing=name.startsWith('Door')||name==='Glass'
      const expected=b.id!=='power'&&!(glazing&&b.id==='seats')
      for(const key of [name,'D_'+name]){
        assert.equal(seen.has(key),expected,a.id+' to '+b.id+' / '+key)
      }
    }
    for(const name of ['DriveF','DriveR','Pack','Shield','Cooler','Disc','Brake','BrakeL']){
      assert.ok(seen.has(name),a.id+' to '+b.id+' / '+name)
    }
    for(const part of Object.values(model.car.bits)){
      assert.equal(part.userData.paint,paints[0])
      assert.equal(part.userData.detail.userData.paint,paints[0])
    }
    for(const {disc,w,bolts} of model.car.wheels){
      assert.equal(disc.rotation.y,0)
      assert.equal(w.rotation.y,0)
      assert.equal(bolts.length,5)
      for(const bolt of bolts)assert.equal(bolt.rotation.y,0)
    }
  }
})
