import * as T from 'three'

// Seamless microtexture in world metres for the poured floor. Precompute once per scene.
// R: fine surface grain, G: long-wave tone and finish variation. Stored in linear space.
function concreteTexture(){
  let seed=4204
  const rand=()=>((seed=Math.imul(seed,1664525)+1013904223)>>>0)/4294967296
  const res=512
  const bytes=new Uint8Array(res*res*4)
  const fade=t=>t*t*(3-2*t)
  const lattice=size=>{
    const values=Float32Array.from({length:size*size},rand)
    const at=(x,y)=>values[(x%size)+(y%size)*size]
    return (i,j)=>{
      const a=i*size/res,b=j*size/res,x=Math.floor(a),y=Math.floor(b)
      const p=fade(a-x),q=fade(b-y)
      return (1-q)*((1-p)*at(x,y)+p*at(x+1,y))+q*((1-p)*at(x,y+1)+p*at(x+1,y+1))
    }
  }
  const octaves=[4,8,16,32,64,128].map(lattice)
  for(let j=0;j<res;j++)for(let i=0;i<res;i++){
    const k=(j*res+i)*4
    let v=0
    for(let n=0;n<octaves.length;n++)v+=octaves[n](i,j)*(.279-.045*n)
    bytes[k]=Math.round(rand()*255)
    bytes[k+1]=Math.round(v*255)
    bytes[k+2]=Math.round(255*rand())
    bytes[k+3]=255
  }
  const t=new T.DataTexture(bytes,res,res)
  t.wrapS=t.wrapT=T.RepeatWrapping
  t.generateMipmaps=true
  t.magFilter=T.LinearFilter
  t.minFilter=T.LinearMipmapLinearFilter
  t.anisotropy=4
  t.needsUpdate=true
  return t
}
export function factorySurface(type){
  const floor=type==='floor',lacquer=type==='lacquer'
  const transparent=type==='clear'||type==='glass'
  const grain=floor?concreteTexture():null
  const Material=lacquer?T.MeshPhysicalMaterial:T.MeshStandardMaterial
  const m=new Material({side:T.DoubleSide,vertexColors:true,metalness:1,roughness:1,
    transparent,opacity:type==='glass'?.84:type==='clear'?.211:1,
    depthWrite:!transparent,envMapIntensity:1,forceSinglePass:true})
  if(lacquer){m.clearcoat=.6;m.clearcoatRoughness=.148}
  m.customProgramCacheKey=()=>'ev04-'+type
  m.onBeforeCompile=s=>{
    const coating=type==='coating'
    const decal=floor?'varying vec2 floorUV;':coating?'varying vec2 coatDistance;':''
    const coord=floor?'floorUV = (modelMatrix * instanceMatrix * vec4(position,1.)).xz;':coating?'coatDistance=vec2(position.x-coatEdge,finish.w);':''
    if(floor)s.uniforms.grainMap={value:grain}
    s.vertexShader=(coating?'attribute float coatEdge;':'')+'attribute vec4 finish; varying vec4 fStyle; '+decal+'\n'+s.vertexShader
      .replace('#include <color_vertex>',`
        vColor = mix(color,instanceColor,finish.w);
        fStyle = finish;
        ${coord}`)
    let surfaceCode='float roughnessFactor = fStyle.x;'
    if(coating)surfaceCode+=`
        float unpainted = smoothstep(-.09,.09,coatDistance.x)*coatDistance.y;
        diffuseColor.rgb = mix(diffuseColor.rgb,vec3(.56,.58,.55),unpainted);
        roughnessFactor = mix(roughnessFactor,.66,unpainted);
    `
    if(floor){
      surfaceCode+=`
        vec3 grit = texture2D(grainMap, floorUV/13.4).rgb - vec3(0.5);
        vec3 speck = texture2D(grainMap, floorUV/1.97).rgb - vec3(0.5);
        float pad = 1.0 - smoothstep(1.28,1.44,abs(abs(floorUV.y-15.33)));
        float lane = abs(floorUV.y-12.277);
        float track = (1.0-smoothstep(.063,.175,abs(lane-.489+grit.y*.044)));
        float path = (1.0-smoothstep(.069,.201,abs(abs(floorUV.y+12.607)-.46)));
        float scuff = max(path,track)*smoothstep(-.31,.151,grit.y+.64*speck.y);
        diffuseColor.rgb *= 1.0 + grit.y*.52 + grit.r*.098 + speck.r*.12 + speck.y*.123 - scuff*.18;
        roughnessFactor = clamp(fStyle.x - .23 + grit.y*.174 + speck.g*.127 - pad*.035, .28, .75);
      `
    }
    s.fragmentShader='varying vec4 fStyle; '+decal+(floor?'uniform sampler2D grainMap;':'')+'\n'+s.fragmentShader
      .replace('#include <roughnessmap_fragment>',surfaceCode)
      .replace('#include <lights_physical_fragment>',lacquer?'#include <lights_physical_fragment>\nmaterial.clearcoat *= fStyle.w;':'#include <lights_physical_fragment>')
      .replace('#include <metalnessmap_fragment>','float metalnessFactor = fStyle.y;')
      .replace('#include <emissivemap_fragment>','totalEmissiveRadiance += fStyle.z*diffuseColor.rgb;')
  }
  return m
}
