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
  box((.933,1.208,1.531),(.858,.05,1.123),black)
  box((.933,1.179,1.531),(.804,.014,1.067),white)
  oval((.933,1.164,1.648),(.319,.012,.319),'b84e2a')
  for i in range(8):box((.933,1.145,1.123+i*.044),(.664,.01,.017),'24403f')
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
if store:run('groceries')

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
 n=158;vs=[];faces=[]
 for i in range(n+1):
  for j in range(n+1):
   x=3.88*(i/n-.5);y=2.86*(j/n-.5);vs.append((x,y,height(x,y)))
   if i*j:
    a=i*(n+1)+j;faces.extend([(a-n-2,a-1,a),(a-n-2,a,a-n-1)])
 a=mesh(vs,faces,'656355',True)
 for c in ['807566','dddcd6','565943','a39d92']:a.data.materials.append(mat(c))
 for p in a.data.polygons:
  z=p.center.z;p.material_index=(2 if z>.75+rng(-.1,.1) and p.normal.z>.38 else 3 if z<.18 else 1 if p.normal.z>.65 else 0) if mountain else 2
 for edge in [vs[:n+1],vs[-n-1:],vs[::n+1],vs[n::n+1]]:grid([edge,[(x,y,-.089) for x,y,z in edge]],'504b44')
 box((0,0,-.091),(3.88,2.86,.008),trim)
 if mountain:
  for k in [-1,1]:
   cyl((.191*k,-.183,.99),(.432*k,-.504,.011),.009,steel)
   cyl((.187*k,-.162,1.076),(.207*k,-.212,.912),.019,black)


def wall_clock(x,y,z,r):
 cyl((x,y,z),(x,y-.035,z),r,black,48)
 cyl((x,y-.035,z),(x,y-.039,z),r*.92,white,48)
 for a in angles(12):
  tube([(x+sin(a)*d*r,y-.041,z+cos(a)*d*r) for d in [.73,.86]],.003,trim)
 for dx,dz in [(.49,.29),(-.54,.48)]:tube([(x,y-.044,z),(x+dx*r,y-.044,z+dz*r)],.005,black)

if home:
 # Slatted oak wall, upholstered bed, bedding and woven floor rug
 box((.98,1.283,1.23),(1.49,.044,2.46),trim)
 for i in range(24):box((.272+i*.062,1.248,1.23),(.042,.046,2.46),pick(['bd9065','af8156','b58861']))
 box((1.26,.156,.174),(.88,1.96,.31),'323638',.052)
 box((1.26,1.084,.52),(.885,.098,.95),'424647',.047)
 def bedding(y,z,w,d,h,c,power,tilt=0):
  def rounded(a):return copysign(abs(a)**power,a)
  def point(t,u):
   x=rounded(cos(t))*rounded(sin(u))
   v=rounded(sin(t))*rounded(sin(u))
   ripple=.005*sin(x*17+v*3)*cos(v*9+x)*sin(u)
   return (1.26+w*x,y+d*v,z-h*rounded(cos(u))+tilt*v+ripple)
  grid([[point(t,pi*u) for t in angles(64)] for u in steps(28)],c,True)
 bedding(.119,.393,.428,.913,.093,'e2ddce',.16)
 bedding(.74,.563,.347,.216,.088,'f6f0df',.49,.045)
 bedding(-.154,.497,.447,.682,.076,'526360',.19)
 bedding(-.521,.575,.452,.191,.026,'b66b3c',.16)
 for i in range(4):
  tube([(1.26+x,-.657+i*.018,.601+.002*cos(x*18)) for x in [u*.77-.385 for u in steps(32)]],.003,'e8bc83',6)
 box((-.18,-.21,.009),(1.94,1.97,.016),'3a4045')
 for i in range(2):
  for k in [-1,1]:
   box((-.18+k*(.925-i*.033),-.21,.018),(.009,1.91,.002),'acaa9d',0)
   box((-.18,-.21+k*(.95-i*.033),.018),(1.86,.009,.002),'acaa9d',0)
 # Desktop tower with ring fans
 box((-.997,-.45,.31),(.292,.51,.592),black,.018)
 for z in [.186,.44]:
  cyl((-.997,-.713,z),(-.997,-.719,z),.107,trim)
  for r in [.087,.097]:tube([(-.997+r*cos(t),-.722,z+r*sin(t)) for t in angles(36)+[0]],.004,'54b6bd')
 for k in [-1,1]:
  box((k*.216,.521,.948),(.067,.114,.713),black,.033).rotation_euler.x=-.12
  box((k*.297,.21,.671),(.074,.329,.046),black,.021)
  cyl((k*.297,.24,.43),(k*.297,.24,.663),.016,steel)
 box((0,.565,1.211),(.433,.117,.257),trim,.052)
 box((0,.492,1.194),(.303,.072,.126),'444949',.034)
 for j in range(4):box((-.416,-.624,1.136+j*.012),(.38,.014,.006),'485058')
 wall_clock(-1.405,1.295,2.218,.146)

