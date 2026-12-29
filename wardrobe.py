"""Layered streetwear. All paths are in the animated hip frame, in metres."""
coat = {'dom':'deddd8','szkola':'232933','praca':'164633','gory':'492e29','nieznana':'252831'}.get(scene)
lining = '84858a' if scene=='dom' else '12291e' if shop else '22191b' if hike else '666871'
zipper = '343539' if scene=='dom' else '101416'
register('cloth',.23,'deddd8 232933 164633 492e29 252831 eae7df 465338 666871')
for cloth in (coat,shirt,denim):
 if cloth:
  bsdf=mat(cloth,r=.81).node_tree.nodes.get('Principled BSDF')
  bsdf.inputs['Sheen Weight'].default_value=.15

def outerwear():
 # Centreline to side profile. Drape falls straight from the widest chest point.
 profile=[(-.046,.181,.137),(-.029,.195,.144),(.004,.196,.146),
          (.036,.205,.157),(.085,.197,.149),(.152,.192,.144),
          (.241,.201,.156),(.322,.224,.183),(.391,.247,.195),
          (.447,.255,.16),(.489,.232,.135),(.518,.176,.111),
          (.534,.114,.101),(.564,.119,.105),(.588,.124,.11)]
 widths=[(z,w) for z,w,d in profile]
 depths=[(z,d) for z,w,d in profile]
 def surface(z,u):
  spread=.008 if hike else .24 if shop else .14
  opening=spread+(.21 if hike else .51)*max(0,(z-.36)/.228)**1.6
  a=u*(pi-opening)
  fold=.004*sin(11*a+13*z)*sin(4*a-7*z)+.0045*sin(78*z+4*sin(3*a))*exp(-((z-.085)/.09)**2)
  if scene in ('szkola','nieznana'):
   fold+=.008*sin(54*z+1.6*cos(a))*min(1,max(0,(.49-z)*20))
  w=curve(widths,z)+fold
  d=curve(depths,z)+fold
  fall=max(0,(z-.493)/.095)**2
  return V((w*sin(a),d*cos(a),z-.045*fall*max(0,-cos(a))+.003*sin(5*a+11*z)))
 def edge(k,z):return surface(z,k)
 rows=[[surface(-.046+.634*v,2*u-1) for u in steps(96)] for v in steps(80)]
 panel=grid([row[::-1] for row in rows],coat)
 panel.modifiers.new('Faced edges','SOLIDIFY').thickness=.004
 tube(rows[-1],.0048,lining)
 tube(rows[2],.002,lining)
 for k in [-1,1]:
  rail=[edge(k,-.046+.634*v) for v in steps(92)]
  tube(rail,.0048,zipper,8)
  tube([p+V((k*.005,-.002,0)) for p in rail],.0018,steel,5)
  for p in rail[1::2]:
   cyl(p+V((0,-.004,0)),p+V((-k*.004,-.004,0)),.0016,steel,5)
  pocket=[surface(.092+.143*u,k*(.73+.096*u)) for u in steps(28)]
  tube(pocket,.006,lining)
  tube([p+V((0,-.004,0)) for p in pocket],.0025,zipper)
  p=pocket[-1]
  box(p+V((0,-.006,-.013)),(.009,.005,.033),zipper,.002)
 p=edge(1,.476 if hike else .018)
 box(p+V((0,-.005,0)),(.014,.009,.019),steel,.003)
 box(p+V((0,-.012,-.018)),(.011,.005,.032),zipper,.002)
 if hike or scene in ('szkola','nieznana'):
  def hood(a,t):
   d=.122+.047*sin(pi*t)
   return (d*sin(a),.04+d*cos(a),.526+.097*t-.141*(1-t)*max(0,cos(a))-.085*(a/2.54)**4+.005*sin(5*a))
  fabric=coat if hike else lining
  folds=[[hood(5.08*(u-.5),t) for u in steps(60)] for t in steps(18)]
  hood_mesh=grid([row[::-1] for row in folds],fabric)
  hood_mesh.modifiers.new('Hood lining','SOLIDIFY').thickness=.009
  tube(folds[-1],.006,fabric)

