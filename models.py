import bpy as b, bmesh, sys, os, random, time
from math import *
from mathutils import Vector as V, Matrix
from mathutils.noise import fractal
os.chdir(os.path.dirname(os.path.abspath(__file__)))
s=b.context.scene
black='15171b'; trim='303238'; steel='adb1b4'; white='eeeae4'; wood='aa7852'
def mat(c,metal=0,r=.55,alpha=1):
 if c in b.data.materials:return b.data.materials[c]
 m=b.data.materials.new(c)
 m.use_nodes=True
 p=m.node_tree.nodes.get('Principled BSDF').inputs
 p['Base Color'].default_value=[(x/255)**2.2 for x in bytes.fromhex(c[:6])]+[1]
 p['Metallic'].default_value=metal;p['Roughness'].default_value=r;p['Alpha'].default_value=alpha
 if alpha<1:m.surface_render_method='BLENDED'
 return m
mat(steel,.84,.27)
def add(data,c,name='Part'):
 a=b.data.objects.new(name,data);s.collection.objects.link(a);a.parent=root
 if data is not None:data.materials.append(mat(c))
 return a
def mesh(v,f,c,smooth=True):
 d=b.data.meshes.new(c);d.from_pydata(v,[],f);d.update()
 for p in d.polygons:p.use_smooth=smooth
 return add(d,c)
def grid(rows,c,loop=False):
 n=len(rows[0])
 return mesh(sum(rows,[]),[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(rows)-1) for j in range(n if loop else n-1)],c)
