silver='b7c1cb';glass='344651';rim='e2ded6';red='a40a11'
mat("87939e",.68,.145);mat(glass,0,.095,.56);mat('78838a',.42,.18);mat('ff9917',.38,.22);mat(rim,.78,.26);mat(red,.32,.16)
paint=mat(silver,1,.32).node_tree.nodes.get("Principled BSDF").inputs
paint["Coat Weight"].default_value=.58
paint["Coat Roughness"].default_value=.14
mat('a4b1bc',1,.13)
import sys
if os.getcwd() not in sys.path:sys.path.insert(0,os.getcwd())
from fit_astra import fit
rear_handle,front_handle,drop,pillar,quarter,mirror,mirror_z,waist=fit()
axles=(-1.398,1.216)
def width(x):
 return curve([(-2.123,.51),(-2.09,.692),(-2.02,.774),(-1.94,.823),(-1.72,.863),(-1.32,.875),(0,.869),(1.32,.875),(1.7,.842),(1.94,.76),(2.07,.62),(2.123,.42)],x)
def belt(x):return waist*min(1,max(0,(2.123-abs(x))/.36))+curve([(-2.123,.948),(-1.87,.99),(-1.45,.978),(.85,.902),(1.6,.833),(2.123,.72)],x)
def side(x,z):
 return width(x)+curve([(.14,-.094),(.23,-.053),(.34,-.032),(.51,-.021),(.73,.001),(.86,.003),(.921,-.003),(.955,-.012),(.977,-.034),(1,-.068)],z/belt(x))
def floor(x):
 t=min(abs(x-a) for a in axles)
 return .16 if t>.36001 else .314+sqrt(max(0,.36**2-t*t))
xs=sorted(set([-2.123+4.246*t for t in steps(162)]+[a+.36*cos(t) for a in axles for t in angles(48)]+[a+k*.361 for a in axles for k in (-1,1)]))
xs=sorted(set([-1.81]+[round(x,6) for x in xs if x>-1.81]))
def roof(x):return curve([(-2.02,.984),(-1.84,1.248),(-1.63,1.395),(-1.38,1.439),(-.65,1.467),(-.12,1.446),(.205,1.377),(.52,1.226),(.96,.96),(1.055,.905)],x)
def cab(x,t,k):
 z=mix(belt(x),roof(x),t)
 return V((x,k*(width(x)-.068-.235*(z-belt(x))-.051*t**5+.016*sin(pi*t)),z))
def shaped(x,t,k):
 # Keep identical coordinates along the shared jamb / window boundaries.
 if x<pillar-.041:
  weight=(x+2.02)/.5 if x< -1.52 else ((pillar-.041-x)/(1.52+pillar-.041))**4
  x+=weight*((quarter+1.52)*(1-t)**2+.136*t**7-.049*sin(pi*t))
 elif x>pillar+.037:
  weight=(1.055-x)/.165 if x>.89 else ((x-pillar-.037)/(.89-pillar-.037))**5
  x-=weight*.168*t
 return cab(x,t,k)
def crown(x,t):
 h=roof(x)-belt(x)
 return V((x-.055*max(0,(-x-1.6)/.42)*(1-t*t),t*cab(x,1,1).y,roof(x)+min(.034,h*.6)*(1-t**4)))
