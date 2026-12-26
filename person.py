# Body in local coordinates relative to the hip joint
root=add(None,None,'Maciej')
gym=scene=='silownia';sit=scene in ('auto','dom','szkola');hike=scene=='gory';shop=scene=='praca'
skin='d59c7b';hair='b48a50';denim='293448';shirt='274b40' if shop else 'c27c32' if hike else '293744' if gym else '505d68'
def loft(data,c,n=40,wrinkles=0):
 rows=[]
 for z,w,d,y in data:
  rows.append([(w*cos(t)+wrinkles*sin(7*t+z*38),y+d*sin(t)+wrinkles*cos(9*t-z*20),z+wrinkles*sin(4*t+z*22)) for t in angles(n)])
 return grid(rows,c,True)
loft([(-.09,.01,.01,0),(-.082,.141,.096,0),(-.026,.174,.127,.005),(.06,.172,.12,0),(.09,.154,.105,0)],denim)
loft([(-.014,.144,.1,0),(-.022,.181,.125,0),(.014,.186,.126,0),(.024,.182,.123,0),(.061,.191,.132,0),(.083,.173,.121,0),(.1,.184,.131,0),(.133,.171,.128,0),(.19,.168,.132,0),(.256,.193,.146,0),(.332,.231,.167,-.005),(.395,.246,.161,0),(.451,.252,.132,.008),(.498,.209,.098,.009),(.524,.121,.076,0),(.531,.077,.068,0)],shirt,48,.003)
tube([(.078*cos(t),.071*sin(t),.528+.005*sin(t)) for t in angles(40)+[0]],.009,shirt)
loft([(.49,.081,.075,0),(.545,.076,.067,-.01),(.603,.055,.069,-.019),(.673,.064,.071,-.023)],skin)
# Face, jaw, cheekbones and recessed eyes
face=[(.573,.012,.018,-.095),(.581,.042,.039,-.079),(.607,.067,.071,-.049),(.652,.076,.094,-.029),(.686,.078,.099,-.022),(.735,.079,.102,-.019),(.773,.072,.089,-.014),(.802,.045,.058,-.014),(.811,.003,.003,-.014)]
def facepoint(t,z):
 w,d,y=[curve([(r[0],r[i]) for r in face],z) for i in [1,2,3]]
 x=w*sin(t);y-=d*cos(t)
 if cos(t)>0:
  def bump(a,h,rx,rz):return exp(-((abs(x)-a)/rx)**2-((z-h)/rz)**2)
  y+=.008*bump(.031,.681,.019,.012)-.006*bump(.031,.7,.026,.008)-.008*bump(.043,.654,.024,.021)-.004*bump(0,.588,.019,.011)-.006*bump(0,.617,.032,.018)
  y-=.017*bump(0,.662,.010,.030)+.012*bump(0,.649,.013,.009)+.012*bump(.011,.643,.009,.006)
  y-=.003*bump(.02,.622,.016,.009)
 return (x,y,z)
grid([[facepoint(t,.573+.238*u) for t in angles(72)] for u in steps(60)],skin,True)

for k in [-1,1]:
 oval((k*.011,-.132,.643),(.008,.009,.006),skin)
 oval((k*.009,-.14,.64),(.003,.002,.0013),'663b30',12)
 oval((k*.078,-.015,.66),(.012,.019,.033),skin)
 oval((k*.085,-.021,.661),(.006,.011,.021),'a76651')
 def eye(u,v):
  x=.016+.031*u
  z=.678+.002*u+.0048*sin(pi*u)**.8*v
  return V((k*x,-.123+.014*u**2-.003*sin(pi*u)*(1-v*v),z))
 grid([[eye(u,v*2-1) for u in steps(24)] for v in steps(10)],'e4d7c8')
 for radius,col,off in [(.0046,'34454a',.0003),(.0038,'547688',.00055),(.0024,'171819',.0008)]:
  grid([[eye(.5+r*radius*cos(t)/.031,r*radius*sin(t)/.0048)-V((0,off,0)) for t in angles(24)] for r in steps(5)],col,True)
 oval(eye(.45,.36)-V((0,.001,0)),(.0008,.0006,.0008),white,10)
 for h in [-1,1]:
  grid([[eye(u,h)+V((0,.009*v,h*.007*v)) for u in steps(20)] for v in steps(4)],skin)
  tube([eye(u,h) for u in steps(20)],.00085,'774737' if h>0 else 'be8364')
 tube([(k*(.013+.043*u),-.121+.026*u**2,.695+.005*sin(pi*u)) for u in steps(12)],[.0007+.003*sin(pi*t)**.5 for t in steps(12)],'87613f')
for dz,c,r in [(.003,'9c5948',.003),(-.002,'b76e5d',.0035),(0,'673831',.001)]:
 tube([(.047*(t-.5),-.13+.004*(2*t-1)**2,.615+dz+.003*(2*t-1)**2+.001*t) for t in steps(16)],[.0004+r*sin(pi*t) for t in steps(16)],c)
def scalp(t,u):
 z=.675+.049*cos(t)+.004*sin(3*t)+.006*sin(7*t)
 a=acos((z-.695)/.135)*(1-u)
 return V((.085*sin(t)*sin(a)+.022*u,-.015-.116*cos(t)*sin(a)-.019*sin(pi*u),.695+.129*cos(a)+.012*sin(pi*u)))
