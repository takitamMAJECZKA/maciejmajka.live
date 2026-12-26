rng=random.uniform
pick=random.choice
home=scene=='dom';school=scene=='szkola';gym=scene=='silownia';store=scene=='praca'
colors=['903529','cf9d57','284e57','c5b796','243453','626657']
def plant(x,y,h):
 cyl((x,y,.01),(x,y,.31),.157,'a25338')
 cyl((x,y,.27),(x,y,.32),.172,'a25338')
 cyl((x,y,.317),(x,y,.322),.147,'362922')
 for a in angles(24):
  d=rng(.14,.46);z=rng(.45,h)
  def point(t,u):
   r=t*d
   return (x+cos(a)*r-sin(a)*u,y+sin(a)*r+cos(a)*u,.32+(z-.32)*sin(t*2.15)-abs(u)*.6)
  tube([point(t,0) for t in (0,.15,.3,.45)],.004,'416039',6)
  grid([[point(t,w*.049*sin((t-.3)*pi/.7)) for w in (-1,0,1)] for t in [.3+.7*u for u in steps(9)]],pick(['355238','4d6745','5f7632']))
def mug(x,y,z):
 cyl((x,y,z),(x,y,z+.103),.041,'cbbaa1')
 cyl((x,y,z+.103),(x,y,z+.104),.037,'392017')
 tube([(x+.046+.029*cos(t),y,z+.054+.031*sin(t)) for t in angles(24)+[0]],.006,'cbbaa1')
def book(x,y,z):
 h=rng(.174,.266);c=pick(colors)
 box((x,y,z+h/2),(.045,.164,h),c,.002)
 box((x,y-.083,z+h*.77),(.034,.002,.006),white)
 box((x,y-.083,z+.029),(.034,.002,.003),white)
if home or school or gym or store:
 box((0,0,-.055),(3.48,2.77,.08),black)
 if gym or store:
  for i in range(6):
   for j in range(5):box(((i-2.5)*.58,(j-2)*.55,-.014),(.578,.548,.028),pick(['282928','323236']) if gym else pick(['babab3','cbc9c3']),.001)
 else:
  for i in range(19):
   u=rng(-1.17,1.14)
   for a,d in [(-1.74,u),(u,1.74)]:box(((a+d)/2,(i-9)*.145,-.013),(d-a-.001,.144,.026),pick(['aa815d','ae8463','bf9773','bc9572']),.001)
 box((0,1.348,1.22),(3.48,.078,2.51),'424548' if gym else 'e1dbcd')
 box((0,1.29,.046),(3.47,.05,.092),trim if gym else white)
