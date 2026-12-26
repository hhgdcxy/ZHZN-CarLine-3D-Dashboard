import {build} from 'esbuild'
import {readFileSync, writeFileSync, readdirSync} from 'node:fs'
import {gzipSync} from 'node:zlib'
const read=name=>readFileSync(name,'utf8')
const bundle=await build({
  entryPoints:['src/main.js'],bundle:true,minify:true,
  legalComments:'inline',target:['chrome104','edge104','firefox118'],write:false,
  format:'iife',charset:'utf8'
})
const assets={}
for(const file of readdirSync('assets').filter(n=>n.endsWith('.glb'))){
  const binary=readFileSync('assets/'+file)
  assets[file.slice(0,-4)]=gzipSync(binary,{level:9}).toString('base64')
}
const js='globalThis.EV04_FILES='+JSON.stringify(assets)+';\n'+bundle.outputFiles[0].text
const page=read('src/screen.html')
  .replace('<!doctype html>',()=>`<!doctype html>\n<!-- Three.js\n${read('node_modules/three/LICENSE').trim()}\n-->`)
  .replace('/*STYLES*/',()=>read('src/screen.css')+'\n'+read('src/telemetry.css')+'\n'+read('src/campus.css'))
  .replace('/*APP*/',()=>js.replace(/<\/script/ig,'<\\/script'))
  .replace(/\r\n/g,'\n').replace(/[ \t]+$/gm,'')
writeFileSync('index.html',page)
console.log('index.html  '+(Buffer.byteLength(page)/1024/1024).toFixed(2)+' MiB  ·  '+Object.keys(assets).length+' GLB libraries')
