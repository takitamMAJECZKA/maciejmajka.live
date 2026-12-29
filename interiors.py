# Window joinery, fittings and slatted blinds
if home or school or gym:
 mat('a8cbdc',.16,.13,.23)
 span=1.327 if gym else .86
 bottom=.886 if gym else .777
 top=2.415 if gym else 2.236
 frame=trim if gym else 'dbdad3'
 box((-1.705,0,(bottom+top)/2),(.007,2*span,top-bottom),'a8cbdc',0)
 for y in ([-1.31,-.45,.45,1.31] if gym else [-.848,0,.848]):
  for k in [-1,1]:
   box((-1.649,y+.026*k,(bottom+top)/2),(.024,.017,top-bottom),frame,.003)
   box((-1.662,y+.036*k,(bottom+top)/2),(.011,.005,top-bottom),trim,0)
 for z in [top,bottom]:
  box((-1.647,0,z),(.054,span*2,.028),frame)
 for j in range(13 if home else 7):
  box((-1.601,0,top-.036*j),(.059,span*2,.006),wood if home else frame,.002).rotation_euler.y=.39
 for y in [-span*.82,span*.82]:
  tube([(-1.589,y,top),(-1.589,y,top-(.45 if home else .247))],.0025,trim)
 if not gym:
  box((-1.624,0,1.365),(.034,.041,.117),white)
  tube([(-1.609,0,1.401),(-1.571,0,1.401),(-1.571,0,1.272)],.011,steel)
if home:
 # Pleated linen with a heavier folded hem
 for k in [-1,1]:
  def linen(u,v):
   y=k*(.739+.478*u+.016*sin(v*4+u*5))
   return (-1.497+.045*cos(10*pi*u+.53*v),y,.206+2.058*v+.018*cos(10*pi*u)*(1-v))
  grid([[linen(u,v) for u in steps(82)] for v in steps(24)],'526360')
  for v in [.021,.97]:tube([linen(u,v) for u in steps(82)],.002,'75847f',6)
  for j in range(6):
   y=k*(.742+.091*j)
   tube([(-1.493+.032*cos(a),y,2.284+.046*sin(a)) for a in angles(24)+[0]],.004,steel)
 cyl((-1.49,-1.257,2.305),(-1.49,1.257,2.305),.014,trim)
 # Routed display and power leads
 for j in range(3):
  tube([(-.42+.024*j,-.622,1.101),(-.42+.024*j,-.638,.827),(-.41,-.741,.762),(-.428,-.81,.745),(-.456,-.817,.467),(-.74,-.776,.267),(-.927,-.598,.351)],.004,black)
 for i in range(2):
  for j in range(16):
   box((-.693+.009*j+.414*i,-.618,1.239),(.004,.003,.054),trim,0)
 box((-.41,-.628,1.13),(.153,.021,.111),trim,.01)
 text('27  /  IPS',(-.41,-.643,1.132),.021,'bcc2c4')
 box((.079,-.292,.758),(.739,.308,.006),'293448',.002)
 tube([(.315+.012*cos(a),-.304,.791+.009*sin(a)) for a in angles(20)+[0]],.003,steel)
 for a in angles(9):
  for z in [.186,.44]:
   blade=box((-.997+.052*cos(a),-.72,z+.052*sin(a)),(.064,.006,.023),'455463',.003)
   blade.rotation_euler.y=-a+.37
 for z in [.186,.44]:cyl((-.997,-.722,z),(-.997,-.731,z),.027,black)
 # Headset and stand
 cyl((.568,-.664,.756),(.568,-.664,.767),.082,trim)
 cyl((.568,-.664,.766),(.568,-.664,1.045),.009,steel)
 for y in [-.679,-.652]:
  tube([(.568+.092*cos(a),y,.921+.131*sin(a)) for a in [pi*u for u in steps(40)]],.008,black)
 for k in [-1,1]:
  for dx,r,c in [(.082,.064,black),(.104,.052,trim),(.121,.037,steel),(.124,.032,black)]:
   cyl((.568+k*(dx-.016),-.664,.915),(.568+k*dx,-.664,.915),r,c)
 for j in range(2):
  z=1.338+.441*j
  for i in range(19):
   x=-1.201+i*.048
   text(str(1+i+j*19).zfill(2),(x,1.054,z+.065),.018,'e9d8b8')
  for i in range(3):box((.034,1.139,z+.024+.047*i),(.287,.172,.045),colors[i+j],.004)