if home or school:
 for y in [-1.12,1.076]:box((-1.696,y,1.21),(.086,.524,2.49),'e3ded2')
 for z,h in [(.369,.75),(2.365,.218)]:box((-1.696,0,z),(.086,1.748,h),'e3ded2')
 for y in [-.861,0,.861]:box((-1.69,y,1.5),(.061,.046,1.51),white)
 for z in [.773,1.867,2.24]:box((-1.69,0,z),(.062,1.75,.045),white)
 box((-1.643,0,.751),(.224,1.79,.042),white)
 for x in [-.699,.699]:
  for y in [-.69,-.169]:cyl((x,y,0),(x,y,.721),.021,trim)
  tube([(x,-.71,.03),(x,-.14,.03)],.022,trim)
 box((0,-.43,.731),(1.6,.716,.041),wood if home else 'cca87a',.017)
 box((0,.24,.425),(.46,.456,.067),trim,.033)
 box((0,.461,.727),(.452,.068,.546),trim,.033).rotation_euler.x=-.121
 cyl((0,.24,.056),(0,.24,.412),.041,steel)
 for a in angles(5):
  x=.285*cos(a);y=.24+.285*sin(a)
  tube([(0,.24,.103),(x,y,.05)],.021,black)
  cyl((x-.017,y,.034),(x+.017,y,.034),.034,black)
 if home:
  box((-.407,-.596,.769),(.34,.225,.028),trim)
  cyl((-.41,-.596,.77),(-.41,-.596,1.175),.025,steel)
  box((-.41,-.597,1.13),(.657,.038,.402),black,.014)
  box((-.41,-.575,1.13),(.628,.008,.377),'304354')
  for i in range(14):box((-.32+rng(-.04,.04),-.57,.98+i*.023),(rng(.12,.33),.003,.005),pick(colors))
  box((0,-.276,.766),(.469,.17,.019),black)
  for i in range(14):
   for j in range(5):box(((i-6.5)*.032,-.34+.032*j,.783),(.029,.029,.015),trim if j else 'b2bab7',.003)
  oval((.326,-.27,.77),(.039,.065,.025),black)
  mug(.574,-.32,.752);plant(-1.196,.715,1.36)
  for z in [1.32,1.761]:
   box((-.438,1.16,z),(1.712,.289,.036),wood)
   for i in range(19):book(-1.201+i*.048,1.139,z+.019)
  box((.933,1.274,1.531),(.858,.05,1.123),black)
  box((.933,1.245,1.531),(.804,.014,1.067),white)
  oval((.933,1.23,1.648),(.319,.012,.319),'b84e2a')
  for i in range(8):box((.933,1.211,1.123+i*.044),(.664,.01,.017),'24403f')
 else:
  box((0,1.244,1.56),(2.944,.095,1.411),wood)
  box((0,1.188,1.56),(2.872,.037,1.338),'284b42')
  box((0,1.137,.907),(2.875,.116,.032),steel)
  text('f(x) = ax² + bx + c',(-.625,1.16,1.955),.162,white)
  text('y = sin x',(.839,1.16,1.472),.121,white)
  tube([(.84+.473*t,1.156,1.898+.193*sin(t*pi)) for t in [2*u-1 for u in steps(40)]],.006,white)
  for a,d in [((.253,1.16,1.895),(1.36,1.16,1.895)),((.84,1.16,1.593),(.84,1.16,2.197))]:tube([a,d],.004,white)
  for k in [-1,1]:
   box((k*.114,-.322,.76),(.224,.304,.016),white)
   for i in range(16):box((k*.114,-.447+i*.016,.769),(.194,.001,.001),'57849a',0)
  cyl((.172,-.341,.776),(.276,-.465,.776),.006,'253ea3')
  for i in range(3):box((-.511,-.508,.77+i*.038),(.245,.321,.036),colors[i])
