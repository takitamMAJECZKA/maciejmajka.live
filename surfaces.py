"""Tileable albedo maps in metre-scale box projection. Embedded in the GLB."""
import numpy as np
from tempfile import TemporaryDirectory
cache=TemporaryDirectory()
patterns={}
def register(kind,size,colors):
 for c in colors.split():patterns[c]=(kind,size)
register('oak',1.22,'aa815d ae8463 bf9773 bc9572 aa7852 cca87a c19869 b58861 af8156 bd9065 705038')
register('cloth',.34,'293448 274b40 c27c32 293744 505d68 526360 b66b3c 3a4045 823e29 422822 424647')
register('stone',.95,'656355 807566 565943 a39d92 625f56 767065 494943 504b44')
register('plaster',1.06,'e1dbcd e3ded2 424548 284b42 babab3 cbc9c3')
register('rubber',.49,'282928 323236 1c1b1a')
def texture(c):
 m=mat(c)
 if m.get('mapped'):return
 kind,size=patterns[c]
 n=512 if kind in ('oak','stone') else 256
 rand=np.random.default_rng(int(c,16))
 y,x=np.mgrid[:n,:n]/n
 def noise(fx,fy):
  a=np.fft.fft2(rand.normal(size=(n,n)))
  f=np.fft.fftfreq(n)*n
  a*=np.exp(-.5*((f[None,:]/fx)**2+(f[:,None]/fy)**2))
  a=np.fft.ifft2(a).real
  return a/a.std()
 grain=noise(180,180)
 if kind=='oak':
  phase=37*y+.54*noise(1,5)+.095*noise(3,14)
  shade=.047*noise(2,26)+.056*noise(7,133)+.022*grain-.113*np.maximum(0,np.cos(tau*phase))**9
 elif kind=='cloth':
  shade=.028*noise(7,8)+.072*grain+.064*np.sin(tau*x*80)*np.cos(tau*y*76)
 elif kind=='stone':
  vein=noise(3,5)+.4*noise(10,18)+.21*noise(36,48)
  shade=.114*vein+.087*grain+.057*noise(68,95)-.18*np.exp(-90*vein**2)
 elif kind=='plaster':shade=.019*grain+.018*noise(7,6)+.012*noise(38,38)
 else:shade=.08*grain+.49*(grain>1.82)
 pixels=np.ones((n,n,4),np.float32)
 rgb=np.array(list(bytes.fromhex(c)))/255
 pixels[:,:,:3]=np.clip(rgb*(1+shade[:,:,None]),0,1)**2.2
 img=b.data.images.new(c+'_surface',n,n,alpha=False,float_buffer=True)
 img.pixels.foreach_set(pixels.ravel())
 img.filepath_raw=os.path.join(cache.name,c+'.jpg')
 img.file_format='JPEG';img.save()
 tree=m.node_tree;node=tree.nodes.new('ShaderNodeTexImage')
 node.image=b.data.images.load(img.filepath_raw)
 node.image.pack()
 tree.links.new(node.outputs['Color'],tree.nodes.get('Principled BSDF').inputs['Base Color'])
 m['mapped']=True
def map_surfaces(obj):
 data=obj.data
 sizes=[]
 for m in data.materials:
  if m.name in patterns:texture(m.name)
  sizes.append(patterns.get(m.name,('',0))[1])
 if not any(sizes):return
 uv=data.uv_layers.active or data.uv_layers.new(do_init=False)
 uv.data.foreach_set("uv",np.zeros(2*len(data.loops),dtype=np.float32))
 coords=[obj.matrix_local@v.co for v in data.vertices]
 for face in data.polygons:
  size=sizes[face.material_index]
  if not size:continue
  normal=obj.matrix_local.to_3x3()@face.normal
  axis=max(range(3),key=lambda j:abs(normal[j]))
  for i in face.loop_indices:
   x,y,z=coords[data.loops[i].vertex_index]
   u,v=((y,z),(x,z),(x,y))[axis]
   if data.materials[face.material_index].name in ('b58861','af8156','bd9065','705038'):u,v=v,u
   uv.data[i].uv=(u/size,v/size)

