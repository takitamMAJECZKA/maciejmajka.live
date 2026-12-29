"""Room-specific soft furnishings and workstation fittings, in metres."""
def detail_dom():
    before = set(s.objects)
    # Replace the two rigid bedding layers and their four straight ribbons.
    for obj in list(s.objects):
        if obj.type != 'MESH':
            continue
        colour = obj.active_material.name
        count = len(obj.data.vertices)
        if (colour in ('526360', 'b66b3c') and count == 64*29) or colour == 'e8bc83':
            b.data.objects.remove(obj, do_unlink=True)

    def cloth(u, v, throw=False):
        # Arc length beyond each rounded shoulder falls vertically.
        x = .688*u
        y = -.51+.185*v if throw else -.285+.842*v
        dx = max(0, abs(x)-.378)
        dy = max(0, -.735-y)
        side = min(1, dx/.108)
        foot = min(1, dy/.116)
        fold = sin(27*y+4*u)+.48*sin(53*y-3*u)
        wave = sin(34*x+5*y)+.55*cos(58*x-7*y)
        x = copysign(min(.378,abs(x))+.093*(1-exp(-dx/.079)), x)
        x += side*(.013*fold+.018*foot)
        y = max(-.735,y)-.12*(1-exp(-dy/.092))+.014*foot*wave
        y += .012*sin(6*u+v)+.009*cos(12*u+2*v)
        z = .558-hypot(dx*side,dy*foot)*.78 + .056*side*foot
        z += .012*sin(10*x+6*y)+.007*wave+.005*fold+.003*sin(91*x-25*y)
        z += .015*side*sin(15*y+u)+.012*foot*cos(22*x)
        if throw:
            x += .015*u
            z += .019+.004*cos(28*u+3*v)-.012*side
        return (1.26+x,y,z)

    def blanket(throw, colour):
        rows = [[cloth(2*i-1,2*j-1,throw) for i in steps(80)]
                for j in steps(30 if throw else 76)]
        obj = grid(rows,colour)
        obj.name = 'GEO-Woven throw' if throw else 'GEO-Duvet'
        mod = obj.modifiers.new('Folded edge','SOLIDIFY')
        mod.thickness = .012 if throw else .025
        for edge in (rows[0],rows[-1],[r[0] for r in rows],[r[-1] for r in rows]):
            tube(edge,.006 if throw else .009,colour,7)
    blanket(False,'526360')
    blanket(True,'b66b3c')
    for v in (-.81,-.74,.74,.81):
        tube([(x+.002*u,y,z+.003) for u in [2*i-1 for i in steps(80)]
              for x,y,z in [cloth(u,v,True)]],.0035,'efcb92',6)
    for k in (-1,1):
        for i in range(32):
            x,y,z = cloth(k,i/16-.97,True)
            tube([(x,y,z),(x+.005*k,y,z-.022),(x+.009*k,y+.005*sin(i),z-.045-.007*cos(i))],
                 .0032,'d9a971',5)

    # Propped linen cushion with a piped perimeter and pinched corners.
    def cushion(a,t):
        u,v = [copysign(abs(q)**.45,q) for q in (cos(a),sin(a))]
        h = sin(t)**.6
        return (1.26+.332*u*h,.905+.097*cos(t)+.064*v*h,
                .697+.191*v*h+.014*sin(8*u)*v*h-.032*cos(t))
    grid([[cushion(a,pi*t) for a in angles(64)] for t in steps(28)],'efe7d4',True)
    tube([cushion(a,pi/2) for a in angles(80)+[0]],.005,'c7baa3',6)
    # Pivoting brass reading light attached to the oak slats.
    lamp_start = set(s.objects)
    brass = 'bf915d'
    mat(brass,1,.32)
    cyl((.371,1.235,1.275),(.371,1.185,1.275),.079,black)
    cyl((.371,1.186,1.275),(.371,1.002,1.275),.014,brass)
    cyl((.371,1.002,1.275),(.533,.894,1.344),.012,brass)
    oval((.371,1.002,1.275),(.023,.023,.023),black)
    cyl((.533,.894,1.344),(.533,.894,1.284),.031,brass)
    def shade(r,z):
        return [(.533+r*cos(a),.894+r*sin(a),z) for a in angles(40)]
    grid([shade(r,z) for r,z in [(.126,1.165),(.127,1.173),(.063,1.29),(.056,1.297),(0,1.297)]],black,True)
    rim = shade(.126,1.166)
    tube(rim+rim[:1],.004,brass,8)
    glow = 'ffdda2'
    inputs = mat(glow).node_tree.nodes.get('Principled BSDF').inputs
    inputs['Emission Color'].default_value = (1,.62,.27,1)
    inputs['Emission Strength'].default_value = 2.4
    cyl((.533,.894,1.162),(.533,.894,1.169),.12,glow,40)
    oval((.533,.894,1.164),(.047,.047,.03),glow)
    for fixture in set(s.objects)-lamp_start:
        fixture.location.z -= .113
    # Lumbar cushion, with narrow contrasting cord along the sewn edge.
    def bolster(a,t):
        u,v = [copysign(abs(q)**.57,q) for q in (cos(a),sin(a))]
        h = sin(t)**.68
        return (1.285+.224*u*h,.674+.074*cos(t)+.027*v*h+.011*u,
                .653+.097*v*h-.009*u+.005*cos(8*u)*v)
    grid([[bolster(a,pi*t) for a in angles(48)] for t in steps(20)],'b66b3c',True)
    tube([bolster(a,pi/2) for a in angles(64)+[0]],.0035,'efcb92',6)
    # Stitched desk pad, cork coaster, pocket notebook and pen.
    for y in (-.439,-.145):
        tube([(-.282,y,.761),(.44,y,.761)],.0015,'7a888b',6)
    cyl((.574,-.32,.752),(.574,-.32,.758),.061,'93633f')
    for z,h,c in [(.755,.005,'253e40'),(.764,.014,'eee4cc'),(.773,.005,'253e40')]:
        box((.261,-.61,z),(.165,.228,h),c,.003).rotation_euler.z=-.12
    box((.318,-.617,.777),(.009,.227,.003),'bf8753').rotation_euler.z=-.12
    cyl((.192,-.651,.781),(.307,-.562,.781),.005,black,12)
    cyl((.293,-.573,.781),(.311,-.559,.781),.0055,steel,12)
    # Rear cable trough and desk frame.
    box((-.02,-.723,.683),(1.39,.075,.062),'26292c',.008)
    for x in (-.699,.699):
        box((x,-.436,.684),(.048,.642,.061),'26292c')
        for y in (-.679,-.18):
            cyl((x,y,.018),(x,y,.04),.028,black,12)
    for obj in set(s.objects)-before:
        if not obj.name.startswith('GEO-'):
            obj.name = 'GEO-Dom-' + obj.active_material.name

detail_dom()
