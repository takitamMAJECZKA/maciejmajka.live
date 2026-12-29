def detail_gory():
    # Early snow at Hala Gasienicowa. Keep the existing ridgeline and trail anchors.
    local = random.Random(217)
    uniform = local.uniform
    terrain = next(o.data for o in s.objects if o.type == 'MESH'
                   and o.active_material and o.active_material.name == '656355'
                   and len(o.data.vertices) == len(vs))
    # Replace the lowland snow ovals from places with connected surface patches.
    for obj in list(s.objects):
        if (obj.type == 'MESH' and obj.active_material == mat(snow)
                and len(obj.data.vertices) == 60 and len(obj.data.polygons) == 50):
            b.data.objects.remove(obj, do_unlink=True)

    def field(x, y, scale):
        return fractal(V((scale*x, scale*y, 7.3)), .82, 2, 4)

    def trail(y):
        return .34*sin(2.9*y)*min(1, abs(y)*1.5)

    granite, shadow, turf, ice = '626674', '414651', '886336', 'e3e9ee'
    register('stone', .74, ' '.join((granite, shadow, turf)))
    for color in (granite, shadow, turf, ice):
        terrain.materials.append(mat(color, r=.89))

    for face in terrain.polygons:
        x, y, z = face.center
        nz = face.normal.z
        drift = field(x, y, 3.2)
        if z > .23 + .18*drift + .09*sin(6*x) or nz < .48:
            # Snow accumulates on ledges and in gullies, exposing steep ribs.
            if nz + .23*drift + .29*z > .82:
                face.material_index = 8
            else:
                face.material_index = 6 if face.normal.x + .46*drift < -.08 else 5
            face.use_smooth = nz > .65
        else:
            distance = abs(x-trail(y)) + .07*drift
            if drift + .32*field(x,y,8) > (.33 if distance > .34 else .47):
                face.material_index = 8
            elif distance < .34:
                face.material_index = 1
            else:
                face.material_index = 7 if drift > -.26 else 3

    # Fit chipped flagstones to the local slope. Keep the pole tips and boots clear.
    for row in range(6):
        cy = -1.30 + .19*row
        cuts = [-.335, uniform(-.11,.11), .335] if row % 3 == 1 else [-.335, uniform(-.21,-.06), uniform(.06,.19), .335]
        for left, right in zip(cuts,cuts[1:]):
            cx = trail(cy) + (left+right)*.5
            width = (right-left)*.49
            depth = uniform(.076,.108)
            ring = []
            for u, v in ((-1,-.6),(-.72,-1),(.67,-1),(1,-.56),
                         (1,.68),(.62,1),(-.76,1),(-1,.52)):
                x = cx + width*u*uniform(.85,1.04)
                y = cy + depth*v*uniform(.8,1.04)
                ring.append((x,y,height(x,y)))
            verts = [(x,y,z-.038) for x,y,z in ring]
            verts += [(x,y,z+.016) for x,y,z in ring]
            verts += [(mix(x,cx,.13),mix(y,cy,.13),z+uniform(.021,.036)) for x,y,z in ring]
            faces = [(i+k,(i+1)%8+k,(i+1)%8+k+8,i+k+8) for k in (0,8) for i in range(8)]
            faces.extend((tuple(reversed(range(8))),tuple(range(16,24))))
            mesh(verts,faces,local.choice(('767065','a39d92','625f56','807566')),False)

    # Bent tussocks in groups, leaving the worn centre of the trail open.
    for color in ('955827', 'bd8035', 'd4a654', '75612f'):
        verts, faces = [], []
        for _ in range(135):
            cx, cy = uniform(-1.83,1.83), uniform(-1.32,.35)
            if abs(cx-trail(cy)) < .39 or field(cx,cy,3.2) > .3:
                continue
            h = uniform(.042,.128)
            for _ in range(18):
                x, y = cx+uniform(-.063,.063), cy+uniform(-.06,.06)
                base = V((x,y,height(x,y)-.012))
                a = uniform(0,tau)
                side = V((-sin(a),cos(a),0))*uniform(.003,.008)
                lean = V((cos(a)+.32,sin(a),0))*uniform(.2,.8)*h
                up = V((0,0,h*uniform(.55,1.2)))
                mid = base + .64*up + .36*lean
                i = len(verts)
                verts.extend((base-side,base+side,mid+.68*side,mid-.68*side,base+up+lean))
                faces.extend(((i,i+1,i+2,i+3),(i+3,i+2,i+4)))
                if color == 'd4a654' and local.random() < .32:
                    tip = base + up + lean
                    axis = up*.34 + lean*.22
                    j = len(verts)
                    verts.extend((tip-.12*axis,tip+.4*axis+side,tip+axis,tip+.4*axis-side))
                    faces.append((j,j+1,j+2,j+3))
        mesh(verts,faces,color,False)

detail_gory()