def steps(n):return [i/n for i in range(n+1)]
def angles(n):return [tau*i/n for i in range(n)]
def oval(p,d,c,n=20):
 x,y,z=p;w,l,h=d
 return grid([[(x+w*cos(t)*sin(pi*u),y+l*sin(t)*sin(pi*u),z-h*cos(pi*u)) for t in angles(n)] for u in steps(n//2)],c,True)
def box(p,d,c,r=.006):
 bm=bmesh.new();bmesh.ops.create_cube(bm,size=1)
 for v in bm.verts:v.co=V([a*k for a,k in zip(v.co,d)])
 bm.normal_update()
 if r:bmesh.ops.bevel(bm,geom=list(bm.edges),offset=min(r,min(d)*.48),segments=3,affect='EDGES')
 data=b.data.meshes.new(c);bm.to_mesh(data);bm.free()
 a=add(data,c);a.location=p;return a
def tube(points,r,c,n=10):
 pts=list(map(V,points));rows=[];u=None
 for i,p in enumerate(pts):
  v=(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]).normalized()
  u=(v.orthogonal() if u is None else u-v*u.dot(v)).normalized()
  w=v.cross(u);rad=r[i] if isinstance(r,list) else r
  rows.append([p+rad*(cos(t)*u+sin(t)*w) for t in angles(n)])
 return grid(rows,c,True)
def cyl(a,d,r,c,n=28):
 v=(V(d)-V(a)).normalized();e=min(r*.12,(V(d)-V(a)).length*.18)
 return tube([V(a)-v*.00005,a,V(a)+e*v,V(d)-e*v,d,V(d)+v*.00005],[0,r-e*.5,r,r,r-e*.5,0],c,n)
def text(msg,p,h,c):
 d=b.data.curves.new('Type','FONT');d.body=msg;d.align_x=d.align_y='CENTER';d.size=h;d.extrude=.0006
 a=add(d,c);a.location=p;a.rotation_euler.x=pi/2;return a
def mix(a,d,t):return a+(d-a)*t
def curve(keys,x):
 for i,((a,y),(d,z)) in enumerate(zip(keys,keys[1:])):
  if x<=d:
   t=max(0,(x-a)/(d-a));l,k=keys[max(0,i-1)];h,j=keys[min(i+2,len(keys)-1)]
   return mix(y,z,t*t*(3-2*t))+(d-a)*t*(1-t)*((1-t)*(z-k)/(d-l)-t*(j-y)/(h-a))
 return keys[-1][1]
def publish_file(source,destination):
 # Windows viewers can briefly lock an open image while refreshing a thumbnail.
 for attempt in range(20):
  try:
   os.replace(source,destination)
   return
  except PermissionError:
   if attempt==19:raise
   time.sleep(.25)

def render(pos,target,scale,label,width=640):
 if 'outfit' in args and not label.startswith('look-'):return
 if 'portrait-only' in args and label!='maciej':return
 if 'draft' in args and label!='maciej':width=min(width,560)
 b.ops.object.camera_add(location=pos);cam=s.camera=b.context.object
 cam.rotation_euler=(V(target)-V(pos)).to_track_quat('-Z','Y').to_euler()
 cam.data.clip_end=2000
 cam.data.lens=36*(V(target)-V(pos)).length/scale
 s.render.resolution_x=width;s.render.resolution_y=int(width*(.83 if label=='hatch' else .57 if car else .86));s.render.resolution_percentage=100
 with TemporaryDirectory(dir=os.path.abspath('renders')) as staging:
  output=os.path.join(staging,label+'.png')
  s.render.filepath=output
  b.ops.render.render(write_still=True)
  publish_file(output,os.path.abspath('renders/'+label+'.png'))
 b.data.objects.remove(cam,do_unlink=True)
def run(file):exec(compile(open(file+'.py',encoding='utf-8-sig').read(),file+'.py','exec'),globals())
run('surfaces')
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
if 'outfit' in args and 'draft' not in args:args.append('draft')
for scene in 'auto dom szkola praca silownia gory nieznana'.split():
 if args and scene not in args:continue
 b.ops.object.select_all(action='SELECT');b.ops.object.delete()
 random.seed(41);root=None;car=scene=='auto'
 if 'outfit' not in args:
  run('astra' if car else 'places')
  if os.path.isfile('detail_'+scene+'.py'):run('detail_'+scene)
 run('person')
 hips=root.location.copy()
 root=None
 b.ops.object.select_all(action='SELECT')
 for a in b.context.selected_objects:
  if a.type=='EMPTY':a.select_set(False)
 b.context.view_layer.objects.active=b.context.selected_objects[0]
 b.ops.object.convert(target='MESH')
 for group in [None]+[a for a in s.objects if a.type=='EMPTY']:
  parts=[a for a in s.objects if a.parent==group and a.type=='MESH']
  if not parts:continue
  b.ops.object.select_all(action='DESELECT')
  for a in parts:a.select_set(True)
  b.context.view_layer.objects.active=parts[0]
  b.ops.object.join()
  map_surfaces(b.context.object)
 if 'draft' not in args:
  destination=os.path.abspath('public/models/'+scene+'.glb')
  with TemporaryDirectory(dir=os.path.dirname(destination)) as staging:
   output=os.path.join(staging,scene+'.glb')
   b.ops.export_scene.gltf(filepath=output,export_apply=True,export_meshopt_compression_enable=True,export_animation_mode='ACTIVE_ACTIONS')
   publish_file(output,destination)
 if 'export-only' in args:continue
 s.render.engine='CYCLES';s.cycles.samples=3 if 'draft' in args else 14;s.cycles.use_denoising=True
 s.world.use_nodes=True;nt=s.world.node_tree;env=nt.nodes.new('ShaderNodeTexEnvironment')
 env.image=b.data.images.load(os.path.join(b.utils.resource_path('LOCAL'),'datafiles/studiolights/world/courtyard.exr'),check_existing=True)
 bg=nt.nodes.get('Background')
 nt.links.new(env.outputs[0],bg.inputs[0])
 bg.inputs[1].default_value=.48 if car else .35
 s.render.film_transparent=True
 s.render.image_settings.color_mode='RGBA'
 def softbox(position, power, width, height, color):
  b.ops.object.light_add(type='AREA',location=position)
  lamp=b.context.object
  lamp.rotation_euler=(V((0,0,.92))-lamp.location).to_track_quat('-Z','Y').to_euler()
  lamp.data.shape='RECTANGLE'
  lamp.data.size=width
  lamp.data.size_y=height
  lamp.data.color=color
  lamp.data.energy=power*(1 if car else .86)
 softbox((2,-3.6,5.6),590,4.8,2.4,(1,.94,.86))
 softbox((-3.9,-2.1,2.8),245,2,3.8,(.82,.91,1))
 softbox((-.6,3.1,4.8),480,4.7,1.1,(1,.98,.95))
 floor_panel=box((0,0,-.055 if car else -.145),(100,100,.1),'858483',0)
 floor_panel.visible_camera=False
 if 'outfit' in args:
  render((.66,-1.96,hips.z+.59),(0,hips.y,hips.z+.36),1.13,'look-'+scene,720)
 if car:
  render((3.3,-7,2.1),(0,0,.72),4.96,'auto',900)
  render((-3,6,1.85),(0,0,.72),5,'rear',900)
  render((7.5,2.8,2.2),(0,0,.59),5.27,'front',760)
  render((-5.66,-1.23,1.72),(-1.47,0,.772),2.98,'hatch',1060)
 else:
  render((3.55,-6.5,2.85),(0,0,1.12),5.24,scene,840)
  if scene=='gory' and ('draft' not in args or 'portrait-only' in args):render((.48,-1.52,1.69),(0,0,1.54),.65,'maciej',720)
