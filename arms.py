# Young adult male MakeHuman hm08 arm in decimetres, mirrored for the other side.
with open('tools/arm.json') as file:arm_coords,arm_faces=json.load(file)
def arm(k,shoulder,elbow,wrist):
 def rest(x,y,z):return V((k*x,-z,y))*.1
 a=rest(1.882,5.815,.214);e=rest(3.553,3.899,.192);w=rest(4.882,2.634,2.068)
 finger=rest(5.478,1.351,3.546)
 def bend(p,joint,axis,r):
  t=min(1,max(0,.5+(p-joint).dot(axis.normalized())/(2*r)))
  return t*t*(3-2*t)
 def bone(src,dst,muscle):
  u=src.normalized();rot=src.rotation_difference(dst)
  return lambda v:rot@(v*muscle+u*v.dot(u)*(dst.length/src.length-muscle))
 upper=bone(e-a,elbow-shoulder,1.52)
 lower=bone(w-e,wrist-elbow,1.32)
 aim=(wrist-elbow).normalized()
 if home_pose:=scene in ['dom','szkola','praca']:aim=V((-.24*k,-1,-.09)).normalized()
 if gym:aim=V((0,-.78,-.31)).normalized()
 if car:aim=V((-.19*k,-1,.19)).normalized()
 if hike:aim=V((-.26*k,-1,-.39)).normalized()
 palm=(finger-w).rotation_difference(aim)
 points=[]
 for xyz in arm_coords:
  p=rest(*xyz)
  u=bend(p,e,w-a,.07);t=bend(p,w,finger-e,.035)
  pos=(elbow+upper(p-e)).lerp(wrist+lower(p-w),u)
  offset=palm@(p-w)
  if not home_pose:
   length=offset.dot(aim)
   curl=max(0,length-(.069 if gym else .084))
   inward=V((-k,0,0)) if not gym else V((0,1,-.38)).normalized()
   offset+=curl*(inward*1.14-aim*min(1.25,curl*11))
  if gym:
   # The bench press bar runs along local X. Wrap the palm around its radius.
   along=(p-w).dot((finger-w).normalized())
   across=(p-w).dot(rest(-.309,.371,.733).normalized())
   phi=min(3.9,max(0,(along-.049)*29))
   radial=.029+.55*(p-w).dot((finger-w).cross(rest(-.309,.371,.733)).normalized())*k
   grip=V((wrist.x+across,-.551-radial*sin(phi),.432+radial*cos(phi)))
   palm_pos=(wrist+offset*.83).lerp(grip,min(1,max(0,along/.058)))
   points.append(pos.lerp(palm_pos,t))
  elif hike:
   along = (p-w).dot((finger-w).normalized())
   across = (p-w).dot(rest(-.309,.371,.733).normalized())
   phi = min(3.65,max(-1.15,(along-.091)*36))
   radius = .029 + k*.58*(p-w).dot((finger-w).cross(rest(-.309,.371,.733)).normalized())
   z = .047+across
   grip = V((k*(.197-.122*across+radius*cos(phi)), -.257+.305*across-radius*sin(phi),z))
   palm_pos = (wrist+offset*.83).lerp(grip,min(1,max(0,along/.077)))
   points.append(pos.lerp(palm_pos,t))
  else:points.append(pos.lerp(wrist+offset*.83,t))
 obj=mesh(points,arm_faces if k>0 else [f[::-1] for f in arm_faces],skin)
 obj.modifiers.new('Anatomy','SUBSURF').levels=1
 if k==1 and not gym and not coat:
  axis=(wrist-elbow).normalized();p=wrist-.042*axis
  cyl(p-.014*axis,p+.014*axis,.039,'192127')
  outward=(V((1,0,0))-axis*axis.x).normalized()
  cyl(p+.032*outward,p+.043*outward,.024,steel)
  cyl(p+.043*outward,p+.044*outward,.022,'11202b')