grid([[scalp(t,u) for t in angles(56)] for u in steps(18)],hair,True)
for i in range(390):
 t=random.random()*tau;u=random.random()*.74
 tube([scalp(t+v*.65,u+v*.25)+V((.002,-.004*cos(t),.006*sin(v*pi))) for v in steps(6)],[.0003,.002,.003,.003,.002,.001,.0002],random.choice([hair,'e3bd78','cc9f61','f2d394']),5)
for k in [-1,1]:
 x=k*.104
 knee=V((x*1.17,-.41,-.037)) if sit else V((x*1.29,-.036,-.461))
 foot=knee+V((.013*k,-.045 if car else .014,-.407))
 if car:foot=V((x*1.14,-.692,-.224))
 if gym:knee=V((k*.236,.026,-.426));foot=V((k*.319,.503,-.483))
 hip=V((x*.78,0,0))
 tube([hip.lerp(knee,u) for u in steps(10)],[.099,.103,.105,.1,.095,.089,.084,.08,.075,.074,.071],denim,24)
 oval(knee,(.071,.074,.073),denim)
 tube([knee.lerp(foot,u) for u in steps(12)],[.069,.069,.073,.075,.073,.068,.064,.061,.057,.056,.06,.053,.054],denim,24)
 start=len(s.objects)
 for y,z,w,d,h,c in [(-.054,-.057,.068,.149,.023,white),(-.052,-.038,.066,.147,.023,black),(-.052,-.017,.064,.144,.045,'555253'),(.003,.008,.063,.084,.062,'555253')]:
  oval(foot+V((0,y,z)),(w,d,h),c)
 for j in range(5):tube([foot+V((a,-.06-.015*j,.048-.006*j)) for a in [-.036,0,.036]],.003,white)
 if gym:
  for shoe in list(s.objects)[start:]:
   for vertex in shoe.data.vertices:vertex.co=foot+Matrix.Rotation(pi/2,3,'X')@(vertex.co-foot)
 shoulder=V((.222*k,0,.436));elbow=V((.284*k,-.057,.145));hand=V((.235*k,-.16,-.104))
 if sit or shop:elbow=V((.291*k,-.126,.165));hand=V(((.152 if not car else .161)*k,-.43 if not car else -.388,.255 if not car else .331))
 if shop:hand=V((.141*k,-.438,.085))
 if gym:elbow=V((.359*k,-.239,.403));hand=V((.316*k,-.518,.432))
 if scene=='nieznana':elbow=V((.297*k,-.064,.185));hand=V((.526*k,-.146,.322))
 if hike:elbow=V((.285*k,-.055,.16));hand=V((.17*k,-.24,.059))
 tube([shoulder.lerp(elbow,t) for t in steps(10)],[.078,.088,.086,.079,.077,.078,.075,.069,.059,.052,.048],skin,24)
 oval(elbow,(.049,.049,.051),skin)
 tube([elbow.lerp(hand,t) for t in steps(10)],[.048,.055,.061,.059,.055,.05,.045,.039,.034,.031,.031],skin,24)
 tube([shoulder.lerp(elbow,t) for t in [-.239,-.203,-.121,0,.10,.19,.26,.29,.298]],[.022,.063,.084,.096,.095,.092,.091,.092,.078],shirt,28)
 # Raised sleeve seam and a slight crease just above it
 for t,r in [(.264,.093),(.29,.094)]:
  axis=(elbow-shoulder).normalized();u=axis.orthogonal().normalized()
  tube([shoulder.lerp(elbow,t)+r*(u*cos(a)+axis.cross(u)*sin(a)) for a in angles(32)+[0]],.0018,shirt,6)
 v=(hand-elbow).normalized();w=v.cross(V((1,0,0))).normalized()
 tube([hand+v*t for t in [0,.023,.052,.075]],[.03,.036,.034,.023],skin,16)
 for j in range(4):
  a=hand+v*.056+w*(j-1.5)*.016
  tube([a,a+v*.036,a+v*(.059-.006*abs(j-1))+V((-.016*k,0,0)),a+v*.058+V((-.03*k,0,0))],[.01,.009,.008,.004],skin,9)
 tube([hand,hand+w*.041+v*.031,hand+w*.045+v*.066],[.02,.014,.008],skin)
 if hike:
  tube([(k*.135,.157,.13),(k*.143,.097,.482),(k*.138,0,.527),(k*.131,-.124,.423),(k*.151,-.122,.284),(k*.168,.092,.091)],.024,black)
if shop:
 box((.124,-.153,.387),(.097,.014,.047),'f7f1df')
 text('Maciej',(.124,-.162,.387),.024,'175440')
if hike:box((0,.176,.28),(.36,.206,.53),'823e29',.096)
root.location=(.009,.37,.517) if car else (0,-.416,.584) if gym else (0,.213,.535) if sit else (0,.07,.948)
root.rotation_euler=(-pi/2 if gym else 0,0,pi/2 if car else 0)
s.frame_start=1;s.frame_end=97
for f in [1,25,49,73,97]:
 root.scale.z=1+.006*sin(tau*(f-1)/96)
 root.keyframe_insert(data_path='scale',frame=f)
s.frame_set(1)
