import {createServer} from 'node:http'
import {readFile} from 'node:fs/promises'
const port=Number(process.env.PORT)||4276
const host='127.0.0.1'
const server=createServer(async(req,res)=>{
  const url=req.url.split('?')[0]
  if(!['/','/index.html'].includes(url)){res.writeHead(404);res.end();return}
  try{
    const html=await readFile(new URL('./index.html',import.meta.url))
    res.writeHead(200,{'Content-Type':'text/html; charset=utf-8','Cache-Control':'no-store'})
    res.end(html)
  }catch{res.writeHead(500);res.end('Please run npm run build')}
})
server.listen(port,host,()=>console.log('http://'+host+':'+port+'/'))
