'use client'
import {useState,useEffect,Suspense} from 'react'
import {Canvas,useThree} from '@react-three/fiber'
import {OrbitControls,useGLTF,ContactShadows,useAnimations} from '@react-three/drei'
import {Box,House,GraduationCap,BriefcaseBusiness,Dumbbell,Car,MountainSnow,CircleQuestionMark,RotateCcw,Move,ZoomIn} from 'lucide-react'
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js'
import {PMREMGenerator} from 'three'

function Studio(){
 const {gl,scene}=useThree()
 useEffect(()=>{
  const generator=new PMREMGenerator(gl)
  const studio=new RoomEnvironment()
  const map=generator.fromScene(studio,.035)
  scene.environment=map.texture
  scene.environmentIntensity=.83
  generator.dispose()
  studio.dispose()
  return ()=>{scene.environment=null;map.dispose()}
 },[scene,gl])
 return null
}
const data=[
['dom','Dom','w domu',House],['szkola','Szkoła','w szkole',GraduationCap],['praca','Praca','w pracy',BriefcaseBusiness],['silownia','Siłownia','na siłowni',Dumbbell],['auto','Auto','w aucie',Car],['gory','Góry','w górach',MountainSnow],['nieznana','Nie wiadomo','kto wie gdzie?',CircleQuestionMark]]
function Model({id,onReady}){
 const {scene,animations}=useGLTF('/models/'+id+'.glb',false)
 const {actions}=useAnimations(animations,scene)
 const car=id==='auto'
 const {width,height}=useThree(s=>s.size)
 const camera=useThree(s=>s.camera)
 useEffect(()=>{
  scene.traverse(obj=>{
   if(!obj.isMesh)return
   obj.castShadow=!obj.material.transparent
   obj.receiveShadow=true
   if(obj.material.transparent)obj.material.depthWrite=false
  })
  const action=actions[animations[0]?.name]
  action?.reset().play()
  onReady(id)
  return ()=>{action?.stop()}
 },[id,scene,actions,animations,onReady])
 useEffect(()=>{
  camera.position.set(...(car?[4.4,1.97,9]:[4,3.8,9]))
  camera.lookAt(0,0,0)
  camera.zoom=Math.min(width/(car?5:4.85),height/(car?2.75:4.11))
  camera.updateProjectionMatrix()
 },[camera,width,height,car])
 return <group position={[0,car?-.73:-1.08,0]}><primitive object={scene}/></group>
}
export default function Page(){
 const [i,set]=useState(0),[key,reset]=useState(0)
 const [ready,setReady]=useState(null)
 const [id,,label]=data[i]
 return <main>
 <header><strong><span><Box/></span>maciejmajka<b>.live</b></strong><aside><i/> Tryb podglądu</aside></header>
 <section>Maciej byłby teraz:<h1 aria-live='polite'>{label}</h1></section>
 <article>
 {ready!==id && <output>Ładowanie…</output>}
 <Canvas shadows orthographic camera={{position:[4,4.7,9],zoom:85,near:.1,far:60}} gl={{alpha:true}} onCreated={({gl})=>gl.setClearAlpha(0)}>
 <Studio/>
 <hemisphereLight intensity={.64} groundColor="#c9bbad"/>
 <directionalLight castShadow position={[3,6,4]} intensity={1.85} shadow-mapSize={[1536,1536]} shadow-normalBias={.012} shadow-camera-left={-3} shadow-camera-right={3} shadow-camera-top={3} shadow-camera-bottom={-3}/>
 <Suspense fallback={null}><Model key={id+key} id={id} onReady={setReady}/></Suspense>
 <ContactShadows position={[0,id==="auto"?-.735:-1.18,0]} scale={10} opacity={.45} blur={2.6} far={4}/>
 <OrbitControls key={key} enablePan={false} minZoom={20} maxZoom={650} maxPolarAngle={1.63}/>
 </Canvas>
 <button title="Przywróć widok" onClick={()=>reset(key+1)}><RotateCcw size={19}/></button>
 </article>
 <footer><p><Move/> Przeciągnij, aby obrócić <ZoomIn/> Scroll, aby przybliżyć</p>
 <nav>{data.map(([k,name,,Icon],n)=><button key={k} aria-pressed={i===n} onClick={()=>{if(i!==n){setReady(null);set(n)}}}><Icon/>{name}</button>)}</nav>
 <small>Podgląd — klikaj statusy i zobacz, jak to będzie wyglądać.</small></footer>
 </main>
}





