# Convenience store checkout. Blender units are metres, customer faces +Y.
from functools import lru_cache

# Collect photo prints for detail_praca, which owns the packed material and UVs.
shop_prints=[]
def shop_print(name,x,y,z,w,h,lit=False):
    shop_prints.append((name,lit,[[(x+w*u,y,z+h*v) for u in (-.5,.5)] for v in (-.5,.5)]))

green='00663f'
lime='a9d322'
oak='c19869'
graphite='343a39'
satin='abb3b4'
ivory='f6f1dc'
glass_panel='bbe8e5'
mat(satin,1,.33)
mat(green,0,.32)
mat(glass_panel,0,.095,.065)
mat('111e20',0,.15)
mat('c2cecc',1,.21)
mat('4a5b56',0,.32)
for light_color,strength in [('fff3da',6),('e8fbff',1.25),('fcf6ed',.55)]:
    shader=mat(light_color).node_tree.nodes['Principled BSDF'].inputs
    shader['Emission Color'].default_value=shader['Base Color'].default_value
    shader['Emission Strength'].default_value=strength

@lru_cache(None)
def label_mesh(msg,color):
    d=b.data.curves.new('Print','FONT')
    d.body=msg
    d.align_x=d.align_y='CENTER'
    d.size=1
    d.resolution_u=3
    d.materials.append(mat(color))
    return d

def print_label(msg,p,h,c=white):
    obj=b.data.objects.new('Label',label_mesh(msg,c))
    s.collection.objects.link(obj)
    obj.location=p
    obj.rotation_euler.x=pi/2
    obj.scale=(h,h,h)
    return obj

def turned(x,y,z,profile,color,n=18):
    grid([[(x+r*cos(a),y+r*sin(a),z+h) for a in angles(n)] for h,r in profile],color,True)

def brand(x,y,z,size):
    logo=print_label('żabka',(x,y,z),size,'fcf6ed')
    logo.data.offset=.013
    tube([(x+size*(u-.5)*1.17,y,z-size*(.49+.138*sin(u*pi))) for u in steps(24)],
         [size*(.009+.048*sin(pi*u)) for u in steps(24)],lime,8)

# Timber casework and recessed bottle shelves with LED strips.
box((0,1.203,1.19),(3.434,.194,2.38),oak,.009)
box((0,1.088,1.115),(3.304,.041,1.93),'292623',0)
box((0,1.009,2.235),(3.395,.299,.364),green,.018)
box((0,.856,2.055),(3.384,.02,.018),lime,0)
brand(-.982,.846,2.261,.235)
for x in [-1.665,-.739,.186,1.095,1.665]:
    box((x,.937,1.066),(.043,.399,1.991),oak,.004)
