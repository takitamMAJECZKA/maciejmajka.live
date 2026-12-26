# Astra H, metres, X forward, Y driver side
silver='c1c6cc'
black='141923'
chrome='e6edf4'
glass='32455a'
def surface(rows,c,thickness=.009):
 verts=[v for row in rows for v in row]
 n=len(rows[0])
 faces=[(j,j+1,j+1+n,j+n) for j in range(len(verts)-n) if (j+1)%n]
 mesh=b.data.meshes.new('Panel')
 mesh.from_pydata(verts,[],faces)
 a=b.data.objects.new('Astra H',mesh);b.context.collection.objects.link(a)
 mat=b.data.materials.get(c)
 if not mat:
  dummy=q(0,0,0,.01,.01,.01,c);mat=dummy.data.materials[0];b.data.objects.remove(dummy,do_unlink=True)
 a.data.materials.append(mat)
 for f in mesh.polygons:f.use_smooth=True
 mod=a.modifiers.new('Sheet','SOLIDIFY');mod.thickness=thickness;mod.offset=0
 bevel=a.modifiers.new('Radius','BEVEL');bevel.width=.004;bevel.segments=2
def line(points,w,c):
 for a,d in zip(points,points[1:]):rod(a,d,w,c)
def disc(p,r,h,c,axis=(0,1,0)):
 b.ops.mesh.primitive_cylinder_add(vertices=48,radius=r,depth=h,location=p)
 a=b.context.object;a.rotation_euler=Vector(axis).to_track_quat('Z','Y').to_euler()
 mod=a.modifiers.new('Edge','BEVEL');mod.width=min(h*.24,.027);mod.segments=4
 if not b.data.materials.get(c):
  dummy=q(0,0,0,.01,.01,.01,c);b.data.objects.remove(dummy,do_unlink=True)
 a.data.materials.append(b.data.materials[c])
axles=(-1.405,1.209)
profile=[(-2.12,.62,.85),(-2.05,.77,.94),(-1.86,.855,.985),(-1.41,.872,.958),(-.36,.872,.903),(.85,.872,.843),(1.21,.872,.806),(1.68,.846,.741),(1.96,.773,.684),(2.09,.57,.642),(2.12,.42,.62)]
def section(x):
 for (a,w,z),(d,v,h) in zip(profile,profile[1:]):
  if a<=x<=d:
   t=(x-a)/(d-a);return (w+t*(v-w),z+t*(h-z))
rows=[]
for x in sorted(set([p[0] for p in profile]+[round(i*.02,3) for i in range(-105,106)])):
 w,z=section(x)
 dist=min(abs(x-a) for a in axles)
 low=.16 if dist>.351 else .316+math.sqrt(max(0,.351**2-dist**2))
 rows.append([(x,y,h) for y,h in [(-w+.035,low),(-w,low+.039),(-w,z-.09),(-w+.023,z-.038),(-w+.1,z),(-w*.54,z+.026),(0,z+.04),(w*.54,z+.026),(w-.1,z),(w-.023,z-.038),(w,z-.09),(w,low+.039),(w-.035,low)]])
surface(rows,silver)
q(0,0,.4,4.02,1.28,.47,silver,.13)
q(.0,0,.19,3.98,1.3,.09,black)
for x,w,z in [profile[0],profile[-1]]:
 q(x*.976,0,(z+.16)/2,.1,2*w,z-.16,silver,.048)
