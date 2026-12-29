"""Winter junction. Keep the standing patch and the three anonymous destinations."""
def detail_nieznana():
    rand = random.Random(72)
    powder = 'e3eaf0'
    packed = '9baebb'
    register('plaster', .38, powder+' '+packed)
    mat(powder, r=.9)
    mat(packed, r=.8)

    # Work on the existing terrain and its four cut edges together.
    terrain = next(o for o in s.objects if o.type == 'MESH' and o.data.name.startswith('656355'))
    terrain.data.materials[2] = mat(powder)
    terrain.data.materials.append(mat(packed))
    tracks = [(.115*(-1)**i-.065*i, -.335-i*.286) for i in range(4)]

    def drift(x,y):
        margin = abs(x+.21*sin(y*3))-.49
        bank = min(1,max(0, max(margin, y-.16)*1.3))
        noise = fractal(V((3*x,3*y,3)),.85,2,5)
        z = -.003 + bank*(.127+.079*noise+.039*sin(5*x+3*y))
        z += .059*exp(-16*((x-.986)**2+(y-.308)**2))
        z += (.012*noise+.005*sin(21*x+9*y))*min(1,3*(x*x+y*y))
        for u,v in tracks:
            d = ((x-u-.18*(y-v))/.065)**2+((y-v)/.147)**2
            if d < 3:
                z += .012*exp(-5*(d-1)**2)-.045*exp(-1.6*d*d)
        return z

    for obj in list(s.objects):
        if obj.type != 'MESH':
            continue
        data = obj.data
        color = data.materials[0].name
        if obj == terrain or color == '504b44':
            for vert in data.vertices:
                x,y,z = vert.co
                if z > -.02:
                    vert.co.z = drift(x,y)
            data.update()
        elif data.name.startswith('Stone'):
            x,y,_ = obj.location
            obj.location.z = drift(x,y)-rand.uniform(.008,.045)
        elif color == snow and len(data.vertices) == 60:
            b.data.objects.remove(obj,do_unlink=True)
        elif color in ('2675ad','d99b12','ad2828') or (color == snow and obj.location.z > 1):
            b.data.objects.remove(obj,do_unlink=True)

    for face in terrain.data.polygons:
        x,y,z = face.center
        if any(((x-u-.18*(y-v))/.053)**2+((y-v)/.124)**2 < 1 for u,v in tracks):
            face.material_index = 5

    # Break up the exposed leaders with smaller, snow-dusted terminal shoots.
    leaders = [o.data for o in s.objects if o.type == 'MESH'
               and o.data.materials[0].name == '705038' and len(o.data.vertices) == 30]
    for trunk in leaders:
        tip = sum((v.co for v in trunk.vertices[-10:]), V())/10
        h = tip.z+.055
        for j in range(7):
            a = 2.4*j
            p = tip-V((0,0,h*(.04+j*.007)))
            q = p+V((cos(a)*.026,sin(a)*.026,.028))*h
            tube([p,(p+q)/2,q],[.006,.012,.001],'29503a',6)
        oval(tip,(.012,.013,.019),powder,10)

    # Solid enamel arrows with a dark perimeter, backed by the existing timber post.
    x,y = .986,.308
    for i,k in enumerate((-1,1,-1)):
        z = 1.386+i*.238
        paint = ('2169a1','e39b16','b02e24')[i]
        def plaque(outline,front,back,color):
            verts = [(x+k*u,y+d,z+h) for d in (front,back) for u,h in outline]
            n = len(outline)
            faces = [list(range(n)), list(reversed(range(n,2*n)))]
            faces += [[j,j+n,(j+1)%n+n,(j+1)%n] for j in range(n)]
            if k < 0:
                faces = [f[::-1] for f in faces]
            a = mesh(verts,faces,color,False)
            bevel = a.modifiers.new('Rolled edge','BEVEL')
            bevel.width = .0015
            bevel.segments = 2
        plaque([(-.296,-.084),(.442,-.084),(.554,0),(.442,.084),(-.296,.084)],-.079,-.044,'383d3c')
        plaque([(-.288,-.076),(.437,-.076),(.437,.076),(-.288,.076)],-.085,-.078,'f6f4e9')
        plaque([(.437,-.076),(.54,0),(.437,.076)],-.085,-.078,paint)
        # Carry the route colour around to the reverse for the orbit view.
        plaque([(.437,-.076),(.54,0),(.437,.076)],-.045,-.04,paint)
        for dx in (-.021,.021):
            cyl((x+dx,y-.085,z+.056),(x+dx,y-.087,z+.056),.011,steel,16)
        # Snow collects on the horizontal lip, thinning at both ends.
        line = [(x+k*(-.29+.73*t),y-.062,z+.084) for t in steps(40)]
        tube(line,[.002+sin(pi*t)**.4*rand.uniform(.015,.028) for t in steps(40)],powder,12)
    oval((x,y,2.073),(.052,.052,.026),powder)
    for obj in s.objects:
        if obj.type == 'FONT':
            obj.data.size = .14
            obj.data.offset = .002
            obj.location.z -= .006
            if obj.data.body == '?':
                obj.location.x += .048

detail_nieznana()