def long_sleeve(k,shoulder,elbow,wrist):
 # Blend the bend continuously through the elbow to keep transverse folds aligned.
 def centre(t):
  blend=.5*(t-1+sqrt((t-1)**2+.048))
  return shoulder+(elbow-shoulder)*(t-blend)+(wrist-elbow)*blend
 radii=[(-.26,.004),(-.22,.043),(-.12,.072),(.035,.092),(.21,.092),(.51,.086),
        (.88,.078),(1,.082),(1.24,.081),(1.63,.065),(1.8,.062),(1.85,.049),(1.98,.046),(2,.036)]
 rings=[]
 side=V((k,0,0))
 for t in [-.26+2.26*v for v in steps(70)]:
  axis=(centre(t+.01)-centre(t-.01)).normalized()
  side=(side-axis*side.dot(axis)).normalized()
  other=axis.cross(side)
  r=curve(radii,t)
  def point(a):
   folds=.006*sin(29*t+2*sin(3*a)+k)*exp(-((t-1)/.32)**2)+.003*sin(5*a+7*t)
   if scene in ('szkola','nieznana'):folds+=.005*sin(18*t+.6*cos(a))
   return centre(t)+(side*cos(a)+other*sin(a))*(r+folds)
  rings.append([point(a) for a in angles(32)])
 grid(rings,coat,True)
 grid([rings[-1],[wrist+(point-wrist)*.49 for point in rings[-1]]],lining,True)
 for row in (rings[-5],rings[-2]):
  tube(row+[row[0]],.0022,lining,6)
 tube([row[0] for row in rings[12:-5]],.0015,coat,5)

def backpack():
 olive='465338'
 box((0,.218,.282),(.352,.18,.51),olive,.075)
 box((0,.304,.263),(.312,.092,.326),'36412f',.042)
 for k in (-1,1):
  path=[(.143,.19,.405),(.154,.114,.495),(.156,.046,.522),(.152,-.024,.525),(.14,-.098,.521),
        (.132,-.161,.464),(.132,-.178,.386),(.146,-.179,.313),(.162,-.134,.221),(.186,-.024,.163),(.148,.185,.103)]
  def track(t):
   return V([curve(list(enumerate(values)),t) for values in zip(*path)])*V((k,1,1))
  def ribbon(t,width,depth):
   tangent=(track(t+.01)-track(t-.01)).normalized()
   normal=tangent.cross(V((1,0,0))).normalized()
   side=normal.cross(tangent)
   return [track(t)+side*width*cos(a)+normal*depth*sin(a) for a in angles(16)]
  rows=[ribbon(10*u,.038,.011) for u in steps(56)]
  grid(rows,olive,True)
  for i in [0,8]:tube([row[i] for row in rows],.0028,black,6)
  grid([ribbon(2+7*u,.018,.014) for u in steps(44)],'464c49',True)
  x=k*.132
  tube([(x+dx,-.195,.384+dz) for dx,dz in [(-.019,.02),(-.019,-.012),(-.014,-.02),(.014,-.02),(.019,-.012),(.019,.02),(-.019,.02)]],.0035,steel)
  box((x,-.198,.398),(.03,.006,.02),trim,.002)
  box((k*.072,-.194,.292),(.144,.009,.019),trim,.002)
 box((0,-.196,.292),(.046,.018,.031),'15191e',.004)
 box((0,-.206,.292),(.018,.006,.018),'c13e28',.003)
if coat:outerwear()
if hike:backpack()

def trousers(k,hip,knee,ankle):
 # Continuous bent leg with cloth compression at the joint and ankle.
 def path(t):
  blend=.5*(t-1+sqrt((t-1)**2+.013))
  return hip+(knee-hip)*(t-blend)+(ankle-knee)*blend
 cut=[(-.09,.03),(-.035,.089),(.14,.105),(.37,.099),(.71,.082),(.94,.076),
      (1.06,.071),(1.24,.076),(1.49,.066),(1.78,.057),(1.874,.061),(1.92,.055),(1.99,.052)]
 rows=[]
 side=V((k,0,0))
 for t in [-.09+2.08*u for u in steps(76)]:
  axis=(path(t+.01)-path(t-.01)).normalized()
  side=(side-axis*side.dot(axis)).normalized()
  front=axis.cross(side)
  def sample(a):
   bunch=exp(-((t-.97)/.19)**2)+exp(-((t-1.855)/.124)**2)
   r=curve(cut,t)+.0045*bunch*sin(51*t+2*sin(3*a)+k)+.002*sin(6*a+8*t)
   return path(t)+r*(side*cos(a)+front*sin(a)*1.045)
  rows.append([sample(a) for a in angles(40)])
 grid(rows,denim,True)
 for j in [-1,0]:
  tube([row[j] for row in rows[5:]],.0012,'53596a',5)
 for row in rows[-3:-1]:
  tube(row+[row[0]],.0013,'53596a',5)
