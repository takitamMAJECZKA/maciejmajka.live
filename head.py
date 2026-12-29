# CC0 MakeHuman hm08 with a separate cylindrical portrait UV set.
import json
from mathutils.bvhtree import BVHTree

def make_portrait():
    material = mat('d89c78', r=.47)
    if material.get('portrait'):
        return material
    # The front of the face occupies the middle third of a full wrap.
    height, width = 512, 1024
    v, u = np.mgrid[:height, :width]
    angle = (u / width - .5) * tau
    x = abs(np.sin(angle)) * .103
    z = .49 + v * (.34 / height)
    front = np.clip(np.cos(angle)*2, 0, 1)
    rng = np.random.default_rng(42)
    rgb = np.broadcast_to(np.array([218., 159., 125.]), (height, width, 3)).copy()

    def tint(color, weight):
        rgb[:] += (np.array(color) - rgb) * weight[:, :, None]

    def patch(cx, cz, w, h):
        return front * np.exp(-((x-cx)/w)**2-((z-cz)/h)**2)

    # A thin beard shadow, sun on the cheeks, and darker eye sockets.
    beard_edge = .623 + .045 * (x/.1)**2
    beard = front * np.clip((beard_edge-z)/.02, 0, 1) * np.clip((z-.53)/.04, 0, 1)
    tint([128, 104, 85], beard*(.29+.48*(rng.random(x.shape)>.86)))
    tint([192, 88, 74], .32*patch(.049,.654,.026,.016))
    tint([177, 82, 59], .32*patch(0,.64,.016,.009))
    tint([117, 61, 43], .36*patch(.031,.684,.021,.011))
    tint([112, 78, 70], .22*patch(.032,.672,.02,.005))
    tint([99, 60, 38], .45*patch(.033,.698,.021,.004))
    tint([242, 188, 148], .45*patch(0,.709,.038,.019))
    tint([139, 76, 62], .33*patch(.008,.633,.007,.004))
    tint([69, 34, 24], .76*patch(.008,.633,.004,.0024))
    lip_line = .606 + .002*(x/.023)**2
    extent = np.clip(1-(x/.023)**2,0,1)**.7
    lip = np.clip(1-(abs(z-lip_line)/(.007*extent+.0001))**4,0,1)
    tint([174, 88, 77], front*lip*.87)
    tint([69, 27, 21], front*extent*np.exp(-((z-lip_line)/.0012)**2))
    freckles = (rng.random(x.shape)>.99)*patch(.043,.654,.04,.019)
    grain = rng.normal(0, 2.9, x.shape) - 33*freckles
    rgba = np.ones((height,width,4),np.float32)
    rgba[:,:,:3] = np.clip((rgb+grain[:,:,None])/255,0,1)**2.2
    image = b.data.images.new('Portrait',width,height,alpha=False,float_buffer=True)
    image.pixels.foreach_set(rgba.ravel())
    image.filepath_raw = os.path.join(cache.name,'portrait.jpg')
    image.file_format='JPEG'
    image.save()
    tree = material.node_tree
    uv = tree.nodes.new('ShaderNodeUVMap')
    uv.uv_map = 'Portrait'
    texture = tree.nodes.new('ShaderNodeTexImage')
    texture.image = b.data.images.load(image.filepath_raw)
    texture.image.pack()
    bsdf = tree.nodes.get('Principled BSDF')
    tree.links.new(uv.outputs['UV'],texture.inputs['Vector'])
    tree.links.new(texture.outputs['Color'],bsdf.inputs['Base Color'])
    bsdf.inputs['Subsurface Weight'].default_value=.12
    bsdf.inputs['Subsurface Scale'].default_value=.002
    material['portrait'] = True
    return material

