'use client'

import { Component, Suspense, useEffect, useRef, useState } from 'react'
import { Canvas, useThree } from '@react-three/fiber'
import { ContactShadows, OrbitControls, useAnimations, useGLTF } from '@react-three/drei'
import { ArrowLeft, ArrowRight, Eye, MapPin, Minus, Plus, RotateCcw, Rotate3D, UserRound, Car } from 'lucide-react'
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js'
import { PMREMGenerator } from 'three'
import { frameModel, framePortrait } from './framing.mjs'

const places = [
  ['dom', 'Dom', 'W domu'],
  ['szkola', 'Szkoła', 'W szkole'],
  ['praca', 'Praca', 'W Żabce'],
  ['silownia', 'Siłownia', 'Na siłowni'],
  ['auto', 'Auto', 'W aucie'],
  ['gory', 'Góry', 'W górach'],
  ['nieznana', 'Nie wiadomo', 'Kto wie gdzie?']
]

function Studio() {
  const { gl, scene } = useThree()
  useEffect(() => {
    const generator = new PMREMGenerator(gl)
    const studio = new RoomEnvironment()
    const map = generator.fromScene(studio, .028)
    scene.environment = map.texture
    scene.environmentIntensity = .78
    generator.dispose()
    studio.dispose()
    return () => {
      scene.environment = null
      map.dispose()
    }
  }, [scene, gl])
  return <>
    <hemisphereLight intensity={.48} groundColor="#c8b7a3" />
    <directionalLight castShadow position={[3, 6, 4]} color="#fff4e8" intensity={2.1}
      shadow-mapSize={[2048, 2048]} shadow-normalBias={.006} shadow-bias={-.00012}
      shadow-camera-left={-3} shadow-camera-right={3} shadow-camera-top={3} shadow-camera-bottom={-3} />
    <directionalLight position={[-4, 3, -4]} color="#deeaff" intensity={1.18} />
  </>
}

function Model({ id, onReady, view, controls, reset }) {
  const { scene, animations } = useGLTF('/models/' + id + '.glb', false)
  const { actions } = useAnimations(animations, scene)
  const { camera, gl, size: { width, height } } = useThree()
  const car = id === 'auto'
  useEffect(() => {
    scene.traverse(obj => {
      if (!obj.isMesh) return
      obj.castShadow = !obj.material.transparent
      obj.receiveShadow = true
      if (obj.material.transparent) obj.material.depthWrite = false
      if (obj.material.map) obj.material.map.anisotropy = Math.min(8, gl.capabilities.getMaxAnisotropy())
    })
    const action = actions[animations[0]?.name]
    if (!window.matchMedia('(prefers-reduced-motion: reduce)').matches) action?.reset().play()
    onReady(id)
    return () => action?.stop()
  }, [id, scene, actions, animations, onReady, gl])

  useEffect(() => {
    const orbit = controls.current
    if (!orbit) return
    const rear = view === 'rear'
    orbit.target.set(rear ? -1.47 : 0, 0, 0)
    if (view === 'portrait') {
      framePortrait(camera, scene, width, height, orbit.target)
    } else frameModel(camera, scene, width, height, car, rear)
    orbit.update()
  }, [camera, width, height, car, view, scene, controls, reset])

  return <group position={[0, car ? -.73 : -1.08, 0]}><primitive object={scene} /></group>
}

class SceneBoundary extends Component {
  state = { failed: false }
  static getDerivedStateFromError() { return { failed: true } }
  componentDidUpdate(previous) {
    if (this.state.failed && previous.id !== this.props.id) this.setState({ failed: false })
  }
  render() {
    return this.state.failed ? this.props.fallback : this.props.children
  }
}

function Tool({ label, children, ...props }) {
  return <button aria-label={label} title={label} {...props}>{children}</button>
}

