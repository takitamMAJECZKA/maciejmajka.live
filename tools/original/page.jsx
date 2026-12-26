'use client'
import {useState,useEffect,Suspense,useRef} from 'react'
import {Canvas,useFrame,useThree} from '@react-three/fiber'
import {OrbitControls,useGLTF,ContactShadows} from '@react-three/drei'
import {Box,House,GraduationCap,BriefcaseBusiness,Dumbbell,Car,MountainSnow,CircleQuestionMark,RotateCcw,Move,ZoomIn} from 'lucide-react'
const data=[
['dom','Dom','w domu',House],['szkola','Szkoła','w szkole',GraduationCap],['praca','Praca','w pracy',BriefcaseBusiness],['silownia','Siłownia','na siłowni',Dumbbell],['auto','Auto','w aucie',Car],['gory','Góry','w górach',MountainSnow],['nieznana','Nie wiadomo','kto wie gdzie?',CircleQuestionMark]]
function Model({id,onReady}){
 const {scene}=useGLTF('/models/'+id+'.glb',false)
 const ref=useRef()
 useEffect(()=>{onReady(id)},[id,onReady])
 const body=scene.getObjectByName("Maciej")
 const car=id==="auto"
 const {width,height}=useThree(s=>s.size)
 const camera=useThree(s=>s.camera)
 useEffect(()=>{camera.position.set(...(car?[8,3.8,-9]:[4,4.7,9]));camera.lookAt(0,0,0);camera.zoom=Math.min(width/6.4,height/(car?4.6:5.8));camera.updateProjectionMatrix()},[camera,width,height,car])
 useFrame(({clock})=>{
 const t=clock.elapsedTime
 const m=body
 if(m)m.scale.y=(id==='auto' ? 0.445 : 1)+(car ? .003:.014)*Math.sin(t*2.7)
 if(ref.current) ref.current.position.y+=((car?-.82:-1.3)-ref.current.position.y)*.12
 })
 return <group ref={ref} position={[0,-.55,0]}><primitive object={scene}/></group>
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
 <Canvas orthographic camera={{position:[4,4.7,9],zoom:85,near:.1,far:60}} gl={{alpha:true}} onCreated={({gl})=>gl.setClearAlpha(0)}>
 <hemisphereLight intensity={1.65} groundColor="#dccfea"/><directionalLight position={[-4,7,4]} intensity={2.2}/>
 <Suspense fallback={null}><Model key={id+key} id={id} onReady={setReady}/></Suspense>
 <ContactShadows position={[0,id==="auto"?-1.14:-1.62,0]} scale={10} opacity={.45} blur={2.6} far={4}/>
 <OrbitControls key={key} enablePan={false} minZoom={20} maxZoom={220} maxPolarAngle={1.63}/>
 </Canvas>
 <button title="Przywróć widok" onClick={()=>reset(key+1)}><RotateCcw size={19}/></button>
 </article>
 <footer><p><Move/> Przeciągnij, aby obrócić <ZoomIn/> Scroll, aby przybliżyć</p>
 <nav>{data.map(([k,name,,Icon],n)=><button key={k} aria-pressed={i===n} onClick={()=>{if(i!==n){setReady(null);set(n)}}}><Icon/>{name}</button>)}</nav>
 <small>Podgląd — klikaj statusy i zobacz, jak to będzie wyglądać.</small></footer>
 </main>
}



