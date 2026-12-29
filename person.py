# Body in local coordinates relative to the hip joint
root=add(None,None,'Maciej')
gym=scene=='silownia';sit=scene in ('auto','dom','szkola');hike=scene=='gory';shop=scene=='praca'
skin='d99e78';denim='293448';shirt='293744' if gym else '505d68' if car else 'eae7df'
def loft(data,c,n=40,wrinkles=0):
 rows=[]
 for z,w,d,y in data:
  rows.append([(w*cos(t)+wrinkles*sin(7*t+z*38),y+d*sin(t)+wrinkles*cos(9*t-z*20),z+wrinkles*sin(4*t+z*22)) for t in angles(n)])
 return grid(rows,c,True)
loft([(-.09,.01,.01,0),(-.082,.141,.096,0),(-.026,.174,.127,.005),(.06,.172,.12,0),(.09,.154,.105,0)],denim)
run('athletic_fit')
run('wardrobe')
run('head')
run('arms')
for k in [-1,1]:
 x=k*.104
 knee=V((x*1.17,-.41,-.037)) if sit else V((x*1.29,-.036,-.461))
 foot=knee+V((.013*k,-.045 if car else .014,-.407))
 if car:foot=V((x*1.14,-.692,-.224))
 if gym:knee=V((k*.236,.026,-.426));foot=V((k*.319,.503,-.483))
 hip=V((x*.78,0,0))
 trousers(k,hip,knee,foot)
 start=len(s.objects)
 for y,z,w,d,h,c in [(-.054,-.057,.068,.149,.023,white),(-.052,-.038,.066,.147,.023,black),(-.052,-.017,.064,.144,.045,'555253'),(.003,.008,.063,.084,.062,'555253')]:
  oval(foot+V((0,y,z)),(w,d,h),c)
 for j in range(5):
  for sign in [-1,1]:
   tube([foot+V((sign*.029*(2*u-1),-.052-.016*(j+u),.045-.006*(j+u)-.008*(2*u-1)**2)) for u in steps(6)],.0027,white,6)
   oval(foot+V((sign*.03,-.052-.016*j,.037-.006*j)),(.005,.005,.003),steel,8)
 for z in [-.068,-.057,-.048]:
  tube([foot+V((.067*cos(a),-.055+.145*sin(a),z+.009*max(0,-sin(a))**4)) for a in angles(40)+[0]],.004,white,6)
 for j in range(12):
  tube([foot+V((x,-.154+.018*j,-.076)) for x in [-.038,.033]],.003,trim,5)
 if gym:
  for shoe in list(s.objects)[start:]:
   for vertex in shoe.data.vertices:vertex.co=foot+Matrix.Rotation(pi/2,3,'X')@(vertex.co-foot)
 shoulder=V(((.204 if coat else .222)*k,0,.436));elbow=V((.284*k,-.057,.145));hand=V((.235*k,-.16,-.104))
 if sit or shop:elbow=V((.291*k,-.126,.165));hand=V(((.152 if not car else .161)*k,-.43 if not car else -.388,.255 if not car else .331))
 if shop:hand=V((.141*k,-.438,.085))
 if gym:elbow=V((.355*k,-.232,.404));hand=V((.316*k,-.516,.466))
 if scene=='nieznana':elbow=V((.297*k,-.064,.185));hand=V((.526*k,-.146,.322))
 if hike:elbow=V((.285*k,-.055,.16));hand=V((.223*k,-.183,.067))
 if scene in ('dom','szkola'):hand=V((.125*k,-.404,.278 if scene=='dom' else .258))
 if shop:hand.z=.106
 arm(k,shoulder,elbow,hand)
 if coat:
  long_sleeve(k,shoulder,elbow,hand)
  continue
 tube([shoulder.lerp(elbow,t) for t in [-.239,-.203,-.121,0,.10,.19,.32,.363,.375,.377]],[.022,.063,.084,.096,.095,.092,.091,.092,.078,.031],shirt,28)
 # Raised sleeve seam and a slight crease just above it
 for t,r in [(.335,.093),(.363,.094)]:
  axis=(elbow-shoulder).normalized();u=axis.orthogonal().normalized()
  tube([shoulder.lerp(elbow,t)+r*(u*cos(a)+axis.cross(u)*sin(a)) for a in angles(32)+[0]],.0018,shirt,6)
if shop:
 box((.121,-.17,.387),(.097,.009,.047),'f7f1df').rotation_euler.z=.4
 text('Maciej',(.124,-.177,.387),.024,'175440').rotation_euler.z=.4
root.location=(.009,.37,.517) if car else (0,-.416,.584) if gym else (0,.213,.535) if sit else (0,.07,.948)
root.rotation_euler=(-pi/2 if gym else 0,0,pi/2 if car else 0)
s.frame_start=1;s.frame_end=97
for f in [1,25,49,73,97]:
 root.scale.z=1+.006*sin(tau*(f-1)/96)
 root.keyframe_insert(data_path='scale',frame=f)
s.frame_set(1)
