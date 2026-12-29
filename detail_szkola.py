"""Classroom furniture and school supplies, in metres."""
def detail_szkola():
    box((-1.645,0,2.366),(.024,1.84,.216),'e3ded2',.002)
    box((-1.601,0,2.265),(.082,1.805,.048),'dbdad3')
    for obj in s.objects:
        if obj.type == 'FONT' and 1.14 < obj.location.y < 1.17:
            obj.data.shear = .16
            obj.data.space_character = 1.05
            obj.rotation_euler.y = -.018
            if obj.data.body == 'x = -b / 2a':
                obj.data.body = 'x = -b / (2a)'
    # Rolled enamel pen cup with a dark interior and sharpened pencils.
    x,y = .575,-.53
    mat('335761',r=.29)
    cyl((x,y,.752),(x,y,.866),.043,'335761')
    cyl((x,y,.866),(x,y,.867),.039,'17262b')
    tube([(x+.042*cos(a),y+.042*sin(a),.866) for a in angles(24)+[0]],.002,steel,6)
    for i,a in enumerate(angles(6)):
        def point(d):
            return (x+d*.25*cos(a),y+d*.25*sin(a),.766+d)
        h = .174+.017*sin(4*i)
        tube([point(d) for d in (.077,h,h+.017)], [.005,.005,.001],colors[i],6)
        tube([point(h),point(h+.014)],[.0052,.0014],'e1bd87',6)
    # A shallow beech bookcase fits between the radiator and the cut wall.
    oak = 'cca87a'
    box((-1.625,-1.103,.365),(.025,.514,.7),'af8156')
    for y in (-1.354,-.852):
        box((-1.474,y,.374),(.327,.022,.698),oak)
    for z in (.057,.39,.721):
        box((-1.474,-1.103,z),(.334,.52,.021),oak)
    box((-1.494,-1.103,.023),(.25,.473,.046),wood)
    for i,c in enumerate(('284e57','284e57','903529','cf9d57','243453','243453')):
        y = -1.3+i*.069
        x = -1.337+.007*cos(5*i)
        box((x-.126,y,.551),(.252,.065,.30),c,.005)
        box((x,y,.59),(.003,.047,.122),'e9e3ce',.001)
        for z in (.627,.614,.562):
            box((x+.002,y,z),(.001,.036,.003),trim,0)
        cyl((x,y,.455),(x+.003,y,.455),.013,steel,12)
        cyl((x+.003,y,.455),(x+.004,y,.455),.009,black,12)
    for i in range(5):
        box((-1.471+.008*sin(i),-1.19,.088+i*.04),(.267,.207,.039),colors[i])
        box((-1.336+.008*sin(i),-1.19,.088+i*.04),(.003,.202,.031),'e9e3ce',0)

    # Arching leaves with folded midribs and tapered tips.
    x,y = -1.47,-1.132
    for z,r,h in ((.732,.104,.018),(.75,.089,.129),(.867,.099,.022)):
        cyl((x,y,z),(x,y,z+h),r,'e6dfcb')
    cyl((x,y,.889),(x,y,.891),.088,'392017')
    for i in range(25):
        a = i*2.4
        reach = .102+.105*(i/24)
        def leaf(t,w):
            r = reach*t**1.25
            d = w*.024*sin(pi*t)**.76
            return (x+r*cos(a)-d*sin(a),y+r*sin(a)+d*cos(a),
                    .88+(.47-.009*i)*sin(t*(1.55+i*.079))+.35*abs(d))
        grid([[leaf(t,w) for w in (-1,0,1)] for t in steps(12)],
             ('355238','4d6745','5f7632')[i%3])

    green = '30544c'
    for k in (-1,1):
        x = k*1.216
        for y in (.399,.805):
            box((x,y,.686),(.688,.033,.052),green)
            for dx in (-.338,.338):
                cyl((x+dx,y,0),(x+dx,y,.038),.024,black,12)
        for dx in (-.338,.338):
            box((x+dx,.602,.686),(.033,.41,.052),green)
        for dx in (-.16,.16):
            cyl((x+dx,.952,.834),(x+dx,.944,.834),.008,steel,12)
        box((x,.638,.785),(.294,.195,.004),colors[1+k],.002)
        box((x-.047,.638,.788),(.105,.062,.001),'e9e3ce',0)
    box((0,-.689,.682),(1.4,.035,.064),trim)
    box((0,-.668,.536),(1.36,.018,.25),'af8156')
    for x in (-.637,.637):
        for z in (.451,.615):
            cyl((x,-.677,z),(x,-.681,z),.008,steel,12)
    for x in (-.699,.699):
        for y in (-.68,-.182):
            cyl((x,y,0),(x,y,.033),.026,black,12)

    # Replace the overlapping placeholder blocks with sewn, rounded panels.
    for obj in list(s.objects):
        if obj.type != 'MESH' or obj.data.materials[0].name not in (
                '293448','505d68','73828b','b58861',black):
            continue
        center = obj.matrix_basis @ (sum(map(V,obj.bound_box),V())/8)
        if .86 < center.x < 1.1 and -.66 < center.y < -.35 and .1 < center.z < .55:
            b.data.objects.remove(obj,do_unlink=True)

    def panel(y,z,w,h,depth,c):
        def rim(a,f,dy):
            def rounded(v):
                return copysign(abs(v)**.62,v)
            return (.992+f*w*rounded(cos(a)),y+dy*depth,z+h*f*rounded(sin(a)))
        grid([[rim(a,f,d) for a in angles(40)] for f,d in
              ((0,1),(.8,1),(.95,.8),(1,.48),(1,-.48),(.95,-.8),(.8,-1),(0,-1))],c,True)
        tube([rim(a,1.005,-.35) for a in angles(48)+[0]],.005,black,6)
        tube([rim(a,.955,-.798) for a in angles(48)+[0]],.0026,'73828b',6)
        px,py,pz = rim(.82,1,-.35)
        tube([(px,py,pz),(px+.01,py-.013,pz-.015),(px+.015,py-.017,pz-.051)],.005,steel,6)
    panel(-.45,.242,.185,.242,.115,'293448')
    panel(-.576,.177,.155,.132,.052,'505d68')
    box((.992,-.63,.213),(.076,.007,.038),'b58861')
    tube([(.992+.058*cos(t*pi),-.44,.473+.061*sin(t*pi)) for t in steps(14)],.011,black)
    for k in (-1,1):
        tube([(.992+k*(.08+.053*sin(t*pi)),-.37+.123*sin(t*pi),.422-.36*t)
              for t in steps(18)],.023,'293448')

detail_szkola()
