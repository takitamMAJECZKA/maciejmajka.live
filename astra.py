silver='afbeca';glass='354850';rim='e2ded6';red='a40a11'
mat("87939e",.68,.145);mat(silver,.63,.185);mat(glass,.32,.085,.54);mat('202731',.42,.18);mat('ff9917',.38,.22);mat(rim,.78,.26);mat(red,.32,.16)
import sys
if os.getcwd() not in sys.path:sys.path.insert(0,os.getcwd())
from fit_astra import fit
rear_handle,front_handle,drop,pillar,quarter,mirror,mirror_z,waist=fit()
axles=(-1.398,1.216)
def width(x):
 return curve([(-2.123,.51),(-2.09,.695),(-1.99,.804),(-1.72,.863),(-1.32,.875),(0,.869),(1.32,.875),(1.7,.842),(1.94,.76),(2.07,.62),(2.123,.42)],x)
def belt(x):return waist*min(1,max(0,(2.123-abs(x))/.36))+curve([(-2.123,.948),(-1.87,.99),(-1.45,.978),(.85,.902),(1.6,.833),(2.123,.72)],x)
def side(x,z):
 return width(x)+curve([(.14,-.084),(.28,-.037),(.55,-.005),(.78,0),(.91,-.007),(.97,-.022),(1,-.068)],z/belt(x))
def floor(x):
 t=min(abs(x-a) for a in axles)
 return .16 if t>.36001 else .314+sqrt(max(0,.36**2-t*t))
xs=sorted(set([-2.123+4.246*t for t in steps(162)]+[a+.36*cos(t) for a in axles for t in angles(48)]+[a+k*.361 for a in axles for k in (-1,1)]))
xs=sorted(set(round(x,6) for x in xs))
def roof(x):return curve([(-2.02,.985),(-1.79,1.234),(-1.58,1.396),(-1.38,1.439),(-.65,1.467),(-.12,1.446),(.205,1.377),(.52,1.226),(.96,.96),(1.055,.905)],x)
def cab(x,t,k):
 z=mix(belt(x),roof(x),t)
 return V((x,k*(width(x)-.068-.27*(z-belt(x))-.045*t**6),z))
def shaped(x,t,k):
 if x< -1.521 or x>.891:
  if x<0:x+=max(0,(x+2.02)/.5)*((quarter+1.52)*(1-t)**3+.115*t**7)
  else:x-=max(0,(1.055-x)/.165)*.168*t
  return cab(x,t,k)
 if x<pillar-.041:
  x+=max(0,(pillar-.041-x)/(1.52+pillar-.041))**5*((quarter+1.52)*(1-t)**3+.115*t**7)
 if x>pillar+.037:
  x-=max(0,(x-pillar-.037)/(.89-pillar-.037))**5*.168*t
 return cab(x,t,k)
def crown(x,t):
 h=roof(x)-belt(x)
 return V((x,t*cab(x,1,1).y,roof(x)+min(.034,h*.6)*(1-t**4)))