for k in [-1,1]:
 grid([[(x,k*side(x,z),z) for u in steps(38) for z in [mix(floor(x),belt(x),u)]] for x in xs],silver)
 for a in axles:
  arch=[(a+.361,.16)]+[(a+.36*cos(t*pi),.314+.36*sin(t*pi)) for t in steps(48)]+[(a-.361,.16)]
  grid([[(x,k*y,z) for y in [.595,side(x,z)]] for x,z in arch],black)
  grid([[(X,k*(side(X,Z)+dy),Z) for dr,dy in [(0,.001),(.006,.011),(.014,.019),(.028,.021),(.047,.017),(.063,.008),(.079,.001)] for X,Z in [(x+dr*(x-a)/.36,z+dr*max(0,z-.314)/.36)]] for x,z in arch],silver)
 for lo,hi in [(-2.02,-1.52),(pillar-.041,pillar+.037),(.89,1.055)]:
  grid([[shaped(mix(lo,hi,u),t,k) if lo< -1 or lo>.5 else cab(mix(lo,hi,u),t,k) for t in steps(14)] for u in steps(24)],silver)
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
 tube([cab(-1.197-.079*t,t,k)+V((0,k*.011,0)) for t in [.044+.868*u for u in steps(16)]],.012,trim)
 def rear_jamb(z):
  # Outside the pressed arch lip, ending at the rear quarter window.
  return curve([(.208,-.901),(.37,-.948),(.523,-.994),(.676,-1.087),
                (.828,-1.215),(.932,quarter+.042),(.986,quarter)],z)
 for fn in [lambda z:.798-.028*(z-.15)**3,lambda z:pillar+.025*(z-.16),rear_jamb]:
  pts=[]
  for t in steps(32):
   z=.208+t*(belt(fn(.96))-.208);x=fn(z)
   if z>=floor(x)-.005:pts.append((x,k*(side(x,z)+.001),z))
  tube(pts,.0026,black)
 tube([(x,k*(side(x,.208)+.002),.208) for x in [mix(-.901,.798,u) for u in steps(48)]],.002,trim)
 tube([cab(pillar,t,k)+V((0,k*.002,0)) for t in steps(24)],.0019,trim)
 for x in [rear_handle,front_handle]:
  z=belt(x)-drop;y=side(x,z)
  oval((x,k*(y+.001),z),(.049,.006,.047),'939fa9',32)
  tube([(x+d,k*(y+offset),z-.002) for d,offset in [(-.091,.002),(-.078,.011),(-.063,.017),(-.032,.023),(.045,.023),(.069,.019),(.082,.01),(.091,.001)]],[.008,.014,.015,.015,.014,.014,.013,.006],silver,18)
  cyl((x-.068,k*(y+.007),z),(x-.068,k*(y+.026),z),.007,steel,16)

 tube([(-1.035,k*.794,.166),(.852,k*.795,.166)],.019,silver)
 oval((.912,k*.86,.816),(.032,.009,.012),rim)
 # Cast mirror shell with swept lower edge and recessed rear-facing glass.
 def mirror_ring(a,depth,radius):
  def rounded(n):return copysign(abs(n)**.72,n)
  u=rounded(cos(a));v=rounded(sin(a))
  return V((mirror+depth-.021*u,k*(.944+.124*u*radius),
            mirror_z+(.064*v+.01*u-.012*u*u)*radius))
 for finish,profile in [(silver,[(.085,.002),(.083,.24),(.076,.48),(.056,.76),(.026,.935),(-.012,1),(-.048,.99),(-.057,.96)]),
                        (black,[(-.057,.96),(-.063,.95),(-.068,.904),(-.068,.851),(-.059,.827)]),
                        ('a4b1bc',[(-.059,.827),(-.064,.41),(-.065,.001)])]:
  grid([[mirror_ring(a,d,r) for a in angles(40)] for d,r in profile],finish,True)
 tube([(.741,k*.781,.951),(.697,k*.823,.941),(mirror+.012,k*.881,mirror_z-.017)],[.056,.045,.041],black)
 grid([[shaped(.89-.247*u,.05+t*.785*(1-u)**1.39,k)+V((0,.012*k,0)) for t in steps(8)] for u in steps(32)],black)
 for l,h in [(-1.52,pillar-.041),(pillar+.037,.89)]:
  tube([shaped(mix(l,h,u),.044,k)+V((0,k*.011,0)) for u in steps(48)],.009,black)
  tube([shaped(mix(l,h,u),.91,k)+V((0,k*.009,0)) for u in steps(48)],.005,trim)
 # Belt-line side moulding follows the individual door skins.
 for left,right in [(-.948,pillar-.006),(pillar+.006,.724)]:
  def rub_strip(u,t):
   x=mix(left,right,u);z=.375-.042*x+t*.027
   taper=min(1,(u if left<-.5 else 1-u)*18)
   return (x,k*(side(x,z)+.001+.017*sqrt(max(0,1-t*t))*taper),z)
  grid([[rub_strip(u,2*t-1) for t in steps(12)] for u in steps(44)],silver)
 for x in axles:
  cyl((x,k*.779,.315),(x,k*.804,.315),.164,steel,48)
  box((x-.121,k*.812,.315),(.059,.034,.145),'48413a',.014)
  def wheel(y,r):return [(x+r*cos(t),k*y,.315+r*sin(t)) for t in angles(100)]
  grid([wheel(y,r) for y,r in [(.65,.19),(.642,.26),(.66,.305),(.68,.315),(.713,.315),(.716,.309),(.72,.315),(.767,.315),(.771,.309),(.775,.315),(.81,.315),(.825,.311),(.837,.298),(.846,.282),(.85,.257),(.851,.228),(.848,.204),(.83,.19)]],'1c1b1a',True)
  grid([wheel(y,r) for y,r in [(.73,.184),(.849,.185),(.853,.198),(.846,.204),(.74,.204)]],rim,True)
  def hub(y,r,c):cyl((x,k*(y-.025),.315),(x,k*y,.315),r,c,48)
  hub(.793,.157,'625e59');hub(.852,.073,rim);hub(.86,.033,steel)
  for t in angles(5):
   def radial(r,w,y):return (x+r*cos(t)-w*sin(t),k*y,.315+r*sin(t)+w*cos(t))
   grid([[radial(r,w*f,y+dy) for f,dy in [(-1,-.02),(-1,-.005),(-.72,0),(0,.002),(.72,0),(1,-.005),(1,-.02)]] for r,w,y in [(.043,.026,.851),(.074,.036,.85),(.107,.029,.852),(.17,.033,.844),(.195,.039,.843)]],rim)
  for t in angles(5):cyl(radial(.051,0,.852),radial(.051,0,.856),.01,black,12)
  tube([radial(.025,0,.863) for t in angles(24)+[0]],.002,rim)
  tube([(x-.029,k*.865,.319),(x+.029,k*.865,.311)],.003,rim)