if store:
 green='146346'
 box((0,1.218,1.189),(3.431,.142,2.361),green)
 text('Żabka',(0,1.102,2.141),.349,white)
 for i in range(4):
  z=.22+i*.447
  box((0,.962,z),(3.334,.408,.043),white)
  for j in range(18):
   x=(j-8.5)*.179;c=colors[(j//3+i)%6]
   box((x,.751,z),(.08,.013,.034),'e8bb5e')
   if i%2:
    cyl((x,.913,z+.025),(x,.913,z+.262),.059,c,16)
    cyl((x,.913,z+.256),(x,.913,z+.336),.024,c,16)
    cyl((x,.913,z+.321),(x,.913,z+.352),.026,white,16)
    cyl((x,.913,z+.095),(x,.913,z+.193),.06,white,16)
   else:
    box((x,.911,z+.156),(.141,.176,.266),c)
    box((x,.816,z+.197),(.114,.007,.061),white)
    box((x,.813,z+.112),(.079,.007,.009),white)
 box((0,-.673,.471),(3.165,.655,.942),green,.031)
 box((0,-.673,.953),(3.226,.703,.069),trim,.03)
 text('Żabka',(-.76,-1.007,.519),.283,white)
 box((.699,-.62,1.006),(.272,.221,.038),black)
 cyl((.699,-.62,1.01),(.699,-.62,1.256),.038,steel)
 box((.699,-.62,1.295),(.416,.064,.276),trim,.016)
 box((.699,-.654,1.295),(.359,.009,.214),'203237')
 text('12,99 zł',(.699,-.662,1.293),.067,'b2d8ab')
 for i in range(3):box((-.85+i*.178,-.672,1.101),(.133,.151,.221),colors[i])
if gym:
 for k in [-1,1]:
  x=k*.58
  box((x,.288,.93),(.075,.075,1.86),black)
  box((x,.206,.042),(.102,1.356,.084),trim)
  for j in range(15):cyl((x,.244,.543+.085*j),(x,.253,.543+.085*j),.014,steel,12)
  box((x,.224,1.16),(.079,.141,.04),steel)
  for j in range(3):
   a=k*(.698+j*.065)
   cyl((a,.016,1.135),(a+k*.059,.016,1.135),.229,black,44)
   for r in [.169,.209]:tube([(a+k*.061,.016+r*cos(t),1.135+r*sin(t)) for t in angles(40)+[0]],.004,trim)
  for y in [-.67,.205]:
   box((0,y,.218),(.083,.088,.434),black)
   box((0,y,.029),(.64,.096,.058),trim)
 box((0,-.232,.428),(.354,1.478,.094),'422822',.041)
 cyl((-1.114,.016,1.135),(1.114,.016,1.135),.018,steel)
 for z in [.313,.841]:
  box((0,1.045,z),(2.958,.347,.042),black)
  for i in range(8):
   x=(i-3.5)*.353
   cyl((x-.15,1.041,z+.112),(x+.15,1.041,z+.112),.019,steel)
   for k in [-1,1]:cyl((x+k*.073,1.041,z+.112),(x+k*.146,1.041,z+.112),.096,trim,8)
 text('STRENGTH',(0,1.284,1.899),.284,white)
if scene in ['gory','nieznana']:
 mountain=scene=='gory'
 def height(x,y):
  a=fractal(V((x*1.6,y*1.6,1)),.9,2,5)
  return max(0,y+.031)*(.9+.42*sin(x*3.1)+.43*a)+a*.125*min(1,x*x+y*y) if mountain else -.009
 n=136;vs=[];faces=[]
 for i in range(n+1):
  for j in range(n+1):
   x=3.88*(i/n-.5);y=2.86*(j/n-.5);vs.append((x,y,height(x,y)))
   if i*j:
    a=i*(n+1)+j;faces.extend([(a-n-2,a-1,a),(a-n-2,a,a-n-1)])
 a=mesh(vs,faces,'656355',False)
 for c in ['807566','dddcd6','565943','a39d92']:a.data.materials.append(mat(c))
 for p in a.data.polygons:
  z=p.center.z;p.material_index=(2 if z>.99+rng(-.1,.1) and p.normal.z>.6 else 3 if z<.18 else 1 if p.normal.z>.65 else 0) if mountain else 0
 for edge in [vs[:n+1],vs[-n-1:],vs[::n+1],vs[n::n+1]]:grid([edge,[(x,y,-.089) for x,y,z in edge]],'504b44')
 box((0,0,-.091),(3.88,2.86,.008),trim)
 if mountain:
  for i in range(96):
   x=rng(-1.81,1.81);y=rng(-1.31,.23);r=rng(.026,.145)
   if abs(x)>.39:oval((x,y,height(x,y)),(r,r*.83,r*.65),pick(['625f56','767065','494943']),8)
  for k in [-1,1]:
   cyl((.167*k,-.222,.989),(.432*k,-.504,.011),.009,steel)
   cyl((.162*k,-.202,1.064),(.2*k,-.251,.907),.019,black)
 else:
  cyl((.986,.308,0),(.986,.308,2.067),.036,steel)
  for i,k in enumerate([-1,1,-1]):
   z=1.386+i*.238
   box((.986+.213*k,.26,z),(.88,.054,.2),wood)
   text('?' if i==1 else '???',(.986+.213*k,.225,z),.141,white)
  plant(-1.131,.686,1.375)
