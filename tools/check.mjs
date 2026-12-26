import {readFileSync} from 'node:fs'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
import {Box3,Vector3,AnimationMixer} from 'three'
import assert from 'node:assert/strict'
for(const name of ['auto','dom','szkola','praca','silownia','gory','nieznana']){
 const data=readFileSync(new URL('../public/models/'+name+'.glb',import.meta.url))
 const {scene,animations}=await new GLTFLoader().parseAsync(Uint8Array.from(data).buffer,'')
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
 console.log(name,data.length,ext.map(n=>n.toFixed(2)),animations[0].duration)
}
