import sys
import bpy as b, math, os
from mathutils import Vector
os.chdir(os.path.dirname(os.path.abspath(__file__)))
os.makedirs('renders',exist_ok=True)
N='21223d'; W='fff8ed'; H='422739'; S='ffad79'; P='704afa'; Y='ffb721'; G='15ac68'; T='cb804e'; B='4764bc'
parent=None
def obj(p,d,c,r=.06,ball=False):
 if ball:b.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=14)
 else:b.ops.mesh.primitive_cube_add()
 a=b.context.object;a.location=p;a.dimensions=d
 b.ops.object.transform_apply(location=False,rotation=False,scale=True)
 if ball:b.ops.object.shade_smooth()
 elif r:
  m=a.modifiers.new('round','BEVEL');m.width=r;m.segments=4;m.harden_normals=True
 mat=b.data.materials.get(c) or b.data.materials.new(c)
 mat.diffuse_color=[(v/255)**2.2 for v in bytes.fromhex(c)]+[1]
 mat.use_nodes=True;mat.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value=mat.diffuse_color
 a.data.materials.append(mat);a.parent=parent
 return a
def q(x,y,z,w,l,h,c,r=.06):return obj((x,y,z),(w,l,h),c,r)
def o(x,y,z,w,l,h,c):return obj((x,y,z),(w,l,h),c,0,True)
def rod(a,d,w,c):
 v=Vector(d)-Vector(a);m=obj(Vector(a)+v/2,(w,w,v.length+w*.42),c,w*.47);m.rotation_euler=v.to_track_quat('Z','Y').to_euler()
def sign(s,x,y,z,size,c):
 b.ops.object.text_add(location=(x,y,z),rotation=(math.pi/2,0,0));a=b.context.object;a.data.body=s;a.data.align_x='CENTER';a.data.align_y='CENTER';a.data.size=size;a.data.extrude=.025;a.data.bevel_depth=.008;a.data.materials.append(b.data.materials[c]);b.ops.object.convert(target='MESH')