for l,h,c in [(-2.02,-1.604,glass),(-1.604,-1.57,black),(-1.57,.156,silver),(.156,.18,black),(.18,1.055,glass)]:
 grid([[crown(mix(l,h,u),2*t-1) for t in steps(32)] for u in steps(38)],c)
for l,h in [(1.055,2.123)]:
 grid([[(x,(width(x)-.068)*t,belt(x)+.041*(1-t**4)*min(1,abs(x-(-2.123 if l<0 else 2.123))*12)) for t in [2*u-1 for u in steps(36)]] for x in [mix(l,h,u) for u in steps(36)]],silver)
run('tailgate')
for k in [1]:
 x=2.123*k
 grid([[(x+k*.026*(1-t*t),t*side(x,z),z) for t in [2*i-1 for i in steps(28)]] for u in steps(26) for z in [mix(.16,belt(x),u)]],silver)
box((0,0,.218),(3.98,1.21,.13),black,.06)
for k in [-1,1]:
 for x in [-.16,-1.04]:
  box((x,.39*k,.679),(.17,.49,.59),'252c32',.046).rotation_euler.y=-.16
  for sign in [-1,1]:
   yy=.39*k+sign*.189
   oval((x+.08,yy,.678),(.078,.06,.281),'373f47',32)
   tube([(x+.126-.066*t,yy,.454+.455*t) for t in steps(18)],.002,'949a9f')
  for i in range(8):
   box((x+.097-.008*i,.39*k,.519+i*.049),(.034,.277,.047),trim,.012)
  oval((x-.055,.39*k,1.075),(.081,.134,.103),trim)
  for dy in [-.061,.061]:cyl((x-.052,.39*k+dy,.912),(x-.052,.39*k+dy,1.069),.008,steel)
  box((x+.19,.39*k,.412),(.51,.48,.13),trim,.06)
box((.72,0,.78),(.48,1.46,.198),black,.094)
tube([(.427+.05*sin(t),.37+.166*cos(t),.811+.155*sin(t)) for t in angles(52)+[0]],.018,black)
tube([(-1.49,0,1.468),(-1.521,0,1.54),(-1.646,0,1.813)],[.011,.006,.003],black)

# Front optics and bumper
mat('a2acb5',.84,.215)