for k in [-1,1]:
 grid([[(x,k*side(x,z),z) for u in [0,.08,.23,.44,.6,.74,.84,.9,.95,.98,1] for z in [mix(floor(x),belt(x),u)]] for x in xs],silver)
 for a in axles:
  arch=[(a+.361,.16)]+[(a+.36*cos(t*pi),.314+.36*sin(t*pi)) for t in steps(48)]+[(a-.361,.16)]
  grid([[(x,k*y,z) for y in [.595,side(x,z)]] for x,z in arch],black)
  grid([[(X,k*(side(X,Z)+dy),Z) for dr,dy in [(0,.001),(.012,.025),(.055,.021),(.079,.001)] for X,Z in [(x+dr*(x-a)/.36,z+dr*max(0,z-.314)/.36)]] for x,z in arch],silver)
 for lo,hi in [(-2.02,-1.52),(pillar-.041,pillar+.037),(.89,1.055)]:
  grid([[shaped(mix(lo,hi,u),t,k) if lo< -1 or lo>.5 else cab(mix(lo,hi,u),t,k) for t in steps(14)] for u in steps(24)],black if lo==pillar-.041 else silver)
 def window(left,right,top,bottom,c):
  rows=[]
  for u in steps(48):
   x=mix(left,right,u);m=(.018*exp(-u*55)+.016*exp((u-1)*55))
   rows.append([shaped(x,mix(bottom+m,top-m,t),k)+V((0,k*(.004 if c==black else .008),0)) for t in steps(10)])
  grid(rows,c)
 for l,h in [(-1.52,pillar-.041),(pillar+.037,.89)]:
  for a,d in [(0,.05),(.913,1)]:
   grid([[shaped(mix(l,h,u),mix(a,d,t),k) for t in steps(6)] for u in steps(60)],silver)
  window(l,h,.92,.039,glass)
  for t in [.042,.919]:tube([shaped(mix(l,h,u),t,k) for u in steps(50)],.009,black)
  for x in [l,h]:tube([shaped(x,mix(.04,.92,u),k) for u in steps(16)],.009,black)
 tube([cab(-1.245,t,k)+V((0,k*.011,0)) for t in steps(10)],.012,trim)
 for fn in [lambda z:.825-.082*(z-.15)**3,lambda z:pillar+.025*(z-.16),lambda z:-.889-.76*(z-.15)]:
  pts=[]
  for t in steps(32):
   z=.164+t*(belt(fn(.96))-.164);x=fn(z)
   if z>=floor(x)-.005:pts.append((x,k*(side(x,z)+.001),z))
  tube(pts,.0026,black)
 for x in [rear_handle,front_handle]:
  z=belt(x)-drop;y=side(x,z)
  oval((x,k*y,z),(.068,.008,.032),trim)
  oval((x,k*(y+.017),z),(.094,.021,.015),silver)
 tube([(x,k*(side(x,z)+.008),z) for x in [-.99,-.94,-.46,.63,.684] for z in [.381-.038*x]],[.004,.022,.022,.021,.003],silver)
 tube([(-1.035,k*.794,.166),(.852,k*.795,.166)],.019,silver)
 oval((.912,k*.86,.816),(.032,.009,.012),rim)
 tube([(.756,k*.789,.94),(mirror,k*.954,mirror_z-.02)],[.052,.038],black)
 oval((mirror,k*.948,mirror_z),(.079,.13,.066),silver)
 oval((mirror-.057,k*.95,mirror_z+.002),(.018,.105,.049),trim)
 for x in axles:
  def wheel(y,r):return [(x+r*cos(t),k*y,.315+r*sin(t)) for t in angles(64)]
  grid([wheel(y,r) for y,r in [(.65,.19),(.642,.26),(.66,.305),(.68,.315),(.713,.315),(.716,.309),(.72,.315),(.767,.315),(.771,.309),(.775,.315),(.81,.315),(.838,.301),(.851,.257),(.848,.204),(.83,.19)]],'1c1b1a',True)
  grid([wheel(y,r) for y,r in [(.73,.184),(.849,.185),(.853,.198),(.846,.204),(.74,.204)]],rim,True)
  def hub(y,r,c):cyl((x,k*(y-.025),.315),(x,k*y,.315),r,c,48)
  hub(.793,.157,'625e59');hub(.852,.073,rim);hub(.86,.033,steel)
  for t in angles(10):
   def radial(r,w,y):return (x+r*cos(t)-w*sin(t),k*y,.315+r*sin(t)+w*cos(t))
   grid([[radial(r,w*f,y+dy) for f,dy in [(-1,-.02),(-1,-.005),(-.72,0),(0,.002),(.72,0),(1,-.005),(1,-.02)]] for r,w,y in [(.043,.026,.851),(.074,.022,.85),(.107,.013,.852),(.17,.016,.844),(.195,.019,.843)]],rim)
  for t in angles(5):cyl(radial(.051,0,.852),radial(.051,0,.856),.01,black,12)
  tube([radial(.025,0,.863) for t in angles(24)+[0]],.002,rim)
  tube([(x-.029,k*.865,.319),(x+.029,k*.865,.311)],.003,rim)
for l,h,c in [(-2.02,-1.604,glass),(-1.604,-1.57,black),(-1.57,.156,silver),(.156,.18,black),(.18,1.055,glass)]:
 grid([[crown(mix(l,h,u),2*t-1) for t in steps(32)] for u in steps(38)],c)
for l,h in [(-2.123,-2.02),(1.055,2.123)]:
 grid([[(x,(width(x)-.068)*t,belt(x)+.041*(1-t**4)*min(1,abs(x-(-2.123 if l<0 else 2.123))*12)) for t in [2*u-1 for u in steps(36)]] for x in [mix(l,h,u) for u in steps(36)]],silver)
for k in [-1,1]:
 x=2.123*k
 grid([[(x+k*.026*(1-t*t),t*side(x,z),z) for t in [2*i-1 for i in steps(28)]] for u in steps(26) for z in [mix(.16,belt(x),u)]],silver)
