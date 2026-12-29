import {Vector3} from 'three'

export function framePortrait(camera, scene, width, height, target) {
  if (!width || !height) return
  scene.updateWorldMatrix(true, true)
  scene.getObjectByName('Maciej').getWorldPosition(target)
  target.y += .58
  const distance = Math.max(1.48, 1.65 * height / width)
  camera.position.set(.19, .07, 1).normalize().multiplyScalar(distance).add(target)
  camera.lookAt(target)
  camera.updateProjectionMatrix()
}

export function frameModel(camera,scene,width,height,car,rear){
  if(!width || !height)return
  const direction=new Vector3(...(rear?[-4.19,.948,1.23]:car?[5.8,2.4,8.6]:[3.55,2.05,6.5])).normalize()
  const target=new Vector3(rear?-1.47:0,0,0)
  camera.position.copy(target).add(direction)
  camera.lookAt(target)
  const inverse=camera.quaternion.clone().invert()
  const point=new Vector3()
  const tanY=Math.tan(camera.fov*Math.PI/360)
  const tanX=tanY*width/height
  let distance=0
  // Fit the projected geometry, including the antenna, in portrait and landscape.
  scene.updateWorldMatrix(true,true)
  scene.traverse(obj=>{
   if(!obj.isMesh)return
   const positions=obj.geometry.attributes.position
   for(let j=0;j<positions.count;j++){
    point.fromBufferAttribute(positions,j).applyMatrix4(obj.matrixWorld).sub(target).applyQuaternion(inverse)
    distance=Math.max(distance,point.z+Math.max(Math.abs(point.x)/tanX,Math.abs(point.y)/tanY)*1.12)
   }
  })
  camera.position.copy(target).addScaledVector(direction,distance)
  camera.updateProjectionMatrix()
}