mat('d7dddf',.82,.145)
mat('cde5ef',.1,.08,.105)
for k in [-1, 1]:

    def lens(u, t, offset):
        x, lo, hi = [curve([(0, 1.653), (0.48, 1.965), (0.75, 2.081), (1, 2.123)], u), curve([(0, 0.788), (0.5, 0.559), (0.8, 0.547), (1, 0.542)], u), 0.798 - 0.082 * u]
        z = mix(lo, hi, t)
        y = side(x, z) + offset
        y += u ** 8 * (-0.039 + 0.049 * t)
        return V((x + offset * u, k * y, z))
    for l, h, c in [(0, 1, 'a2acb5')]:
        grid([[lens(u, mix(l, h, t), 0.008) for t in steps(12)] for u in steps(40)], c)
    for j in range(1, 54):
        tube([lens(j / 54, t, 0.012) for t in steps(10)], 0.0008, 'c1c8cc', 5)
    tube([lens(1, t, 0.009) for t in steps(16)], 0.004, trim)
    for t in [0, 1]:
        tube([lens(u, t, 0.009) for u in steps(40)], 0.005, black)
    for u in [0.585, 0.846]:
        tube([lens(u + 0.128 * cos(t), 0.5 + 0.36 * sin(t), 0.013) for t in angles(24) + [0]], 0.006, steel)
        grid([[lens(u + r * 0.124 * cos(t), 0.51 + r * 0.35 * sin(t), dz) for t in angles(24)] for r, dz in [(0.001, 0.013), (0.31, 0.014), (0.38, 0.022), (0.72, 0.017), (0.94, 0.022), (1, 0.016)]], steel, True)
        grid([[lens(u + r * 0.076 * cos(t), 0.51 + r * 0.229 * sin(t), dz) for t in angles(32)] for r, dz in [(0.001, 0.027), (0.6, 0.026), (1, 0.022)]], 'a4b1bc' if u > 0.7 else 'd7dddf', True)
        for r in [0.82, 0.93, 1.04]:
            tube([lens(u + r * 0.116 * cos(t), 0.51 + r * 0.33 * sin(t), 0.024) for t in angles(44) + [0]], 0.0018, rim, 6)
        for t in angles(28):
            tube([lens(u + r * 0.115 * cos(t), 0.51 + r * 0.33 * sin(t), 0.023) for r in [0.58, 0.91]], 0.0014, steel, 5)
        oval(lens(u, 0.55, 0.028), (0.011, 0.011, 0.014), 'e1e9ed')
    for r, c, d in [(0.09, steel, 0.016), (0.064, 'ff9917', 0.021)]:
        grid([[lens(0.284 + v * r * cos(t), 0.68 + v * r * 2.35 * sin(t), d) for t in angles(20)] for v in [0, 0.5, 1]], c, True)
    tube([lens(u, 0.04, 0.016) for u in steps(34)], 0.005, rim)
    for t in [0.095, 0.135, 0.17]:
        tube([lens(u, t, 0.012) for u in steps(32)], 0.002, steel)

    grid([[lens(u,t,.031) for t in steps(16)] for u in steps(54)],'cde5ef')
    for t in [0,1]:
        grid([[lens(u,t,depth) for depth in [.008,.03]] for u in steps(54)],steel)
    for u in [0,1]:
        grid([[lens(u,t,depth) for depth in [.008,.03]] for t in steps(16)],trim)
    tube([lens(u,.978,.029) for u in steps(48)],.006,black)
    tube([lens(u,.014,.029) for u in steps(48)],.004,trim)
    tube([lens(1,t,.029) for t in steps(18)],.004,black)
    # Taper the aperture into the bumper corners, with a folded painted surround.
    def vent(u,t,depth=.009):
        x=1.992+.119*u-.115*t*(1-u)**3-.008*t
        z=.245+.132*t+.052*(1-u)**5-.027*u**6*(1-t)
        return V((x+depth*u,k*(side(x,z)+depth*.61),z))
    grid([[vent(u,t) for t in steps(12)] for u in steps(40)],'111316')
    for t in [0,1]:
        tube([vent(u,t,.014) for u in steps(40)],.007,silver)
    for u in [0,1]:
        tube([vent(u,t,.014) for t in steps(16)],.006,silver)
    for j in range(8):
        tube([vent(u,.08+j*.112,.012) for u in steps(24)],.0021,'353738',6)
    for j in range(21):
        tube([vent((j+.25+.5*t)/21,t,.012) for t in steps(8)],.0017,'2b3033',5)
    origin=vent(.45,.51,.017)
    axis=V((.92,.38*k,0))
    for depth,radius,color in [(.008,.058,black),(.014,.042,steel),(.016,.033,'a4b1bc')]:
        cyl(origin,origin+axis*depth,radius,color,40)
    oval(origin+axis*.017,(.009,.029,.03),'cde5ef')
    seam=[(x,k*(side(x,z)+.003),z) for u in steps(36)
          for x,z in [(1.527+.365*u,.456+.15*u)]]
    tube(seam,.0027,trim)