box((0,0,.218),(3.98,1.21,.13),black,.06)
for k in [-1,1]:
 for x in [-.16,-1.04]:
  box((x,.39*k,.679),(.17,.49,.59),trim,.046).rotation_euler.y=-.16
  oval((x-.055,.39*k,1.075),(.081,.134,.103),trim)
  for dy in [-.061,.061]:cyl((x-.052,.39*k+dy,.912),(x-.052,.39*k+dy,1.069),.008,steel)
  box((x+.19,.39*k,.412),(.51,.48,.13),trim,.06)
box((.72,0,.78),(.48,1.46,.198),black,.094)
tube([(.427+.05*sin(t),.37+.166*cos(t),.811+.155*sin(t)) for t in angles(36)+[0]],.018,black)
tube([(-1.49,0,1.407),(-1.77,0,1.759)],[.01,.003],black)

# Wrap the lenses around the front wings and rear quarters
for k in [-1,1]:
 for end in [-1,1]:
  def lens(u,t,offset):
   x,lo,hi=([curve([(0,1.653),(.55,1.96),(1,2.117)],u),curve([(0,.777),(.5,.56),(.8,.538),(1,.546)],u),.79-.09*u] if end>0 else [-1.76-.356*u,curve([(0,.912),(.62,.656),(1,.65)],u),.927+.027*sin(u*pi)])
   z=mix(lo,hi,t);return V((x+end*offset*u,k*(side(x,z)+offset),z))
  for l,h,c in ([(0,1,'202731')] if end>0 else [(0,.61,red),(.61,1,'ece7d9')]):
   grid([[lens(u,mix(l,h,t),.008) for t in steps(12)] for u in steps(40)],c)
  for t in [0,1]:tube([lens(u,t,.009) for u in steps(40)],.005,black)
  for u in ([.553,.853] if end>0 else []):
   m=lens(u,.5,.012)
   tube([lens(u+.128*cos(t),.5+.36*sin(t),.013) for t in angles(24)+[0]],.006,steel if end>0 else red)
   if end>0:
    grid([[lens(u+r*.124*cos(t),.51+r*.35*sin(t),dz) for t in angles(24)] for r,dz in [(.001,.013),(.31,.014),(.38,.022),(.72,.017),(.94,.022),(1,.016)]],steel,True)
    grid([[lens(u+r*.076*cos(t),.51+r*.229*sin(t),dz) for t in angles(32)] for r,dz in [(.001,.027),(.6,.026),(1,.022)]],'344352' if u>.7 else '87939e',True)
    oval(lens(u,.55,.028),(.011,.011,.014),'e1e9ed')
  if end>0:
   for r,c,d in [(.09,steel,.016),(.064,'ff9917',.021)]:
    grid([[lens(.284+v*r*cos(t),.68+v*r*2.35*sin(t),d) for t in angles(20)] for v in [0,.5,1]],c,True)
   tube([lens(u,.04,.016) for u in steps(34)],.005,rim)
  else:
   for t in [.67,.73,.79,.85,.91]:
    tube([lens(u,t,.012) for u in steps(24)],.002,steel)
  for t in ([.095,.135,.17] if end>0 else [.2,.28,.36,.44]):tube([lens(u,t,.012) for u in steps(32)],.002,steel if end>0 else red)
 def vent(u,t):
  x=1.928+.192*u;z=.252+.169*t+.027*(1-u)**5
  return (x+.008*u,k*(side(x,z)+.007),z)
 grid([[vent(u,t) for t in steps(8)] for u in steps(26)],black)
 for t in [.18,.38,.58,.78]:tube([vent(u,t) for u in steps(30)],.006,trim)
 cyl(vent(.41,.5),V(vent(.41,.5))+V((.012,k*.01,0)),.053,steel)
 tube([(-1.62,k*.59,1.389),(-1.578,k*.59,1.409)],.021,silver)
