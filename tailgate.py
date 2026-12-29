# Rear surface in metres. q follows the bumper around the quarter panel.
def tail(q,z,d=0):
 u=abs(q)
 # The hatch is set into the bumper only between the two diagonal shut lines.
 profile=curve([(.16,2.018),(.185,2.067),(.237,2.108),(.361,2.139),
                (.435,2.145),(.476,2.142),(.57,2.128),(.735,2.123),
                (.84,2.111),(.914,2.088),(.969,2.068)],z)
 shoulder=min(1,max(0,(.536+.63*(z-.55)-u)/.174))
 profile-=.042*shoulder**2*(3-2*shoulder)*exp(-((z-.527)/.062)**2)
 # Stamped number plate pocket with radiused sides
 r=max(0,abs(z-.322)-.059)
 pocket=max(0,min(1,(.35-sqrt(max(0,u-.29)**2+r*r)*5.84)/.35))
 pocket*=max(0,min(1,(.129-abs(z-.322))/.047))
 profile-=.049*pocket*pocket*(3-2*pocket)
 x=curve([(0,profile),(.37,profile-.013),(.67,profile-.057),(.78,profile-.105),(.87,1.927+.37*(profile-2.09)),(.94,1.81)],u)
 y=curve([(0,0),(.65,.65),(.78,.767),(.87,.824),(.94,.851)],u)
 y+=(side(-1.81,z)-.851)*(u/.94)**4
 a=1.57*(u/.94)**7
 return V((-x-d*cos(a),copysign(y+d*sin(a),q),z))
def upper(q):return .963+.012*(q/.94)**2+(belt(-1.81)-.975)*(q/.94)**6
qs=[.94*sin(pi*(u-.5)) for u in steps(162)]
grid([[tail(q,mix(.16,upper(q),u)) for q in qs] for u in steps(85)],silver)
for k in [-1,1]:
 def bridge(q):
  if q<.712:return crown(-2.02,k*q/.712)
  return cab(mix(-2.02,-1.81,(q-.712)/.228),0,k)
 grid([[tail(k*q,upper(q)).lerp(bridge(q),v) for q in [.94*u for u in steps(80)]] for v in steps(5)],silver)
 # Inboard edge of the light is also the diagonal shut line of the liftgate.
 def edge(z):return curve([(.542,.346),(.556,.388),(.602,.428),(.684,.485),(.82,.579),(.922,.675),(.967,.762)],z)
 tube([tail(k*edge(z),z,.004) for z in [.542+.425*u for u in steps(65)]],.006,black)
 tube([tail(k*.346*u,.535+.007*u**6,.004) for u in steps(30)],.005,black)
 def lamp(u,t,d=.009):
  z=mix(.661+.032*u+.068*u**4+.137*u**12,.951+.012*sin(pi*u)-.018*u*u,t)
  q=mix(edge(z)+.008,.926,u)
  return tail(k*q,z,d+.014*sin(u*pi)*sin(t*pi))
 for low,high,c in [(0,.598,'980310'),(.598,.61,'6a101b'),(.61,1,'b9bec2')]:
  mat(c,0,.19).node_tree.nodes.get("Principled BSDF").inputs["Coat Weight"].default_value=.6
  grid([[lamp(u,mix(low,high,v)) for u in steps(54)] for v in steps(14)],c)
 for v in [0,1]:tube([lamp(u,v) for u in steps(55)],.005,trim)
 for u in [0,1]:tube([lamp(u,v) for v in steps(20)],.004,black)
 for j in range(1,21):
  tube([lamp(u,j/21,.011) for u in steps(32)],.00065,'b8151f' if j<13 else 'd3d5d4',5)

 for u,v,rad,c in [(.36,.315,.142,'b20b13'),(.68,.38,.115,'870616'),(.46,.79,.064,'c7c7c2')]:
  mat(c,0,.24)
  grid([[lamp(u+rad*r*cos(a),v+.161*r*sin(a),.011+.006*(1-r*r)) for a in angles(40)]
        for r in [.001,.24,.55,.81,1]],c,True)
  for scale in [.68,1]:
   tube([lamp(u+rad*scale*cos(t),v+.161*scale*sin(t),.012+.006*(1-scale*scale)) for t in angles(40)+[0]],.0011,'bc1421' if v<.6 else 'd1d1cb',6)
 tube([tail(k*q,.662+.032*u+.068*u**4+.137*u**12,.013) for u in steps(42) for q in [mix(edge(.661+.032*u+.068*u**4+.137*u**12)+.008,.926,u)]],.003,rim)
 # Colour-keyed impact strips wrap around the curved bumper.
 grid([[tail(k*(.361+.578*u),.374+.031*t+.021*u**3,.002+.014*sqrt(max(0,1-t*t))*min(1,18*u)) for t in [2*v-1 for v in steps(12)]] for u in steps(56)],silver)
 # The bumper separation only runs from the outer lens to the arch.
 joint=[tail(k*mix(.856,.94,u),.715-.103*u,.003) for u in steps(20)]
 joint.extend((x,k*(side(x,z)+.003),z) for u in steps(16)[1:]
              for x,z in [(-1.81+.105*u,.612-.077*u)])
 tube(joint,.0023,trim)
 # Turn under the lower valance, with the bottom edge in dark textured plastic.
 grid([[tail(k*.94*u,.16)+V((dx,-k*dy*u,dz)) for u in steps(72)]
       for dx,dy,dz in [(0,0,0),(.012,.009,-.008),(.046,.029,-.021),(.103,.061,-.026)]],trim)
 tube([tail(k*(.361+.578*u),.345+.021*u**3,.004) for u in steps(56)],.0024,trim)
 grid([[tail(k*.465*u,.637+.014*u*u+dz,d+.009*(1-u)**3) for u in steps(52)]
       for dz,d in [(0,.001),(.003,.012),(.009,.017),(.029,.016),(.033,.004)]],rim)
 tube([tail(k*.465*u,.638+.015*u*u,.009) for u in steps(42)],.003,trim)
 # Defroster border and bonded glass
 grid([[crown(mix(-2.02,-1.605,u),k*(1-v*(.077+.155*(2*u-1)**8)))+V((-.003,0,.002)) for v in steps(4)] for u in steps(40)],'161d23')