def fascia(y, z, off=0.006):
    return (2.123 + 0.026 * (1 - (y / side(2.123, z)) ** 2) + off, y, z)
for lo,hi,bottom,top in [(.218,.359,.315,.363),(.54,.714,.358,.411)]:
    def throat(u,t,depth=.008):
        span=mix(bottom,top,t)-.017*(1-t)**9
        return fascia(span*u,mix(lo,hi,t)+.012*u*u,depth)
    grid([[throat(2*u-1,t) for u in steps(58)] for t in steps(16)],'101114')
    for k in [-1,1]:
        tube([throat(k,t,.017) for t in steps(20)],.009,silver)
    for t in [0,1]:
        tube([throat(2*u-1,t,.014) for u in steps(56)],.006,steel)
    for t in ([.23,.46,.69] if lo<.5 else [.19,.4]):
        grid([[throat(2*u-1,t+dz,depth) for u in steps(44)] for dz,depth in [(-.038,.009),(0,.021),(.023,.021),(.058,.008)]],'47494c')
        tube([throat(2*u-1,t,.022) for u in steps(44)],.0024,steel)

# Polished bow-shaped bar and black recess behind the lightning bolt.
grid([[fascia(.396*q,.63+.022*q*q+v,.026+d) for q in [2*u-1 for u in steps(58)]]
      for v,d in [(0,-.013),(.003,.001),(.012,.006),(.046,.008),(.055,.006),(.058,-.003)]],rim)
cyl((2.161,0,.644),(2.192,0,.644),.066,black,56)
z = 0.643
tube([fascia(0.073 * cos(t), z + 0.073 * sin(t), 0.052) for t in angles(48) + [0]], 0.009, rim)
tube([fascia(y, z + dz, 0.059) for y, dz in [(-0.096, 0.01), (0.029, 0.01), (-0.029, -0.01), (0.096, -0.01)]], 0.008, rim)
z = 0.413
box((2.161, 0, z), (0.028, 0.536, 0.119), black)
box((2.177, 0, z), (0.007, 0.52, 0.109), white)
box((2.182, -1 * 0.242, z), (0.005, 0.032, 0.106), '163495')
text('ASTRA   H', (2.186, 0, z), 0.078, black).rotation_euler.z = pi / 2
tube([(x, side(x, z) + 0.003, z) for t in angles(32) + [0] for x, z in [(-1.699 + 0.071 * cos(t), 0.797 + 0.071 * sin(t))]], 0.003, trim)
for k in [-1, 1]:
    grid([[(x, k * (side(x, z) + dy), z) for z, dy in [(0.161, 0), (0.182, 0.011), (0.215, 0.027), (0.234, 0.025), (0.248, 0)]] for x in [mix(1.65, 2.123, t) for t in steps(40)]], silver)

# Tyre grooves, wipers, seams, badges and moulded hatch surround
for k in [-1,1]:
 for x in axles:
  # Shoulder blocks, circumferential ribs, alloy lips and wheel hardware
  def tire(a,y,r):return (x+r*cos(a),k*y,.315+r*sin(a))
  for r,y in [(.211,.849),(.218,.851),(.264,.85),(.279,.847),(.286,.844)]:
   tube([tire(a,y,r) for a in angles(88)+[0]],.0015,'242323',6)
  for a in angles(5):
   cyl(tire(a,.855,.051),tire(a,.864,.051),.0075,steel,6)
  for a in angles(84):
   for j,(y,r) in enumerate([(.689,.315),(.731,.315),(.773,.315),(.811,.314)]):
    grid([[tire(a+u*.062+(-1)**j*.024*v,y+.032*v,r+dr-(.018*v**3 if j==3 else 0)) for v in steps(4)] for u,dr in [(0,-.002),(.09,.003),(.9,.003),(1,-.002)]],'232223')
  for t in angles(84):
   tube([(x+.315*cos(t+dt),k*y,.315+.315*sin(t+dt)) for dt,y in [(.025,.676),(0,.726),(.015,.786),(-.008,.819)]],.002,'0c0b0b',5)
 for x in [-1.52,-.15]:
  tube([crown(x,t)+V((0,0,.001)) for t in [k*(.903+.006*u) for u in steps(4)]],.002,silver)
 tube([crown(mix(.987,.913,t),k*(.078+.747*t))+V((0,0,.012)) for t in steps(24)],.009,black)
 tube([crown(.973,k*.542)+V((0,0,.014)),crown(.945,k*.259)+V((0,0,.022))],.006,black)
 tube([(x,k*(width(x)-.096),belt(x)+.041*(1-((width(x)-.096)/(width(x)-.068))**4)+.003) for x in [1.052+.587*t for t in steps(28)]],.002,trim)