for end in [-1,1]:
 def fascia(y,z,off=.006):return (end*(2.123+.026*(1-(y/side(end*2.123,z))**2)+off),y,z)
 if end>0:
  for lo,hi in [(.246,.415),(.527,.708)]:
   grid([[fascia((2*u-1)*(.347+.066*t),mix(lo,hi,t)) for u in steps(30)] for t in steps(10)],black)
   for t in [.19,.4,.61,.82]:tube([fascia((2*u-1)*(.347+.066*t),mix(lo,hi,t),.012) for u in steps(30)],.008,trim)
  tube([fascia(.408*t,.655+.03*abs(t),.024) for t in [u*2-1 for u in steps(36)]],.031,rim)
 else:
  grid([[fascia(.49*q,.608+.042*q*q+.044*v,.021) for u in steps(36) for q in [2*u-1]] for v in steps(3)],rim)
  for k in [-1,1]:
   tube([fascia(k*y,z,.008) for y,z in [(.49,.65),(.407,.429),(.375,.393),(.347,.386),(0,.386)]],.004,trim)
   box((-2.133,.39*k,.284),(.016,.131,.028),red,.009)
  cyl((-2.044,.349,.161),(-2.154,.349,.161),.038,steel)
  cyl((-2.155,.349,.161),(-2.157,.349,.161),.031,black)
  tube([(-1.987,0,1.043),(-1.946,.474,1.106)],.013,black)
  box((-1.625,0,1.403),(.118,1.222,.047),silver,.021)
  box((-1.686,0,1.405),(.014,.417,.026),red)
 z=.643 if end>0 else .798
 tube([fascia(.073*cos(t),z+.073*sin(t),.052) for t in angles(48)+[0]],.009,rim)
 tube([fascia(y,z+dz,.059) for y,dz in [(-.096,.01),(.009,.01),(-.009,-.01),(.096,-.01)]],.008,rim)
 z=.472 if end>0 else .491
 box((2.161*end,0,z),(.028,.536,.119),black)
 box((2.177*end,0,z),(.007,.52,.109),white)
 box((2.182*end,-end*.242,z),(.005,.032,.106),'163495')
 text('ASTRA   H',(end*2.186,0,z),.078,black).rotation_euler.z=end*pi/2
tube([(x,side(x,z)+.003,z) for t in angles(32)+[0] for x,z in [(-1.699+.071*cos(t),.797+.071*sin(t))]],.003,trim)

for end in [-1,1]:
 for k in [-1,1]:
  grid([[(x,k*(side(x,z)+dy),z) for z,dy in [(.161,0),(.182,.011),(.215,.027),(.234,.025),(.248,0)]] for x in [end*mix(1.805 if end<0 else 1.65,2.123,t) for t in steps(40)]],silver)
  tube([(x,k*(side(x,z)+.002),z) for t in steps(28) for x,z in [(end*mix(1.71 if end>0 else 1.787,2.119,t),mix(.433,.54 if end>0 else .645,t))]],.003,trim)
  if end<0:
   tube([(x,k*(side(x,.354)+.006),.354) for x in [-1.813,-1.92,-2,-2.047,-2.086,-2.121]],.019,silver)
  else:
   a=V(vent(.414,.5));v=V((.88,.47*k,0))
   cyl(a,a+v*.011,.052,trim);cyl(a+v*.011,a+v*.013,.039,steel)

# Tyre grooves, wipers, seams, badges and moulded hatch surround
for k in [-1,1]:
 for x in axles:
  for t in angles(70):
   tube([(x+.315*cos(t+dt),k*y,.315+.315*sin(t+dt)) for dt,y in [(.025,.676),(0,.726),(.015,.786),(-.008,.819)]],.002,'0c0b0b',5)
 for x in [-1.52,-.15]:
  tube([crown(x,t)+V((0,0,.001)) for t in [k*(.903+.006*u) for u in steps(4)]],.002,silver)
 tube([crown(mix(.987,.913,t),k*(.078+.747*t))+V((0,0,.012)) for t in steps(24)],.009,black)
 tube([crown(.973,k*.542)+V((0,0,.014)),crown(.945,k*.259)+V((0,0,.022))],.006,black)
 tube([(x,k*(width(x)-.096),belt(x)+.041*(1-((width(x)-.096)/(width(x)-.068))**4)+.003) for x in [1.052+.587*t for t in steps(28)]],.002,trim)
 tube([(-2.123,k*.492,.937),(-2.126,k*.504,.661),(-2.124,k*.482,.609)],.004,black)
for t in steps(10)[1:-1]:
 tube([crown(-2.02+.416*t,.93*(2*u-1))+V((-.003,0,.003)) for u in steps(24)],.00085,'634839',5)
text('ASTRA',(-2.161,.304,.647),.047,rim).rotation_euler.z=-pi/2
text('OPEL',(-2.161,-.334,.647),.046,rim).rotation_euler.z=-pi/2
