import {createHash} from 'node:crypto'
import {mkdirSync,readFileSync,writeFileSync} from 'node:fs'
import {resolve} from 'node:path'
import {fileURLToPath,pathToFileURL} from 'node:url'
import {gzipSync,gunzipSync} from 'node:zlib'

const root=fileURLToPath(new URL('../',import.meta.url))
const digest=content=>createHash('sha256').update(content).digest()

// Publish the exact script, CSS and gzip streams the offline file ships.
export function siteFiles(){
  const page=readFileSync(resolve(root,'index.html'),'utf8')
  const files=new Map()
  function save(label,ext,data){
    const bytes=Buffer.from(data),hash=digest(bytes)
    const path='assets/'+label+'-'+hash.toString('hex').slice(0,20)+'.'+ext
    files.set(path,bytes)
    if(ext!=='bin')files.set(path+'.gz',gzipSync(bytes,{level:9}))
    return {url:'/'+path,integrity:'sha256-'+hash.toString('base64')}
  }
  const source=page.match(/<script>globalThis\.EV04_FILES=(\{[^\n]+\});\n([\s\S]*?)<\/script>/)
  if(!source||!source[2].includes('integrity:'))throw Error('Run npm run build before publishing')
  const manifest={}
  for(const [name,encoded] of Object.entries(JSON.parse(source[1]))){
    if(!/^[a-z_]+$/.test(name))throw Error('Unexpected model name '+name)
    const compressed=Buffer.from(encoded,'base64')
    if(!gunzipSync(compressed).equals(readFileSync(resolve(root,'assets',name+'.glb'))))
      throw Error('Rebuild the offline file for '+name)
    manifest[name]=save(name,'bin',compressed)
  }
  const js=save('app','js','globalThis.EV04_FILES='+JSON.stringify(manifest)+';\n'+source[2])
  const html=page.replace(source[0],()=>'<script src="'+js.url+'" integrity="'+js.integrity+'"></script>')
    .replace(/<style>([\s\S]*?)<\/style>/,(_,body)=>{
      const css=save('app','css',body)
      return '<link rel="stylesheet" href="'+css.url+'" integrity="'+css.integrity+'">'
    })
  if(!Object.keys(manifest).length||/<style>|<script>/.test(html)||!html.includes('rel="stylesheet"'))
    throw Error('Unrecognized page template')
  files.set('index.html',Buffer.from(html))
  files.set('index.html.gz',gzipSync(html,{level:9}))
  return files
}

export function publish(base=resolve(root,'dist','carline')){
  const files=siteFiles()
  const id=digest(files.get('index.html')).toString('hex').slice(0,16)
  const out=resolve(base,id)
  mkdirSync(resolve(out,'site','assets'),{recursive:true})
  for(const [name,data] of files)writeFileSync(resolve(out,'site',name),data)
  for(const name of ['nginx.conf','Dockerfile','compose.yaml'])
    writeFileSync(resolve(out,name),readFileSync(resolve(root,'deploy',name)))
  return out
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href)console.log(publish())
