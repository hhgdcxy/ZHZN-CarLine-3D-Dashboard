// Build a self-contained Python job for Blender --background from the same model sources used by MCP.
// Separate subprocess steps are deliberate: every group of models has its own local definitions.
import {existsSync,readFileSync,writeFileSync,mkdirSync} from 'node:fs'
import {resolve} from 'node:path'
import {spawnSync} from 'node:child_process'
import {chargeShot} from '../src/campusPlan.js'
import './snapshot.mjs'
import './hub-motion.mjs'
import './sequence.mjs'

const sets=[
  ['precision','profiles','fascia','upholstery','vehicle'],['precision','machines'],['structure'],['precision','workwear','facilities'],['precision','workwear','extras'],
  ['precision','lettering','wheeldetail'],['precision','cradle'],['precision','lettering','mechdetail'],
  ['precision','profiles','fascia','lettering','cardetail'],['precision','powertrain'],['precision','upholstery','lettering','interior'],
  ['precision','inspection'],['precision','linetools'],['precision','marriage'],['precision','hall_detail'],
  ['precision','campus_common','campus_site'],['precision','campus_common','campus_hall'],
  ['precision','profiles','campus_common','campus_transport'],
  ['precision','profiles','campus_common','campus_body'],['precision','campus_common','campus_stamp'],
  ['precision','campus_common','campus_weld'],['precision','campus_common','campus_paint'],['precision','campus_common','campus_infra'],
  ['precision','campus_common','power_shop'],['precision','campus_common','plant_tools'],['distance']
]
const read=n=>readFileSync('model/'+n+'.py','utf8')
const root=resolve(process.env.EV04_OUTPUT||'.').replaceAll('\\','/')
const font=process.env.EV04_FONT||'C:/Windows/Fonts/msyhbd.ttc'
const out=resolve('dist/build-ev04.py')
for(const d of ['dist',resolve(root,'preview'),resolve(root,'assets')])mkdirSync(d,{recursive:true})
let code=`import bpy, json, os
if not bpy.app.background:
    raise RuntimeError('Use Blender --background --factory-startup')
BASE = ${JSON.stringify(root)}
FONTFILE = ${JSON.stringify(font)}
if not os.path.exists(FONTFILE):
    raise FileNotFoundError('Set EV04_FONT to a Chinese TTF/TTC font before running npm run model:prepare')
`
for(const files of sets){
  const body=['base',...files].map(read).join('\n')
  const name='generate_'+files.at(-1)
  code+='\ndef '+name+'():\n'+body.split(/\r?\n/).map(line=>'    '+line).join('\n')+'\n'+name+'()\n'
}
code+='\nplacements, signs, stationNames=json.loads(r\'\'\''+readFileSync('model/pose.json','utf8')+'\'\'\')\n'+read('assemble')
code+='\nbayTarget,bayEye='+JSON.stringify(chargeShot(0))+'\nemptyTarget,emptyEye='+JSON.stringify(chargeShot(4))+'\nparkItems,parkSigns=json.loads(r\'\'\''+readFileSync('model/campus.json','utf8')+'\'\'\')\n'+read('park')
code+='\nmotion=json.loads(r\'\'\''+readFileSync('model/hub-motion.json','utf8')+'\'\'\')\n'+read('motion')
code+='\nsequence=json.loads(r\'\'\''+readFileSync('model/sequence.json','utf8')+'\'\'\')\n'+read('sequence')
code+='\nmake_sequence(json.loads(r\'\'\''+readFileSync('model/workshops.json','utf8')+'\'\'\'))\n'
code+='\n'+read('catalog')+'\n'+read('studio')
code+=`
bpy.context.window.scene=master
master.render.filepath='//preview/Blender.png'
# This job always runs with --factory-startup. Do not ship the starter cube.
starter=bpy.data.scenes.get('Scene')
if starter and {o.name for o in starter.objects}=={'Cube','Light','Camera'}:
    bpy.data.scenes.remove(starter)
bpy.ops.wm.save_as_mainfile(filepath=BASE+'/纯电总装车间.blend',compress=True,relative_remap=False)
`
writeFileSync(out,code)
console.log('Blender job: '+out)
if(process.argv.includes('--run')){
  if(!existsSync(font))throw Error('Set EV04_FONT to a Chinese TTF/TTC font.')
  const result=spawnSync(process.env.BLENDER_BIN||'blender',
    ['--background','--factory-startup','--python-exit-code','1','--python',out],{stdio:'inherit'})
  if(result.error)throw result.error
  process.exitCode=result.status??1
}
