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

    # Flushed cheeks, a cool temple shadow and a little variation in the skin.
    tint([212, 144, 118], .7*patch(.033,.658,.065,.09))
    tint([176, 76, 69], .34*patch(.049,.654,.026,.016))
    tint([140, 92, 82], .19*patch(.073,.689,.018,.036))
    tint([160, 92, 77], .26*patch(.008,.589,.021,.005))
    tint([177, 82, 59], .32*patch(0,.64,.016,.009))
    tint([117, 61, 43], .36*patch(.031,.684,.021,.011))
    tint([112, 78, 70], .22*patch(.032,.672,.02,.005))
    tint([73, 42, 31], .76*patch(.035,.695,.023,.0052))
    tint([109,65,58],.38*patch(.032,.672,.016,.0024))
    tint([107,63,59],.52*patch(.032,.682,.017,.002))
    tint([154,89,79],.29*patch(0,.622,.003,.008))
    tint([245,190,154],.38*patch(.005,.62,.0025,.007))
    tint([242, 188, 148], .45*patch(0,.709,.038,.019))
    tint([139, 76, 62], .33*patch(.008,.633,.007,.004))
    tint([69, 34, 24], .76*patch(.008,.633,.004,.0024))
    lip_line = .606 + .001*(x/.026)**2
    extent = np.clip(1-(x/.026)**2,0,1)**.7
    lip = np.clip(1-(abs(z-lip_line)/(.008*extent+.0001))**4,0,1)
    tint([181, 78, 78], front*lip*.92)
    tint([69, 27, 21], front*extent*np.exp(-((z-lip_line)/.0012)**2))
    freckles = (rng.random(x.shape)>.99)*patch(.043,.654,.04,.019)
    grain = rng.normal(0, 4.5, x.shape) - 40*freckles
    for _ in range(32):
        cx,cz = rng.uniform(.017,.068),rng.uniform(.61,.666)
        spot = patch(cx,cz,.0016,.0014)*(np.sign(angle)==rng.choice([-1,1]))
        tint([129,54,39],rng.uniform(.06,.23)*spot)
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
        point.x *= 1+.078*exp(-((z-.636)/.046)**2)+.095*exp(-((z-.589)/.026)**2)
        def region(cx,cz,w,h):
            return min(1,max(0,(-y-.04)/.05))*exp(-((abs(x)-cx)/w)**2-((z-cz)/h)**2)
        # Forward cheek pads and chin, wide alae and a rounded nasal tip.
        point.y -= .005*region(.044,.648,.025,.024)+.004*region(0,.578,.028,.017)
        point.x += x*.24*region(0,.639,.021,.014)
        point.x += x*.062*region(0,.605,.038,.014)
        point.y -= .002*region(0,.646,.012,.009)
        point.z += .0016*region(.025,.605,.012,.009)+.001*sin(x*54)*region(.023,.608,.02,.012)
        point.y -= .003*region(.028,.695,.026,.009)
        point.z += .0013*sin(x*55)*region(.031,.699,.035,.017)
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
        if shop or scene=='nieznana':
            bud=V((k*.088,-.018,.652))
            mat('fafaf8',r=.23)
            oval(bud,(.009,.008,.009),'fafaf8')
            stem=bud+V((.004*k,-.004,0))
            tip=stem+V((-.003*k,-.006,-.022))
            cyl(stem,tip,.004,'fafaf8',16)
            oval(tip,(.0038,.0038,.002),steel,12)
            oval(stem+V((k*.002,-.004,.001)),(.0017,.001,.003),'202327',12)
        center = local(.293125*k,8.2164,1.30435)
        center.y -= .0017
        oval(center,(.017,.0123,.0123),'e9ded2',32)
        for radius,color,off in [(.006,'1c252a',0),(.0053,'46595c',.0001),(.0032,'0d1017',.0002)]:
            mat(color,r=.21)
            def iris(u,t):
                dx,dz = radius*u*cos(t),radius*u*sin(t)-.00115
                depth = .0123*sqrt(1-(dx/.017)**2-(dz/.0123)**2)
                return center+V((dx,-depth-.0001-off,dz))
            grid([[iris(u,-t) for t in angles(24)] for u in steps(6)],color,True)
        oval(center+V((-.0019,-.0128,-.00055)),(.0011,.0005,.0011),'fafafa',12)
        def brow(u,offset):
            x=k*(.010+.045*u)
            z=.693+.004*sin(pi*u)-.002*u+offset+.0008*k
            return surface.ray_cast(V((x,-.2,z)),V((0,1,0)))[0]
        for j in range(125):
            u=rand.random()*.91
            dz=rand.uniform(-.003,.003)*(1-u**3)
            pts=[brow(u+t*.09,dz+.003*t*(1-u)) + V((0,-.001,0)) for t in steps(3)]
            tube(pts,[.00032,.00053,.00036,.00006],rand.choice(['463023','593c2c','735039']),4)

    def scalp(t,u):
        hairline=1.68-.45*cos(t)-.23*sin(t)**8+.16*max(0,-cos(t))+.04*sin(5*t)+.014*sin(17*t)+.008*cos(36*t)
        a=(1-u)*hairline
        v=V((sin(t)*sin(a),-cos(t)*sin(a),cos(a)))
        p=surface.ray_cast(V((0,-.021,.686)),v)[0]
        fullness=-.003+.014*u+.011*sin(u*pi)*max(0,cos(t))**2
        fullness+=.003*sin(14*t+6*u)*sin(pi*u)
        return p+v*fullness

    roots=mat('654734',r=.87)
    roots.node_tree.nodes.get('Principled BSDF').inputs['IOR'].default_value=1.28
    grid([[scalp(t,u) for t in angles(90)] for u in steps(30)],roots.name,True)
    # Locks share a bend, but individual fibers separate at the tips.
    tones=['55382a','674936','816046','946e4d','aa835c','b9936e']
    for tone in tones:
        mat(tone,r=.64)
    def lock(t,u,end,sweep,lift,drop,count):
        phase=rand.uniform(0,tau)
        shade=rand.randrange(1,5) if lift>.009 else rand.randrange(1,3)
        for j in range(count):
            angle=t+rand.uniform(-.064,.064)
            turn=sweep+rand.uniform(-.064,.064)
            height=lift*rand.uniform(.65,1.28)
            fall=drop*rand.uniform(.53,1.27)
            pts=[]
            for v in steps(7):
                theta=angle+turn*v+.09*sin(phase+v*5)
                pos=scalp(theta,mix(u,end,v))
                normal=(pos-V((0,-.021,.686))).normalized()
                pts.append(pos+normal*(height*sin(pi*v*.83)+.003*sin(phase+v*8))
                           +V((.009*sin(phase+v*5)*v,-.009*v if drop else 0,-fall*v*v)))
            radius=rand.uniform(.00031,.00089)
            tone=tones[shade+rand.choice([-1,0,0,1])]
            tube(pts,[radius*r for r in [.45,.94,1,.95,.83,.62,.34,.025]],tone,4)

    for i in range(195):
        t=rand.uniform(-pi,pi)
        u=rand.random()*.98
        top=min(1,max(0,cos(t))**3+u)
        lock(t,u,max(0,u-.1-.25*top),rand.uniform(-.46,.48)*top,
             rand.uniform(.004,.019)*top,0,5)
    for i in range(78):
        t=rand.uniform(-.88,.88)
        lock(t,rand.uniform(.19,.51),rand.uniform(.002,.12),
             .29*cos(5*t)+rand.uniform(-.29,.29),rand.uniform(.009,.027),
             rand.uniform(.008,.028),7)
    for i in range(58):
        t=rand.uniform(-1.5,1.5)
        lock(t,rand.uniform(.61,.99),rand.uniform(.25,.55),
             rand.uniform(-.72,.38),rand.uniform(.007,.021),0,5)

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