# roof
surface([[(x,y*w,z-.055*y*y) for y in [-1,-.9,-.6,0,.6,.9,1]] for x,w,z in [(-1.76,.63,1.375),(-1.56,.674,1.413),(-.96,.69,1.455),(-.49,.681,1.455),(-.08,.648,1.41),(.10,.611,1.36)]],silver)
for s in [-1,1]:
 for x in axles:
  disc((x,s*.744,.316),.316,.205,black)
  disc((x,s*.846,.316),.212,.019,chrome)
  disc((x,s*.857,.316),.186,.01,'373b43')
  for i in range(10):
   t=i*math.pi/5
   rod((x,s*.865,.316),(x+.18*math.sin(t),s*.865,.316+.18*math.cos(t)),.033,silver)
  disc((x,s*.87,.316),.061,.012,chrome)
  disc((x,s*.878,.316),.034,.006,black)
  pts=[]
  for i in range(25):
   t=i*math.pi/24;u=x+.351*math.cos(t)
   pts.append((u,s*(section(u)[0]-.009),.316+.351*math.sin(t)))
  line(pts,.021,silver)
 def side(x,z):return (x,s*(.818-.33*(z-.9)),z)
 def window(points,c):
  a,d,e,f=[side(*p) for p in points];surface([[a,d],[f,e]],c)
  line([a,d,e,f,a],.023,black)
 window([(-1.73,.982),(-.434,.918),(-.48,1.375),(-1.45,1.34)],glass)
 window([(-1.95,.985),(-1.735,.982),(-1.47,1.34),(-1.73,1.328)],silver)
 line([side(-1.24,.963),side(-1.22,1.34)],.036,black)
 line([side(-.42,.918),side(-.47,1.37)],.085,black)
 line([side(-1.73,1.326),side(-.99,1.394),side(-.49,1.391),side(-.1,1.36),side(.091,1.31),side(.89,.845)],.055,silver)
 line([side(-1.81,.975),side(.88,.841)],.029,black)
 for x in [-1.17,-.35]:
  q(x,s*.876,.79,.179,.038,.033,silver)
 for x,z in [(-.42,.86),(.79,.8)]:
  line([(x,s*.875,z),(x+.02,s*.875,.44),(x-.02,s*.866,.199)],.008,'545963')
 line([(-1.25,s*.875,.86),(-1.16,s*.875,.67),(-.88,s*.875,.49),(-.815,s*.875,.19)],.009,'545963')
 q(-.09,s*.87,.349,1.84,.022,.038,silver)
 rod((.62,s*.8,.89),(.57,s*.938,.94),.045,black)
 q(.56,s*.933,.962,.155,.166,.096,silver,.045)
 # swept headlight housings
 surface([[(x,s*y,z) for x,y,z in row] for row in [[(2.115,.377,.493),(2.048,.63,.508),(1.931,.782,.544),(1.637,.857,.665)],[(2.119,.426,.618),(2.044,.643,.663),(1.918,.799,.69),(1.63,.851,.714)]]],black,.018)
 for x,y,z,r in [(2.104,.51,.567,.064),(2.04,.662,.589,.079),(1.956,.755,.612,.048)]:
  disc((x,s*y,z),r,.038,chrome,(.86,s*.52,.14))
  disc((x+.021,s*(y+.012),z),r*.61,.014,'90adc7',(.86,s*.52,.14))
 q(2.011,s*.615,.307,.13,.299,.122,black,.052)
 disc((2.081,s*.61,.307),.043,.014,chrome,(1,0,0))
 q(-2.031,s*.718,.79,.21,.172,.371,'ce1724',.081)
 q(-2.045,s*.721,.817,.206,.174,.059,chrome,.025)
 q(.03,s*.37,.953,.33,.365,.155,black)
 q(-.207,s*.37,1.04,.126,.3,.19,black)
# rear glass, transparent windscreen
surface([[(-2.064,y*.769,.951),(-1.747,y*.648,1.351)] for y in [-1,0,1]],glass)
surface([[(.093+.047*(1-y*y),y*.647,1.32+.032*(1-y*y)),(.915+.081*(1-y*y),y*.817,.842+.038*(1-y*y))] for y in [-1,-.5,0,.5,1]],'a3c7db',.002)
mat=b.data.materials['a3c7db'];mat.node_tree.nodes.get('Principled BSDF').inputs['Alpha'].default_value=.14;mat.surface_render_method='BLENDED'
q(2.126,0,.535,.026,.841,.195,black,.012)
for z in [.49,.53,.57]:q(2.141,0,z,.009,.795,.009,'525964')
line([(2.145,-.429,.629),(2.148,0,.594),(2.145,.429,.629)],.04,chrome)
q(2.115,0,.299,.056,.948,.144,black)
for x in [2.155,-2.131]:
 q(x,0,.41 if x>0 else .533,.02,.52,.11,W,.008)
 z=.556 if x>0 else .762
 b.ops.mesh.primitive_torus_add(major_radius=.068,minor_radius=.009,location=(x,0,z),rotation=(0,math.pi/2,0));b.context.object.data.materials.append(b.data.materials[chrome])
 line([(x,-.097,z+.012),(x,.012,z+.012),(x,-.01,z-.012),(x,.097,z-.012)],.014,chrome)
disc((.428,.39,.935),.149,.035,black,(1,0,.3))
rod((-1.34,0,1.437),(-1.61,0,1.643),.012,black)
for c in [silver,chrome]:
 bs=b.data.materials[c].node_tree.nodes.get('Principled BSDF')
 bs.inputs['Metallic'].default_value=.42;bs.inputs['Roughness'].default_value=.29