for x in [-2.004,-1.628]:
 grid([[crown(x+.019*v,2*u-1)+V((-.003,0,.002)) for u in steps(44)] for v in [-1,1]],black)
for y in [-.29,.29]:
 box((-2.108,y,.423),(.022,.052,.009),trim)
box((-2.109,0,.319),(.024,.557,.149),black,.01)
box((-2.124,0,.323),(.009,.524,.114),white,.004)
box((-2.13,.243,.323),(.004,.033,.112),'183a87')
text('PL',(-2.134,.243,.3),.018,white).rotation_euler.z=-pi/2
text('ASTRA H',(-2.132,-.016,.323),.094,black).rotation_euler.z=-pi/2
text('ASTRA',tail(.378,.636,.02),.026,rim).rotation_euler.z=-pi/2-.085
tube([tail(.061*cos(a),.795+.061*sin(a),.011) for a in angles(60)+[0]],.006,rim)
grid([[tail(y,.795+z,.019+d) for y,z in row] for row,d in [
 ([(-.081,.008),(-.021,.009),(.029,.009),(.08,-.008)],0),
 ([(-.081,.008),(-.024,.001),(.024,-.001),(.08,-.008)],.004),
 ([(-.081,.008),(-.029,-.009),(.021,-.009),(.08,-.008)],0)]],rim)
cyl((-1.94,.47,.16),(-2.053,.47,.127),.029,steel)
cyl((-2.054,.47,.127),(-2.056,.47,.126),.024,black)
tube([(-1.91,0,.166),(-2.104,0,.113),(-2.187,0,.114),(-2.206,0,.164)],.024,trim)
oval((-2.206,0,.175),(.028,.028,.028),steel)
tube([crown(-1.984+.028*u,.69*u)+V((-.014,0,.01)) for u in steps(32)],.011,black)
tube([crown(-1.986+.024*u,.48*u)+V((-.027,0,.019)) for u in steps(20)],[.018-.009*u for u in steps(20)],trim)
grid([[crown(-1.607,t)+V((dx,0,dz-.023*t*t)) for t in [2*u-1 for u in steps(60)]] for dx,dz in [(.052,.007),(-.028,.018),(-.091,.011),(-.098,-.001),(-.077,-.019),(.035,-.026)]],silver)
box((-1.71,0,1.422),(.013,.247,.023),red)
for i in range(13):
 oval((-1.718,(i-6)*.017,1.422),(.002,.006,.005),'ed2832',10)
for k in [-1,1]:
 cyl((-2.13,k*.206,.323),(-2.136,k*.206,.323),.005,steel,12)
for a in angles(12):
 oval((-2.133,.243+.009*cos(a),.348+.009*sin(a)),(.0008,.001,.001),'e2b349',6)
oval(crown(-1.986,0)+V((-.032,0,.012)),(.018,.032,.021),black)
oval((-1.49,0,1.465),(.065,.037,.023),black)