for id in 'dom szkola praca silownia auto gory nieznana'.split():
 if '--' in sys.argv and id not in sys.argv[sys.argv.index('--')+1:]: continue
 b.ops.object.select_all(action='SELECT');b.ops.object.delete()
 home=id=='dom';school=id=='szkola';gym=id=='silownia';car=id=='auto';mount=id=='gory';work=id=='praca';shrug=id=='nieznana'
 sit=home or school or car
 q(0,0,-.16,4.7,3.55,.3,W if mount else '8980d6',.145)
 if home or school:
  for i in range(10):q(0,-1.55+i*.345,0,4.55,.34,.09,['efbb84','e6a976'][i%2],.025)
  q(0,1.64,1.57,4.67,.17,3.3,'afa4fc')
  q(-2.23,.02,1.57,.18,3.37,3.3,'9586e2')
  q(-.36,-.2,.06,3,2.4,.045,'7161c4')
  q(.42,-.49,1.06,2.66,1,.16,T)
  for x in [-.73,1.56]:
   for y in [-.84,-.13]:q(x,y,.54,.11,.11,1,N)
  q(-.32,.48,.69,.89,.82,.16,N);q(-.32,.84,1.08,.91,.17,.92,N);q(-.32,.5,.36,.19,.19,.7,N)
  if home:
   q(1,-.53,1.79,1.18,.13,.77,N);q(1,-.52,1.36,.1,.11,.5,N);q(1,-.53,1.18,.55,.31,.06,N)
   q(1,-.605,1.82,.18,.02,.18,P)
   q(.03,-.72,1.17,.71,.29,.05,N)
   for i in range(7):q(-.24+i*.09,-.72,1.2,.065,.22,.02,W)
   q(-1.29,1.31,2.23,1.45,.46,.12,T)
   for i,c in enumerate([Y,P,W,B]):q(-1.8+i*.19,1.32,2.5,.17,.29,.42+i*.04,c)
   q(1.25,1.52,2.27,1.08,.09,1.24,W);q(1.25,1.45,2.27,.93,.06,1.09,P);o(1.27,1.38,2.4,.57,.06,.57,Y)
   q(-1.59,-.76,.36,.58,.58,.65,'ff7555',.14)
   for i in range(-2,3):o(-1.59+i*.14,-.76,1,.23,.27,.87,G).rotation_euler.y=i*.44
   q(-.69,-.58,1.32,.26,.26,.35,Y)
  else:
   q(0,1.48,2.19,3.84,.13,1.67,T);q(0,1.39,2.19,3.66,.08,1.51,'176258');sign('2 + 2 = 5',.76,1.32,2.39,.38,W);q(.3,-.56,1.16,.83,.62,.045,W)
 if work:
  q(0,1.3,1.5,4,.23,3,G);q(0,1.12,2.59,3.95,.16,.07,Y);sign('żabka',.99,1.12,2.8,.39,W)
  for z in [.7,1.3,1.9]:
   q(0,1,z,3.9,.45,.09,W)
   for j in range(12):q(-1.72+j*.31,.97,z+.26,.21,.23,.4,[Y,P,W][j%3])
  q(0,-.65,.62,3.9,1,1.25,G);q(0,-.65,1.25,4,1.1,.14,N);q(0,-1.16,.95,3.88,.05,.09,Y)
  q(1,-.69,1.57,.8,.42,.55,N);q(1,-.92,1.59,.66,.05,.34,'8ddfea')
 if gym:
  q(0,0,.53,.85,2.62,.21,N)
  for i in [-1,1]:
   q(0,i,.26,.36,.24,.53,B);q(i*1.14,.69,.87,.13,.15,1.75,N)
   for j in range(2):o(i*(1.46+j*.24),.32,1.69,.23,.92,.92,[P,N][j])
  rod((-2,.32,1.69),(2,.32,1.69),.09,W)
 if car:exec(compile(open('astra.py',encoding='utf-8-sig').read(),'astra.py','exec'))
 if mount:
  for x,y,z in [(-1.43,.78,2.61),(1.34,.84,2),(-1.65,-.84,.78)]:
   for f,c in [(1,'7896c6'),(.46,W)]:
    a=q(x,y,z-z*f/2+(.085 if f<1 else 0),(1.67 if f==1 else 2.12)*f,(1.67 if f==1 else 2.12)*f,z*f,c,0)
    for v in a.data.vertices:
     if v.co.z>0:v.co.x*=.04;v.co.y*=.04
 if shrug:sign('?',1.62,-.3,2.21,1.81,P)
 b.ops.object.empty_add();parent=b.context.object;parent.name='Maciej'
 shirt=G if work else Y if mount else P
 q(0,0,1.22,.81,.62,.92,shirt,.24)
 q(0,.15,1.54,.92,.61,.36,shirt,.17)
 q(0,-.31,1.22,.33,.035,.15,W)
 q(0,0,2.06,1.08,.92,1.04,S,.36)
 q(0,.07,2.39,1.17,1,.62,H,.27)
 for j in range(5):o(-.43+j*.21,-.31,2.49+.08*math.sin(j),.42,.43,.42,H)
 for i in [-1,1]:
  o(i*.53,0,2,.21,.2,.29,S);o(i*.215,-.462,2,.088,.048,.155,N)
  rod((i*.15,-.46,2.17),(i*.27,-.45,2.18),.04,H)
  y=-.54 if sit else 0
  rod((i*.21,0,.89),(i*.21,y,.72 if sit else .49),.34,N)
  rod((i*.21,y,.74 if sit else .49),(i*.21,y,.19),.31,N)
  q(i*.21,y-.08,.16,.38,.55,.27,W,.12)
  if mount:
   q(i*.21,-.08,.085,.4,.57,.09,Y)
   for dx in [-.13,0,.13]:q(i*.21+dx,-.35,.055,.05,.09,.11,N);q(0,.36,1.28,.81,.43,.94,N);q(i*.3,-.27,1.39,.1,.12,.55,N)
  e=(i*.56,-.1,1.13);h=(i*.58,-.35,.97)
  if sit or work:h=(i*.41,-.68,1.27)
  if work:e=(i*.55,-.1,1.48);h=(i*.45,-.66,1.46)
  if car:e=(i*.45,-.32,1.54);h=(i*.30,-.95,1.89)
  if shrug:h=(i*.9,-.15,1.61)
  if gym:e=(i*.61,-.39,1.37);h=(i*.64,-.75,1.31)
  rod((i*.34,0,1.49),e,.31,shirt);rod(e,h,.26,shirt);o(*h,.28,.28,.29,S)
 for i in [-1,1]:rod((0,-.46,1.816),(i*.103,-.456,1.85),.032,N)
 parent.location=(-.32,.44,.03) if sit else (0,.29,0)
 parent.rotation_euler.z=.34
 if car:parent.location=(-.01,.39,.082);parent.rotation_euler.z=1.57;parent.scale=(.445,)*3
 if gym:parent.location=(0,-.99,.94);parent.rotation_euler=(-math.pi/2,0,0)
 parent=None
 b.ops.export_scene.gltf(filepath=os.path.abspath('public/models/'+id+'.glb'),export_apply=True)
 s=b.context.scene;s.render.engine='CYCLES';s.cycles.samples=9;s.cycles.use_denoising=True;s.render.resolution_x=s.render.resolution_y=720 if car else 400;s.render.resolution_percentage=100
 s.world.use_nodes=True;s.world.node_tree.nodes.get('Background').inputs[0].default_value=(.75,.73,1,1)
 for kind,pos in [('light',(-3,-4,7)),('camera',(8,9,4.62) if car else (4,-9,6))]:
  if kind=='light':b.ops.object.light_add(type='AREA');b.context.object.data.energy=650;b.context.object.data.size=5
  else:b.ops.object.camera_add();s.camera=b.context.object;s.camera.data.type='ORTHO';s.camera.data.ortho_scale=6.4
  a=b.context.object;a.location=pos;a.rotation_euler=(Vector((0,0,.82 if car else 1.25))-Vector(pos)).to_track_quat('-Z','Y').to_euler()
 s.render.filepath=os.path.abspath('renders/'+id+'.png');b.ops.render.render(write_still=True)