box((0,.93,.1),(3.369,.41,.186),graphite)
for row in range(5):
    z=.205+.371*row
    box((-.287,.927,z),(2.717,.374,.028),graphite,.003)
    box((-.287,.757,z-.019),(2.714,.019,.008),'fff3da',0)
    for j in range(24):
        x=-1.569+j*.111+.037*(j//8)
        family=(j//3+row*2)%7
        bottle=['39221a','344024','643117','697e77','365749','7a3d12','35211e'][family]
        paper=['a62620','f6e8c1','1e2125','f6f6ec','15573b','ebc780','242728'][family]
        ink=ivory if family in [0,2,4,6] else graphite
        mat(bottle,0,.14)
        h=[.298,.327,.278,.303,.302,.317,.302][family]+.008*cos(j*2.7)
        r=[.044,.039,.045,.042,.041,.039,.044][family]
        y=.866
        turned(x,y,z,[(.014,0),(.015,r*.87),(.024,r),(.63*h,r),(.69*h,.91*r),
                      (.74*h,.65*r),(.77*h,.41*r),(.93*h,.32*r),(.95*h,.39*r)],bottle)
        turned(x,y,z,[(h*.912,.016),(h,.016),(h+.002,0)],ink,12)
        turned(x,y,z,[(.057,r+.001),(.161,r+.001)],paper)
        for level in [.066,.151,h*.842]:
            radius=r+.002 if level<.16 else .0165
            turned(x,y,z,[(level,radius),(level+.005,radius)],'d2ab5b',12)
        print_label(['XV','GIN','OAK','ICE','DRY','XO','XX'][family],(x,y-r-.002,z+.116),.022,ink)
        box((x,.737,z),(.096,.008,.031),'ffcf1c' if j%5==1 else 'f9f6ec',0)
        if j%2==0 or j%5==1:
            print_label(['39,99','24,99','42,50','33,99'][j//2%4],(x,.731,z),.018,black)
# Refrigerated drinks bay with lit mullions, price channels and a return grille.
box((1.378,.928,1.103),(.52,.367,1.875),'c2cecc',.008)
box((1.378,.742,1.114),(.487,.012,1.798),'646d69',0)
for x in [1.124,1.631]:
    box((x,.645,1.105),(.027,.209,1.889),graphite,.004)
    box((x,.534,1.118),(.009,.007,1.78),'fff3da',0)
for i in range(7):
    z=.211+i*.257
    box((1.378,.644,z),(.494,.213,.015),steel,0)
    box((1.378,.532,z),(.498,.012,.034),white,0)
    shop_print('shelf',1.378,.523,z,.495,.034)
    for j in range(6):
        x=1.181+j*.079
        tint,wrap,cap=[('391c14','ce2120','bc211b'),('eb9f29','ff7622','48a241'),
                       ('bddfdf','308dd1','12519d'),('992239','e85883','763477'),
                       ('5b9e46','dae543','348842')][(j//3+i*2)%5]
        mat(tint,0,.19)
        y=.617+.006*sin(j+i)
        turned(x,y,z,[(.008,.027),(.015,.034),(.068,.032),(.084,.03),
                      (.135,.03),(.156,.034),(.176,.03),(.202,.014),(.217,.014)],tint,12)
        turned(x,y,z,[(.079,.031),(.137,.031)],wrap,12)
        turned(x,y,z,[(.21,.016),(.231,.016),(.231,0)],cap,12)
        oval((x,y-.031,z+.11),(.02,.002,.009),white,8)
box((1.378,.516,1.111),(.495,.006,1.817),glass_panel,0)
box((1.378,.626,.102),(.517,.229,.193),graphite)
for i in range(7):
    box((1.378,.506,.039+i*.018),(.453,.008,.006),steel,0)
print_label('NAPOJE',(1.37,.841,2.222),.092)

# Two stepped banks of sweets. The front lip follows each inclined tray.
box((-.44,-.644,.45),(2.314,.623,.90),oak,.013)
box((-.44,-.665,.935),(2.34,.687,.068),'666965',.014)
box((-.44,-1.005,.939),(2.322,.013,.028),satin,.003)
box((-.44,-1.085,.06),(2.321,.354,.112),graphite)
for x in [-1.598,-.796,-.002,.718]:
    box((x,-1.103,.488),(.025,.298,.864),oak,.005)
for shelf_x,count in [(-1.194,7),(-.398,7),(.358,6)]:
    width=.763 if count==7 else .691
    for i in range(4):
        z=.121+i*.198
        front=-1.292+i*.014
        box((shelf_x,front+.145,z),(width,.301,.019),graphite,.003).rotation_euler.x=.102
        box((shelf_x,front,z+.013),(width,.017,.041),trim,.002)
        if i%2==0:
            shop_print('shelf',shelf_x,front-.011,z+.013,width,.04)
        for j in range(count):
            x=shelf_x+(j-(count-1)/2)*width/count
            flavor=(int(5*shelf_x)+j//2+i*3)%8
            y=front+.094+.007*sin(j*4+i)
            bag='beans' if (j//3+i+int(shelf_x*3))%2 else 'bake'
            if (i==3 or shelf_x<-.9) and i!=1:
                # Heat-sealed pillow bags, with folded side panels and crimped ends.
                levels=[(.023,.042,.008),(.036,.043,.012),(.053,.046,.039),
                        (.104,.051,.041),(.163,.045,.022),(.174,.048,.004),(.184,.048,.004)]
                grid([[(x+w*cos(a),y+d*sin(a)+.21*(h-.096),z+h) for a in angles(12)]
                      for h,w,d in levels],'116347' if bag=='beans' else 'ba2319',True)
                # Follow the same twelve-sided cross sections as the foil.
                shop_prints.append((bag,False,[[
                    (x+w*cos(a),y+(d+.0008)*sin(a)+.21*(h-.096),z+h)
                    for a in angles(12)[7:12]] for h,w,d in levels[1:-1]]))
                box((x,y+.018,z+.179),(.095,.009,.004),'d8a95b',0)
            else:
                bar=['blue','orange','purple'][(j//2+i+int(shelf_x*4))%3]
                foil={'blue':'193d8e','orange':'f16718','purple':'774f97'}[bar]
                for layer in range(2+(j+i)%3):
                    a=z+.041+.033*layer
                    box((x,y,a),(.101,.136,.031),foil,.003)
                    shop_print(bar,x,y-.0685,a,.099,.027)
            if i%2==0:continue
            box((x,front-.011,z+.013),(.088,.005,.031),['fefcf3','ffca25','fefcf3','fa632c'][flavor%4],0)
            print_label(['2,99','4,49','3,99','1,99'][flavor%4],(x,front-.015,z+.013),.022,black)
        tube([(shelf_x-width/2,front+.02,z+.057),(shelf_x+width/2,front+.02,z+.057)],.004,steel,6)


# Cashier and customer screens with a flush stainless scanner and pin pad.
box((-.046,-.679,.976),(.469,.362,.014),satin)
box((-.046,-.689,.984),(.288,.256,.003),'111e20',0)
box((-.046,-.689,.987),(.268,.005,.002),'ef3c25',0)
for x in [-.886,-.494]:
    box((x,-.572,.977),(.246,.219,.015),black)
    cyl((x,-.569,.981),(x,-.569,1.257),.023,trim)
    box((x,-.563,1.279),(.376,.057,.243),black,.013)
    box((x,-.595,1.279),(.348,.006,.215),'111e20',.003)
box((-.494,-.602,1.279),(.322,.004,.191),'111e20',.002)
box((-.494,-.606,1.342),(.321,.003,.055),green,0)
print_label('Do zapłaty',(-.494,-.611,1.341),.033)
print_label('12,99 zł',(-.494,-.609,1.263),.072,'fcf6ed')
print_label('Dziękujemy!',(-.494,-.61,1.208),.019,white)
box((-.436,-.918,1.02),(.156,.152,.105),black,.018)
box((-.436,-.936,1.097),(.159,.066,.235),trim,.016).rotation_euler.x=-.46
box((-.436,-.994,1.148),(.13,.009,.098),'60918a').rotation_euler.x=-.46
for i in range(3):
    for j in range(4):
        color=steel if j<3 else ['bb3331','d9ae44','4aa64a'][i]
        box((-.484+j*.032,-.984+i*.014,1.07-i*.026),(.024,.014,.019),color,.003)
box((-1.317,-.628,1.037),(.242,.204,.132),trim,.014)
box((-1.317,-.714,1.104),(.18,.014,.002),black,0)
box((-1.317,-.73,1.138),(.11,.006,.077),white,.002).rotation_euler.x=.47

# Glass-front heated roller grill, sausage links, controls and serving tongs.
box((.451,-.68,1.041),(.494,.515,.144),satin,.013)
box((.451,-.945,1.051),(.456,.015,.082),graphite,.006)
print_label('HOT DOG',(.41,-.956,1.05),.046,'ffca42')
for x in [.603,.657]:
    cyl((x,-.967,1.05),(x,-.944,1.05),.018,black)
    box((x,-.969,1.059),(.003,.002,.013),white,0)
for i in range(9):
    y=-.881+i*.049
    cyl((.238,y,1.125),(.665,y,1.125),.021,'c2cecc',16)
    if i%2==0:
        cyl((.282,y+.024,1.163),(.606,y+.024,1.163),.026,'ba5324',16)
        for x in [.282,.606]:
            oval((x,y+.024,1.163),(.019,.026,.026),'b54d20',12)
for x in [.209,.693]:
    box((x,-.676,1.223),(.009,.504,.251),glass_panel,.002)
    box((x,-.926,1.223),(.016,.016,.251),satin,.003)
box((.451,-.925,1.223),(.488,.007,.251),glass_panel,0)
box((.451,-.672,1.353),(.513,.541,.026),graphite)
box((.451,-.899,1.333),(.438,.021,.009),'fff3da',0)
for j in range(3):
    x=.454+j*.096
    turned(x,-.604,1.367,[(0,.036),(.012,.041),(.159,.041),(.18,.022),(.19,.019)],
           ['b12516','ebb325','e8d8ae'][j])
    turned(x,-.604,1.367,[(.186,.023),(.206,.023),(.21,.013),(.25,.004),(.25,0)],ivory)
    turned(x,-.604,1.367,[(.049,.042),(.119,.042)],green)
    brand(x,-.648,1.452,.022)

# Red fascia and standing promotional card from the cafe checkout reference.
box((.451,-.951,1.344),(.506,.017,.06),'b92914',.003)
shop_print('oven',.451,-.961,1.344,.498,.054)
box((-1.534,-.633,1.113),(.18,.014,.278),green,.004)
box((-1.534,-.637,.98),(.19,.132,.014),graphite,.003)
shop_print('shop',-1.534,-.641,1.118,.17,.252)
# Banded paper trays and fanned napkins next to the till.
box((-1.179,-.818,1.015),(.194,.105,.093),green,.004)
for j in range(9):
    box((-1.179,-.856+.009*j,1.093),(.164,.006,.136+.006*cos(j)),ivory,.001).rotation_euler.x=.024*(j-4)
brand(-1.179,-.873,1.02,.049)

# Oak coffee island with inset cup dispensers, service hatch and removable tray.
box((1.192,-.764,.46),(.918,.884,.914),oak,.018)
box((1.192,-1.207,.065),(.895,.019,.119),graphite)
for x in [.973,1.415]:
    box((x,-1.213,.429),(.434,.017,.599),oak,.004)
    box((x,-1.231,.686),(.128,.013,.012),satin,.003)
box((1.192,-.798,.915),(.937,.951,.047),graphite,.008)
box((1.192,-.636,1.04),(.907,.601,.222),satin,.017)
for x in [.95,1.19,1.43]:
    for y,r,color in [(-.947,.087,steel),(-.958,.075,black),(-.974,.058,white),(-1.021,.051,green)]:
        cyl((x,y+.012,1.047),(x,y,1.047),r,color,24)
    tube([(x,y,1.047) for y in [-1.019,-1.116,-1.122]],[.05,.037,.036],green,24)
    cyl((x,-1.122,1.047),(x,-1.126,1.047),.035,ivory)
    for j in range(4):
        cyl((x,-.972-.013*j,1.047),(x,-.977-.013*j,1.047),.054-.001*j,green)
box((1.193,-.578,1.418),(.612,.457,.526),graphite,.022)
box((1.193,-.825,1.573),(.589,.078,.214),black,.011)
box((1.193,-.867,1.583),(.493,.009,.147),'111e20')
for x in [1.029,1.356]:
    box((x,-.578,1.763),(.277,.278,.154),'45372e',.019)
    box((x,-.578,1.845),(.28,.281,.02),black,.004)
    box((x,-.818,1.308),(.067,.041,.311),satin)
box((1.193,-.861,1.407),(.177,.083,.101),satin,.014)
for x in [1.167,1.22]:
    cyl((x,-.893,1.322),(x,-.893,1.37),.012,steel)
for j in range(14):
    box((1.072+j*.018,-.866,1.161),(.012,.124,.012),trim,.002)
turned(1.19,-.878,1.165,[(0,.035),(.112,.05),(.116,.05),(.116,.044),(.007,.03)],green)
turned(1.19,-.878,1.165,[(.11,.051),(.116,.051)],white)
# Suspended menu with a café cup illustration
box((.859,-.41,2.139),(.903,.066,.527),trim,.013)
shop_print('meal',.859,-.446,2.139,.874,.436,True)
box((.859,-.448,2.393),(.903,.031,.023),'82bd23')
shop_print('coffee',1.193,-.874,1.583,.478,.144,True)
shop_print('fries',-.886,-.601,1.279,.344,.186,True)
for x,name in [(.973,'shop'),(1.415,'food')]:
    box((x,-1.23,.402),(.39,.016,.509),graphite,.004)
    shop_print(name,x,-1.24,.402,.37,.484)
for x in [.52,1.206]:
    tube([(x,-.41,2.388),(x,-.41,2.46),(x,.005,2.46)],.011,black)
box((0,.006,2.47),(3.036,.051,.041),trim)
for x in [-1.47,1.47]:
    box((x,.643,2.47),(.043,1.29,.041),trim)
for x in [-1.381,-.154]:
    cyl((x,.006,2.17),(x,.006,2.475),.007,black)
    turned(x,.006,2.002,[(.002,.206),(.011,.208),(.015,.194),(.132,.058),(.147,.045),(.228,.04),(.229,0)],lime,40)
    oval((x,.006,2.019),(.082,.082,.046),'fff3da')


# Customer-facing cable guides and return panels on the display cabinets.
for x in [-1.598,-.796,-.002,.718]:
    box((x,-1.245,.483),(.024,.022,.811),satin,.003)
for y in [-.419,-.745,-1.081]:
    box((1.652,y,.49),(.008,.006,.764),'826043',0)
box((1.653,-.764,.128),(.011,.862,.031),trim,.003)
for x in [.861,1.524]:
    box((x,-1.209,.792),(.246,.013,.046),satin,.003)
for j in range(9):
    box((1.506,-.806,1.257+.016*j),(.008,.145,.007),black,.001)
for x in [-.489,-.892]:
    tube([(x,-.593,1.218),(x-.044,-.636,1.12),(x-.032,-.657,1.017),(x,-.678,.974)],.005,black,6)
for i in range(10):
    box((-1.317,-.734+.0028*i,1.156-.0055*i),(.084,.002,.0016),trim,0)