if school:
 # Chalk compass and geometrical construction
 for r in [.227,.232]:
  tube([(.045+r*cos(a),1.153,1.349+r*sin(a)) for a in angles(60)+[0]],.0022,'e6d697',5)
 for a in [0,2.1,4.2]:
  tube([(.045+.23*cos(t),1.15,1.349+.23*sin(t)) for t in [a,a+2.1]],.003,white,6)
 text('A',(.314,1.15,1.36),.061,white)
 text('B',(-.097,1.15,1.581),.061,white)
 text('C',(-.087,1.15,1.103),.061,white)
 for k in [-1,1]:
  for i in range(4):
   box((k*1.216,.638,.773+i*.003),(.265,.177,.002),white,0)
  for x in [k*1.216-.16,k*1.216+.16]:
   tube([(x,.738,.44),(x,.9,.45),(x,.975,.834)],.016,'30544c')
   tube([(x,.721,.428),(x,.717,.022),(x,1.023,.022),(x,1.023,.445)],.017,'30544c')
  box((k*1.216,.88,.455),(.409,.321,.035),wood,.015)
  box((k*1.216,.987,.824),(.422,.036,.167),wood,.014)
 for i in range(3):
  box((-.51,-.512,.774+i*.038),(.236,.317,.025),'e9e3ce',.003)
  box((-.625,-.511,.771+i*.038),(.016,.32,.034),colors[i])
 # Backpack, contrasting piping, handles and zipper pulls
 box((.979,-.464,.259),(.369,.238,.492),'293448',.099)
 box((.979,-.595,.197),(.316,.084,.257),'505d68',.041)
 tube([(.979+.149*cos(a),-.636,.206+.118*sin(a)) for a in angles(44)+[0]],.004,'73828b')
 tube([(.913,-.444,.471),(.937,-.444,.556),(1.021,-.444,.556),(1.045,-.444,.471)],.012,black)
 box((.98,-.643,.221),(.084,.008,.039),'b58861')
if gym:
 # Knurled grips and hubs, collars, rack hardware and spotter catches
 for k in [-1,1]:
  for i in range(27):
   x=k*(.224+i*.008)
   tube([(x,.016+.018*cos(t),1.135+.018*sin(t)) for t in angles(16)+[0]],.0008,'797a76',5)
  for x,r,c in [(.909,.062,steel),(.931,.052,trim),(.957,.034,steel)]:
   cyl((k*(x-.027),.016,1.135),(k*x,.016,1.135),r,c)
  for i in range(6):
   t=i*pi/3
   cyl((k*.886,.016+.135*cos(t),1.135+.135*sin(t)),(k*.896,.016+.135*cos(t),1.135+.135*sin(t)),.012,steel,8)
  for z in [.126,.374,.822,1.68]:
   cyl((k*.58,.247,z),(k*.58,.234,z),.016,steel,6)
  tube([(k*.58,.26,1.18),(k*.58,.05,1.093),(k*.58,-.032,1.093),(k*.58,-.032,1.149)],.018,steel)
  for z in [.313,.841]:
   for i in range(8):
    x=(i-3.5)*.353
    text(str(4+i*2+(16 if z<.4 else 0)),(x+.112*k,.942,z+.11),.034,'dddcd7')
 # Water bottle and lid
 cyl((-.95,-.942,.01),(-.95,-.942,.231),.055,'44535c')
 cyl((-.95,-.942,.229),(-.95,-.942,.256),.056,black)
 cyl((-.95,-.942,.25),(-.95,-.942,.283),.018,steel)
 for j in range(6):box((-.95,-.997,.059+j*.021),(.028,.004,.004),white,0)

