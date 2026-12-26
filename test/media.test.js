import {test} from 'node:test'
import assert from 'node:assert/strict'
import {existsSync,readFileSync,readdirSync} from 'node:fs'
import {rawData} from '../src/render.js'

// Match the two committed video streams to the Blender timelines. These files
// are conventional, non-fragmented MP4, with one silent AVC video track each.
const videos=[
  ['EV00_0001-1349.mp4',1920,1080,1349],
  ['FN60_0001-0428.mp4',1280,720,428]
]
for(const [name,width,height,frames] of videos)test(name+' has a complete 30 fps H.264 track',()=>{
  const file=readFileSync('preview/'+name)
  function box(id,from=0){
    const i=file.indexOf(id,from)
    assert.ok(i>=4,'Missing '+id)
    const size=file.readUInt32BE(i-4)
    assert.ok(size>=8&&i-4+size<=file.length,'Truncated '+id)
    return i
  }
  const moov=box('moov'),data=box('mdat'),media=box('mdhd',moov)
  const avc=box('avc1',box('stsd',moov)),samples=box('stsz',moov)
  assert.equal(file.readUInt16BE(avc+28),width)
  assert.equal(file.readUInt16BE(avc+30),height)
  assert.equal(file.readUInt32BE(samples+12),frames)
  assert.equal(file.readUInt32BE(media+20)*30,file.readUInt32BE(media+16)*frames)
  let bytes=0
  for(let i=0;i<frames;i++){
    const size=file.readUInt32BE(samples+16+i*4)
    assert.ok(size>0)
    bytes+=size
  }
  assert.equal(bytes,file.readUInt32BE(data-4)-8)
})

test('Local README links resolve and the offline page embeds its models',async()=>{
  const doc=readFileSync('README.md','utf8')
  for(const [,target] of doc.matchAll(/\]\(([^)]+)\)/g)){
    if(!target.includes('://'))assert.ok(existsSync(target),target)
  }
  const html=readFileSync('index.html','utf8')
  const embedded=html.match(/globalThis\.EV04_FILES=(\{[^\n]+\});\n/)
  assert.ok(embedded,'Expected embedded GLB dictionary')
  const files=JSON.parse(embedded[1])
  const names=readdirSync('assets').filter(n=>n.endsWith('.glb')).sort()
  assert.deepEqual(Object.keys(files).map(k=>k+'.glb').sort(),names)
  for(const name of names){
    const buffer=await rawData(name.slice(0,-4),files)
    assert.equal(Buffer.compare(Buffer.from(buffer),readFileSync('assets/'+name)),0,name)
  }
  assert.doesNotMatch(html,/<script\b[^>]*\bsrc=|<link\b[^>]*\brel="stylesheet"/i)
  assert.match(html.split('<script>')[0],/\sid="vinTrace"/)
})