if school:
 wall_clock(1.554,1.211,2.303,.129)
 for i in range(11):
  box((0,1.165,1.008+i*.105),(2.81,.002,.0017),'537166',0)
 for i in range(26):box((-1.3125+.105*i,1.165,1.56),(.0017,.002,1.288),'537166',0)
 for i in range(4):cyl((-.94+.116*i,1.104,.936),(-.854+.116*i,1.104,.936),.009,[white,'dba7a0','eec97b','86bbb9'][i])
 box((.86,1.099,.954),(.184,.072,.056),'baa075')
 text('x = -b / 2a',(-.742,1.155,1.547),.108,'e6d697')
 for i in range(13):box((-1.563,-.72+i*.118,.397),(.089,.089,.581),white,.021)
 for k in [-1,1]:
  x=k*1.216
  box((x,.602,.736),(.834,.534,.043),'cca87a')
  for dx in [-.338,.338]:
   for y in [.399,.805]:cyl((x+dx,y,.012),(x+dx,y,.721),.021,'30544c')
  box((x,.64,.771),(.294,.195,.026),colors[1+k])

if gym:
 for z in [.064,.879,2.426]:box((-1.69,0,z),(.081,2.734,.076),black)
 for y in [-1.33,-.45,.45,1.33]:box((-1.69,y,1.248),(.082,.066,2.413),black)
 box((-1.69,0,.444),(.08,2.723,.837),'b6aea2')
 for i in range(19):box((-1.589,-1.093+i*.12,.476),(.119,.095,.624),white,.018)
 wall_clock(1.38,1.269,1.921,.191)
 for k in [-1,1]:
  for j in range(3):
   z=.039+j*.066
   cyl((k*1.202,-.557,z-.032),(k*1.202,-.557,z+.032),.205,black,44)
   cyl((k*1.202,-.557,z+.032),(k*1.202,-.557,z+.034),.054,steel)
   cyl((k*1.202,-.557,z+.034),(k*1.202,-.557,z+.035),.029,trim)
  for r in [.083,.136,.18]:
   tube([(1.202*k+r*cos(t),-.557+r*sin(t),.206) for t in angles(40)+[0]],.004,trim)
  for j in range(8):
   x=(j-3.5)*.353
   for z in [.313,.841]:
    tube([(x+k*.147,1.041+.069*cos(t),z+.112+.069*sin(t)) for t in angles(16)+[0]],.003,'666a6c')
if scene in ('gory','nieznana'):
 snow='edece6'
 run('alpine')
 x=.983 if mountain else .986
 y=-.309 if mountain else .308
 cyl((x,y,0),(x,y,1.499 if mountain else 2.071),.044,'705038',12)
 for i,k in enumerate([-1,1] if mountain else [-1,1,-1]):
  z=(1.143 if mountain else 1.386)+i*.238
  for dx in [-.021,.021]:cyl((x+dx,y-.085,z+.056),(x+dx,y-.091,z+.056),.007,steel,8)
  c=['2675ad','d99b12','ad2828'][i]
  box((x+.073*k,y-.062,z),(.738,.044,.168),snow)
  mesh([(x+k*.442,y-.086,z-.084),(x+k*.554,y-.086,z),(x+k*.442,y-.086,z+.084)],[(0,1,2)],c)
  text((['Hala Gąsienicowa','Kuźnice'][i] if mountain else ['???','?','???'][i]),(x+.07*k,y-.089,z),.071 if mountain else .11,black)
 for j in range(3):cyl((x,y,.729+j*.034),(x,y,.764+j*.034),.045,white if j!=1 else 'a32924',12)
 for i in range(44):
  x=pick([-1,1])*rng(.65,1.78);y=rng(-1.26,.04)
  oval((x,y,height(x,y)),(rng(.067,.234),rng(.08,.226),rng(.022,.082)),snow,10)

if home or school or gym:run('interiors')
