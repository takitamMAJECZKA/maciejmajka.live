def detail_silownia():
    # Keep the grip centreline shared with the lifter. Replace the old bar,
    # hooks, pin dots, loose weights and duplicate bench legs in places.py.
    b.context.view_layer.update()
    for obj in list(s.objects):
        if obj.type != 'MESH':
            continue
        x, y, z = obj.matrix_world @ (sum(map(V, obj.bound_box), V()) / 8)
        if (abs(y-.016) < .15 and abs(z-1.135) < .24 and abs(x)<1.13
                or abs(abs(x)-.58)<.002 and .22<y<.251 and z>.1
                or abs(abs(x)-1.202)<.003 and abs(y+.557)<.003
                or abs(x)<.001 and min(abs(y+.67), abs(y-.205))<.001
                or abs(y+.232)<.001 and abs(z-.428)<.001):
            b.data.objects.remove(obj, do_unlink=True)

    chrome, enamel, vinyl, red, blue = 'c0c6cb','30353a','202226','b51e2e','20549a'
    mat(chrome,1,.23)
    mat(enamel,0,.34)
    mat(vinyl,0,.47)
    for color in (red,blue):
        mat(color,0,.41)
    before = set(s.objects)

    def plate(origin, axis, color, weight):
        # Revolve a recessed face and raised outer lip around a bored steel insert.
        n = V(axis)
        u = V((0,1,0)) if n.x else V((1,0,0))
        v = n.cross(u)
        def point(r,t,h):
            return V(origin) + r*(cos(t)*u+sin(t)*v) + h*n
        def turn(profile, finish):
            grid([[point(r,t,h) for t in angles(48)] for r,h in profile],finish,True)
        turn([(.096,-.029),(.211,-.029),(.212,-.032),(.222,-.032),
              (.225,-.029),(.225,.029),(.222,.032),(.212,.032),
              (.21,.028),(.102,.028),(.099,.031),(.096,.031),(.096,-.029)], color)
        turn([(.0255,-.032),(.095,-.032),(.097,-.03),(.097,.03),
              (.095,.032),(.027,.032),(.0255,.03),(.0255,-.032)],chrome)
        for side in ((1,-1) if n.x else (1,)):
            for t in (0,pi):
                for label,h,offset in ((str(weight),.068,.011),('KG',.025,-.025)):
                    letter=text(label,point(.155,t,.03*side)+offset*v,h,white)
                    letter.rotation_euler=Matrix((side*u,v,side*n)).transposed().to_euler()
            for sign in (-1,1):
                grid([[point(r,sign*(.55+2.04*i/24),side*.0296)
                       for i in range(25)] for r in (.17,.16)[::side*sign]],white)

    def shaft(start,end,r,color):
        cyl((start,.016,1.135),(end,.016,1.135),r,color,32)

    shaft(-.66,.66,.017,chrome)
    box((0,-.232,.428),(.354,1.478,.094),vinyl,.029)
    box((0,-.232,.364),(.118,1.41,.054),enamel)
    for y in (-.67,.205):
        box((0,y,.2),(.083,.088,.354),enamel)
        box((0,y,.034),(.64,.096,.062),enamel)
        for k in (-1,1):
            box((k*.3,y,.035),(.059,.11,.07),black)
    for k in (-1,1):
        x=k*.58
        tube([(k*.177,-.935,.437),(k*.177,.47,.437)],.003,'63636a',6)
        mat('888d90',1,.48)
        shaft(k*.229,k*.445,.0174,'888d90')
        shaft(k*.399,k*.406,.0177,chrome)
        shaft(k*.655,k*1.1,.025,chrome)
        shaft(k*.65,k*.687,.043,chrome)
        plate((k*.719,.016,1.135),(k,0,0),red,25)
        shaft(k*.752,k*.798,.045,black)
        box((k*.775,-.026,1.163),(.04,.028,.052),enamel)
        shaft(k*1.1,k*1.102,.019,black)
        for z in (.032,.096,.16):
            plate((k*1.202,-.557,z),(0,0,1),blue,20)
        # Lined J cups with a front stop and a wraparound mounting bracket.
        box((x,.284,1.086),(.094,.103,.155),enamel)
        cyl((x,.218,1.144),(x,.235,1.144),.022,chrome,6)
        box((x,.111,1.092),(.07,.265,.042),enamel)
        box((x,.111,1.1155),(.069,.265,.005),black,.001)
        box((x,-.024,1.116),(.07,.018,.081),enamel)
        for j in range(25):
            z=.169+j*.068
            for point,direction in [((x,.25,z),(0,-1,0)),((x+.0375,.288,z),(1,0,0))]:
                p=V(point)
                cyl(p,p+.001*V(direction),.017,'555960',12)
                cyl(p+.001*V(direction),p+.002*V(direction),.013,'060709',12)
        for y in (-.44,.85):
            box((x,y,.046),(.114,.077,.092),black)
        box((x,.286,.091),(.154,.275,.018),enamel)
        for side in (-1,1):
            brace=box((x,.288+side*.135,.198),(.061,.053,.31),enamel)
            brace.rotation_euler.x=side*pi/4
        cyl((x-.048,.288,.296),(x+.048,.288,.296),.019,chrome,6)
        for y in (.18,.39):
            cyl((x,y,.1),(x,y,.117),.021,chrome,6)
        # Independent end frames carry both tiers of dumbbells.
        end=k*1.448
        box((end,1.045,.427),(.06,.074,.83),enamel)
        box((end,1.045,.034),(.093,.51,.068),enamel)
        for y in (.827,1.263):
            box((end,y,.036),(.103,.078,.072),black)
        for z in (.313,.841):
            box((end,1.045,z-.044),(.065,.361,.049),enamel)
            cyl((end,.856,z-.044),(end,.866,z-.044),.015,chrome,6)
    for z in (.313,.841):
        box((0,.889,z+.029),(2.958,.022,.035),enamel)
    for obj in set(s.objects)-before:
        obj.name='GEO-gym-'+obj.data.name

if scene == 'silownia':
    detail_silownia()
