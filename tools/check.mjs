import {readFileSync} from 'node:fs'
import {GLTFLoader,MeshoptDecoder} from 'three-stdlib'
import {frameModel,framePortrait} from '../app/framing.mjs'
import {Box3,Vector3,AnimationMixer,PerspectiveCamera,Group} from 'three'
import assert from 'node:assert/strict'
// Node has no browser ImageBitmap. Decode each embedded texture for the loader.
import sharp from 'sharp'
globalThis.self=globalThis
globalThis.createImageBitmap=async blob=>{
 const {data,info}=await sharp(Buffer.from(await blob.arrayBuffer())).ensureAlpha().raw().toBuffer({resolveWithObject:true})
 return {data,width:info.width,height:info.height}
}
for(const name of ['auto','dom','szkola','praca','silownia','gory','nieznana']){
 const data=readFileSync(new URL('../public/models/'+name+'.glb',import.meta.url))
 const {scene,animations}=await new GLTFLoader().setMeshoptDecoder(typeof MeshoptDecoder==='function'?MeshoptDecoder():MeshoptDecoder).parseAsync(Uint8Array.from(data).buffer,'')
 let mapped=0
 let portraitFound=false
 const textures=new Set()
 scene.traverse(obj=>{
  if(obj.material?.map){
   const map=obj.material.map
   const uv=obj.geometry.getAttribute(map.channel ? 'uv'+map.channel : 'uv')
   assert(uv && map.image.width>0)
   textures.add(obj.material.name)
   if(name==='praca' && ['fffefa','fefffc'].includes(obj.material.name)){
    assert(uv.array.some(value=>value!==uv.array[0]),'missing checkout atlas UVs')
   }
   if(obj.material.name==='d89c78'){
    const values=uv.array
    assert(map.channel===1 && values.some(value=>value!==values[0]),name+' portrait UV')
    portraitFound=true
   }
   mapped++
  }
 })
 assert(portraitFound,name+' missing face texture')
 const jacket={dom:'deddd8',praca:'164633',gory:'492e29',szkola:'232933',nieznana:'252831'}[name]
 if(jacket)assert(textures.has(jacket),name+' missing outerwear texture')
 if(name==='praca')assert(textures.has('fffefa') && textures.has('fefffc'),'missing checkout graphics')
 assert(mapped>0,name+' has no mapped surfaces')
 const body=scene.getObjectByName('Maciej')
 assert(body && animations.length)
 const mixer=new AnimationMixer(scene)
 mixer.clipAction(animations[0]).play()
 const scale=body.scale.clone()
 mixer.update(1)
 assert(body.scale.distanceTo(scale)>.001)
 const bounds=new Box3().setFromObject(scene,true)
 const ext=bounds.getSize(new Vector3()).toArray()
 assert(ext.every(n=>n>1 && n<6))
 const group=new Group()
 group.position.y=name==='auto'?-.73:-1.08
 group.add(scene)
 const vertex=new Vector3()
 for(const [w,h] of [[360,410],[1200,460]]){
  if(['praca','gory','nieznana'].includes(name)){
   const camera=new PerspectiveCamera(26,w/h,.025,150)
   framePortrait(camera,scene,w,h,new Vector3())
   camera.updateMatrixWorld()
   scene.traverse(obj=>{
    if(obj.material?.name!=='d89c78')return
    const positions=obj.geometry.attributes.position
    for(let i=0;i<positions.count;i++){
     vertex.fromBufferAttribute(positions,i).applyMatrix4(obj.matrixWorld).project(camera)
     assert(Math.abs(vertex.x)<1 && Math.abs(vertex.y)<1,name+' portrait framing')
    }
   })
  }
  for(const rear of name==='auto'?[false,true]:[false]){
   const camera=new PerspectiveCamera(26,w/h,.025,150)
   frameModel(camera,scene,w,h,name==='auto',rear)
   camera.updateMatrixWorld()
   let extent=0
   scene.traverse(obj=>{
    if(!obj.isMesh)return
    const positions=obj.geometry.attributes.position
    for(let i=0;i<positions.count;i++){
     vertex.fromBufferAttribute(positions,i).applyMatrix4(obj.matrixWorld).project(camera)
     extent=Math.max(extent,Math.abs(vertex.x),Math.abs(vertex.y))
     if(!(Math.abs(vertex.z)<1))throw Error(name+' outside camera depth')
    }
   })
   assert(extent>.85 && extent<.95,name+' framing')
  }
 }
 console.log(name,data.length,ext.map(n=>n.toFixed(2)),animations[0].duration)
}
