import {test} from 'node:test'
import assert from 'node:assert/strict'
import {existsSync,readFileSync,readdirSync} from 'node:fs'
import {rawData} from '../src/render.js'
import {SECTORS} from '../src/campusPlan.js'

// Match the committed video streams to the Blender timelines. These files
// are conventional, non-fragmented MP4, with one silent AVC video track each.
const videos=[
  ['Workshops_0001-2400.mp4',1920,1080,2400],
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

test('Workshop subtitles cover 42 shots without gaps and identify each sector at its first frame',()=>{
  const cues=readFileSync('preview/Workshops_0001-2400.srt','utf8').trim().replaceAll('\r','').split('\n\n')
  function frameAt(code){
    assert.match(code,/^00:[0-5]\d:[0-5]\d,\d{3}$/)
    const [,minutes,seconds,millis]=code.split(/[:,]/).map(Number)
    const ms=(60*minutes+seconds)*1000+millis
    const frame=Math.round(ms*30/1000)
    assert.equal(Math.round(frame*1000/30),ms,'Cue falls between video frames')
    return frame
  }
  assert.equal(cues.length,42)
  const chapters=[]
  let next=0
  for(const [i,cue] of cues.entries()){
    const lines=cue.split('\n')
    assert.equal(lines.length,3)
    assert.equal(lines[0],String(i+1))
    const [from,to]=lines[1].split(' --> ').map(frameAt)
    assert.equal(from,next)
    assert.ok(to>from)
    next=to
    const [sector,action]=lines[2].split(' · ')
    const id=sector.slice(0,2)
    assert.equal(sector,id+' '+SECTORS[Number(id)].name)
    assert.ok(action?.trim())
    if(chapters.at(-1)?.[0]!==id)chapters.push([id,from+1])
  }
  assert.equal(next,2400)
  assert.deepEqual(chapters,[
    ['10',1],['11',451],['01',901],['02',1081],['03',1261],
    ['05',1471],['06',1891],['07',1981],['08',2161],['09',2281]
  ])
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
  const controls=html.split('<script>')[0]
  for(const id of ['vinTrace','studioOpen','studioShots','studioFinish','studioClose','plugMap']){
    assert.ok(controls.includes('id="'+id+'"'),id)
  }
})

test('The linked Blender gallery contains complete full-HD PNG and WebP stills',()=>{
  const doc=readFileSync('README.md','utf8')
  const paths=new Set(Array.from(doc.matchAll(/\]\((preview\/[^)]+\.(?:png|webp))\)/g),m=>m[1]))
  assert.ok(paths.size>=24)
  for(const path of paths){
    const b=readFileSync(path)
    let w,h
    if(path.endsWith('.png')){
      assert.equal(b.toString('hex',0,8),'89504e470d0a1a0a',path)
      assert.equal(b.toString('ascii',b.length-8,b.length-4),'IEND',path)
      w=b.readUInt32BE(16)
      h=b.readUInt32BE(20)
    }else{
      assert.equal(b.toString('ascii',0,4),'RIFF',path)
      assert.equal(b.readUInt32LE(4)+8,b.length,path)
      assert.equal(b.toString('ascii',8,12),'WEBP',path)
      const kind=b.toString('ascii',12,16)
      if(kind==='VP8X'){
        w=b.readUIntLE(24,3)+1
        h=b.readUIntLE(27,3)+1
      }else if(kind==='VP8L'){
        const bits=b.readUInt32LE(21)
        w=(bits&16383)+1
        h=((bits>>>14)&16383)+1
      }else{
        assert.equal(kind,'VP8 ',path)
        w=b.readUInt16LE(26)&16383
        h=b.readUInt16LE(28)&16383
      }
    }
    assert.deepEqual([w,h],[1920,1080],path)
  }
})