for t in steps(10)[1:-1]:
 tube([crown(-2.02+.416*t,.93*(2*u-1))+V((-.003,0,.003)) for u in steps(24)],.00085,'634839',5)
# Creased bonnet and recessed windscreen seals
for k in [-1,1]:
 for x in [.18,1.055,-2.02]:
  tube([crown(x,k*t)+V((0,0,.002)) for t in steps(32)],.008,black)
 for lo,hi in [(.18,1.055),(-2.02,-1.604)]:
  tube([crown(mix(lo,hi,t),k*.993) for t in steps(40)],.012,black)
 def bonnet(u,v):
  x=1.06+1.056*u;y=(width(x)-.068)*(.72+.13*u)+v
  return (x,k*y,belt(x)+.041*(1-(y/(width(x)-.068))**4)+.011*sin(pi*u)*exp(-(v/.026)**2))
 grid([[bonnet(u,v) for v in [-.065,-.029,-.009,0,.016,.032,.057]] for u in steps(48)],silver)
 tube([(x,k*(side(x,z)+.004),z) for x in [mix(-1.68,1.65,u) for u in steps(68)] for z in [belt(x)-.041]],.005,silver)


# Cabin controls, door cards, belts and rear parcel shelf
box((-1.482,0,.901),(.776,1.438,.046),'24262b',.019)
for k in [-1,1]:
 for x in [-.997,.191]:
  box((x,.754*k,.611),(.932,.063,.527),'24262b',.031)
  box((x,.712*k,.598),(.624,.074,.071),'34383b',.031)
  box((x+.132,.711*k,.772),(.164,.028,.033),steel,.012)
  anchor=pillar if x>0 else -1.46
  tube([(anchor,k*.713,1.135),(anchor+.01,k*.702,.976),(anchor+.033,k*.701,.452)],.014,'222324')
  box((anchor,k*.718,1.135),(.048,.053,.065),trim,.01)
 for x in [-1.4,-.17]:
  tube([crown(x,k*.95),crown(x+.38,k*.95)],.004,trim)
for y in [.295,.443]:
 cyl((.52,y,.863),(.483,y,.863),.072,black)
 for r in [.057,.064]:
  tube([(.48,y+r*cos(t),.863+r*sin(t)) for t in angles(40)+[0]],.002,steel)
 for a in angles(18):tube([(.478,y+r*cos(a),.863+r*sin(a)) for r in [.048,.054]],.0015,white,5)
 tube([(.475,y,.863),(.475,y-.033,.887)],.002,red)
oval((.416,.37,.81),(.042,.083,.061),trim)
for a in [0,pi,1.5*pi]:
 tube([(.419,.37,.811),(.425+.049*sin(a),.37+.158*cos(a),.811+.146*sin(a))],[.035,.023],trim)
box((.46,0,.647),(.143,.318,.439),'46474a',.038)
box((.385,0,.737),(.012,.242,.11),black)
for y in [-.094,0,.094]:cyl((.383,y,.586),(.361,y,.586),.034,trim)
for j in range(6):box((.376,0,.704+.014*j),(.012,.229,.005),'747478',.002)
tube([(.312,0,.252),(.222,0,.536)],.017,steel)
oval((.222,0,.536),(.037,.038,.045),black)
tube([(.248,0,1.368),(.295,0,1.302)],.013,trim)
box((.287,0,1.303),(.047,.259,.083),black,.023)
box((.261,0,1.303),(.007,.231,.068),steel)