export default function Page() {
  const [index, setIndex] = useState(0)
  const [ready, setReady] = useState(null)
  const [view, setView] = useState('full')
  const [reset, setReset] = useState(0)
  const [rotating, setRotating] = useState(false)
  const controls = useRef(null)
  const [id, , label] = places[index]
  const loaded = ready === id
  const portrait = ['praca', 'gory', 'nieznana'].includes(id)

  function restore() {
    setRotating(false)
    setView('full')
    setReset(n => n + 1)
  }

  function select(next) {
    restore()
    if (next === index) return
    setReady(null)
    setIndex(next)
  }

  function zoom(factor) {
    const orbit = controls.current
    if (!orbit) return
    const position = orbit.object.position
    position.sub(orbit.target).multiplyScalar(factor).add(orbit.target)
    orbit.update()
  }

  const still = <img className="still" src={`/previews/${id}.webp`} alt={label} />
  return <main>
    <header>
      <strong><MapPin size={31} strokeWidth={2.6} />maciejmajka<b>.live</b></strong>
      <aside><Eye size={16} /> Tryb podglądu</aside>
    </header>
    <section>
      Gdzie jest Maciej?
      <h1 aria-live="polite">{label}{id !== 'nieznana' && <b>.</b>}</h1>
    </section>
    <article aria-label="Interaktywny model 3D">
      <SceneBoundary id={id} fallback={still}>
        {!loaded && <div className="loading" role="status">{still}<span>Ładowanie 3D…</span></div>}
        <Canvas shadows dpr={[1, 2]} camera={{ position: [4, 4.7, 9], fov: 26, near: .025, far: 150 }}
          gl={{ alpha: true, antialias: true }} fallback={still} style={{ opacity: loaded ? 1 : 0 }}>
          <Studio />
          <OrbitControls ref={controls} enablePan minDistance={.45} maxDistance={70}
            autoRotate={rotating} autoRotateSpeed={1.3} maxPolarAngle={1.63} onStart={() => setRotating(false)} />
          <Suspense fallback={null}>
            <Model key={id} id={id} view={view} onReady={setReady} controls={controls} reset={reset} />
          </Suspense>
          <ContactShadows position={[0, id === 'auto' ? -.735 : -1.18, 0]} scale={9} opacity={.55} blur={2.1} far={3.6} />
        </Canvas>
      </SceneBoundary>
      <Tool className="prev" label="Poprzednie miejsce" onClick={() => select((index + places.length - 1) % places.length)}><ArrowLeft /></Tool>
      <Tool className="next" label="Następne miejsce" onClick={() => select((index + 1) % places.length)}><ArrowRight /></Tool>
    </article>
    <div className="controls" role="group" aria-label="Sterowanie kamerą">
      <Tool label="Oddal" disabled={!loaded} onClick={() => zoom(1.22)}><Minus /></Tool>
      <Tool label="Przybliż" disabled={!loaded} onClick={() => zoom(.82)}><Plus /></Tool>
      <Tool label="Automatyczny obrót" disabled={!loaded} aria-pressed={rotating} onClick={() => setRotating(!rotating)}><Rotate3D /></Tool>
      <Tool label="Przywróć widok" disabled={!loaded} onClick={restore}><RotateCcw /></Tool>
      {(id === 'auto' || portrait) && <button className="detail" disabled={!loaded} aria-pressed={view !== 'full'}
        onClick={() => { setRotating(false); setView(view === 'full' ? (portrait ? 'portrait' : 'rear') : 'full') }}>
        {portrait ? <UserRound /> : <Car />}{view !== 'full' ? 'Całość' : portrait ? 'Portret' : 'Tył Astry'}
      </button>}
    </div>
    <nav aria-label="Wybierz miejsce">
      {places.map(([slug, name], n) => <button key={slug} aria-pressed={index === n} onClick={() => select(n)}>
        <img src={`/previews/${slug}.webp`} alt="" />{name}
      </button>)}
    </nav>
  </main>
}
