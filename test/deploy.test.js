import {test} from 'node:test'
import assert from 'node:assert/strict'
import {createHash} from 'node:crypto'
import {readFileSync,readdirSync} from 'node:fs'
import {gzipSync,gunzipSync} from 'node:zlib'
import {siteFiles} from '../deploy/build-web.mjs'
import {rawData} from '../src/render.js'

test('Published HTML, external scripts, styles and all model streams match the offline build',async()=>{
  const files=siteFiles()
  const page=files.get('index.html').toString()
  const offline=readFileSync('index.html','utf8')
  assert.ok(page.length<50000)
  assert.doesNotMatch(page,/<style>|<script>|globalThis\.EV04_FILES|https?:\/\/(?!www\.w3\.org|threejs\.org|opensource\.org)/)
  const check=({url,integrity})=>{
    const body=files.get(url.slice(1))
    assert.ok(body,url)
    const digest=createHash('sha256').update(body).digest()
    assert.ok(url.includes('-'+digest.toString('hex').slice(0,20)+'.'))
    assert.equal(integrity,'sha256-'+digest.toString('base64'))
    return body
  }
  const refs=Array.from(page.matchAll(/(?:src|href)="(\/assets\/[^"]+)" integrity="([^"]+)"/g),m=>({url:m[1],integrity:m[2]}))
  assert.equal(refs.length,2)
  const [css,app]=refs.map(check)
  assert.equal(css.toString(),offline.match(/<style>([\s\S]*?)<\/style>/)[1])
  const data=app.toString().match(/^globalThis\.EV04_FILES=(\{[^\n]+\});\n([\s\S]*)$/)
  assert.equal(data[2],offline.match(/<script>globalThis\.EV04_FILES=\{[^\n]+\};\n([\s\S]*?)<\/script>/)[1])
  const manifest=JSON.parse(data[1])
  assert.deepEqual(Object.keys(manifest).sort(),readdirSync('assets').filter(n=>n.endsWith('.glb')).map(n=>n.slice(0,-4)).sort())
  for(const [name,ref] of Object.entries(manifest)){
    const packed=check(ref)
    assert.ok(ref.url.endsWith('.bin'))
    const model=readFileSync('assets/'+name+'.glb')
    assert.ok(gunzipSync(packed).equals(model),name)
    const source={...ref,url:'data:application/octet-stream;base64,'+packed.toString('base64')}
    assert.ok(Buffer.from(await rawData(name,{[name]:source})).equals(model),name)
  }
  for(const path of ['index.html',...refs.map(r=>r.url.slice(1))])
    assert.ok(gunzipSync(files.get(path+'.gz')).equals(files.get(path)))
  assert.equal(files.size,6+Object.keys(manifest).length)
})

test('Model loading rejects a swapped stream even when it is valid gzip',async()=>{
  const integrity='sha256-'+createHash('sha256').update(gzipSync('intended')).digest('base64')
  const url='data:application/octet-stream;base64,'+gzipSync('replacement').toString('base64')
  await assert.rejects(rawData('example',{example:{url,integrity}}),TypeError)
})
