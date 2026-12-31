import assert from 'node:assert/strict'
import {setTimeout as pause} from 'node:timers/promises'
import {siteFiles} from './build-web.mjs'

const base=new URL(process.argv[2]||'https://carline.zhaohengime.com.cn/')
const local=['127.0.0.1','localhost'].includes(base.hostname)
if(!local&&base.protocol!=='https:')throw Error('Use HTTPS for the public site')
const files=siteFiles()
async function get(path,opts={}){
  const url=new URL(path,base)
  for(let attempt=1;;attempt++){
    try{
      return await fetch(url,{
        redirect:'manual',signal:AbortSignal.timeout(120000),headers:{'accept-encoding':'gzip'},...opts
      })
    }catch(error){
      const code=error.cause?.code
      if(attempt>=3||!['UND_ERR_CONNECT_TIMEOUT','UND_ERR_SOCKET','ECONNRESET','ETIMEDOUT','EAI_AGAIN'].includes(code))
        throw new Error('Request failed for '+url.pathname,{cause:error})
      console.warn(code,url.pathname,'retrying connection',attempt)
      await pause(500*attempt)
    }
  }
}
const queue=[...files.keys()].filter(k=>!k.endsWith('.gz'))
let bytes=0,models=0,hits=0
async function verify(path,key){
  const r=await get(path)
  assert.equal(r.status,200,path+' HTTP '+r.status)
  const type=path.endsWith('.js')?'javascript':path.endsWith('.css')?'text/css':path.endsWith('.bin')?'application/octet-stream':'text/html'
  assert.ok(r.headers.get('content-type')?.includes(type),path+' MIME type')
  const policy=r.headers.get('cache-control')||''
  assert.match(policy,key==='index.html'?/no-store/:/immutable/,path+' cache policy')
  const compressed=files.has(key+'.gz')
  assert.equal(r.headers.get('content-encoding'),compressed?'gzip':null,path+' content encoding')
  if(compressed)assert.match(r.headers.get('vary')||'',/accept-encoding/i,path+' encoding variants')
  if(key==='index.html'){
    assert.match(r.headers.get('content-security-policy')||'',/script-src 'self'/)
    assert.notEqual(r.headers.get('x-carline-cache'),'HIT','HTML must come from the current release')
  }else if(r.headers.get('x-carline-cache')==='HIT')hits++
  const data=Buffer.from(await r.arrayBuffer())
  assert.ok(data.equals(files.get(key)),path+' bytes do not match the local build')
  if(key.endsWith('.bin'))models++
  bytes+=data.length
}
await verify('/','index.html')
console.log('Homepage matches the local release')
async function worker(){
  while(queue.length){
    const name=queue.shift()
    await verify('/'+name,name)
  }
}
await Promise.all(Array.from({length:4},worker))
assert.equal((await get('/healthz')).status,local?204:404,'health check visibility')
assert.equal((await get('/assets/missing.bin')).status,404,'unknown asset')
if(!local){
  const check=new URL('/index.html?check=carline',base)
  const r=await get(check.href.replace(/^https:/,'http:'))
  assert.ok([301,308].includes(r.status))
  assert.equal(r.headers.get('location'),check.href)
  assert.equal((await get('http://'+base.host+'/.well-known/acme-challenge/carline-test')).status,404)
  for(const suffix of ['.js','.css','.bin']){
    const name=[...files.keys()].find(k=>k.endsWith(suffix))
    const repeat=await get('/'+name,{method:'HEAD'})
    assert.equal(repeat.status,200,name)
    assert.equal(repeat.headers.get('x-carline-cache'),'HIT',name+' warm cache')
  }
  console.log('Edge cache verified for JS, CSS and model streams. Initial hits:',hits)
}
console.log('All checks passed:',base.origin,models,'GLBs, CSS, JS, both HTML routes,',bytes,'decoded bytes')