def sculpt_head():
    with open('tools/head.json') as file:
        coords, faces = json.load(file)
    def local(x,h,d):
        return V((x*.102,.036-d*.102,.68+(h-8.2164)*.102))
    verts = [local(*p) for p in coords]
    for point in verts:
        x,y,z = point
        # Broader jaw, relaxed corners and a small amount of facial asymmetry.
        point.x *= 1+.067*exp(-((z-.603)/.026)**2)
        if y < -.09:
            point.z += .0038*exp(-((abs(x)-.024)/.014)**2-((z-.605)/.009)**2)
            point.z += .0013*sin(x*55)*exp(-((z-.699)/.017)**2)
    head = mesh(verts,faces,make_portrait().name)
    head.modifiers.new('Contours','SUBSURF').levels = 1
    head.data.uv_layers.new(name='UVMap')
    portrait = head.data.uv_layers.new(name='Portrait')
    for poly in head.data.polygons:
        for i in poly.loop_indices:
            x,y,z = verts[head.data.loops[i].vertex_index]
            u = .5+atan2(x,-y-.014)/tau
            if poly.center.x<0 and u>.9:
                u -= 1
            if poly.center.x>0 and u<.1:
                u += 1
            portrait.data[i].uv = (u,(z-.49)/.34)
    head.data.uv_layers.active_index = 0
    surface = BVHTree.FromPolygons(verts,faces)
    rand = random.Random(72)
    for k in [-1,1]:
        center = local(.293125*k,8.2164,1.30435)
        oval(center,(.0123,.0123,.0123),'e9ded2',32)
        for radius,color,off in [(.0059,'283b42',0),(.0052,'446674',.0001),(.0026,'121418',.0002)]:
            mat(color,r=.21)
            grid([[center+V((radius*u*cos(t),-sqrt(.01235**2-(radius*u)**2)-off,radius*u*sin(t)-.001)) for t in angles(24)] for u in steps(6)],color,True)
        oval(center+V((-.0017,-.0125,.0006)),(.0009,.0004,.0009),white,10)
        def brow(u,offset):
            x=k*(.012+.043*u)
            z=.695+.006*sin(pi*u)-.004*u+offset+.001*k
            return surface.ray_cast(V((x,-.2,z)),V((0,1,0)))[0]
        for j in range(85):
            u=rand.random()*.91
            dz=rand.uniform(-.002,.002)*sin(u*pi)
            pts=[brow(u+t*.09,dz+.003*t*(1-u)) + V((0,-.001,0)) for t in steps(3)]
            tube(pts,[.00035,.00055,.00036,.00008],rand.choice(['765231','89643d','986f42']),4)

    def scalp(t,u):
        hairline=1.68-.45*cos(t)-.23*sin(t)**8+.16*max(0,-cos(t))+.04*sin(5*t)+.014*sin(17*t)+.008*cos(36*t)
        a=(1-u)*hairline
        v=V((sin(t)*sin(a),-cos(t)*sin(a),cos(a)))
        p=surface.ray_cast(V((0,-.021,.686)),v)[0]
        fullness=.001+.008*u+.012*sin(u*pi)*max(0,cos(t))**2
        return p+v*fullness

    grid([[scalp(t,u) for t in angles(90)] for u in steps(30)],'977140',True)
    # Tapered swept locks, with shorter darker fibers on the sides.
    for i in range(1250):
        t=rand.uniform(-pi,pi)
        u=rand.random()**1.45*.997
        top=min(1,max(0,cos(t))**3+u)
        length=min(1-u,rand.uniform(.08,.22)*(.36+.81*top))
        sweep=rand.uniform(.29,.83)*top
        lift=rand.uniform(.002,.009)*top
        pts=[]
        for v in steps(6):
            offset=V((-.004*top*v,-.002*cos(t),lift*sin(v*pi)))
            pts.append(scalp(t-sweep*v,u+length*v)+offset+V((.003*sin(4*t+v*4)*v,0,-.008*v*v*max(0,cos(t)))))
        radius=rand.uniform(.00048,.00142)*(.48+.52*top)
        palette=['ac814a','cda05e','d9b677','ebcc8f'] if top>.61 else ['926633','b98c52','c8a265']
        tube(pts,[radius*r for r in [.45,.94,1,.95,.73,.45,.04]],rand.choice(palette),4)

first_head_part=len(s.objects)
sculpt_head()
# Rotate the entire head about the upper neck, with soft falloff at the collar.
pitch={'dom':-.125,'szkola':.28,'praca':.135,'gory':.012}.get(scene,0)
yaw={'dom':-.24,'szkola':.045,'praca':.055,'gory':.16,'nieznana':.24}.get(scene,0)
rotation=Matrix.Rotation(yaw,3,'Z') @ Matrix.Rotation(pitch,3,'X')
pivot=V((0,0,.57))
for part in list(s.objects)[first_head_part:]:
    for vertex in part.data.vertices:
        point=vertex.co
        blend=min(1,max(0,(point.z-.527)/.065))
        vertex.co=point.lerp(pivot+rotation@(point-pivot),blend)

