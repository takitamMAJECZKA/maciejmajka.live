# Drooping first-order boughs and progressively shorter paired sprays.
def spruce(x,y,h):
 z=height(x,y)-.046
 tube([(x,y,z),(x,y,z+h*.5),(x+.017,y,z+h)],[.032,.019,.005],'705038',10)
 sprays={c:([],[]) for c in ['163829','29503a','3a5f46','577356',snow]}
 def spray(start,end,w,c):
  verts,faces=sprays[c];n=len(verts)
  direction=end-start
  side=direction.cross(V((0,0,1))).normalized()*w
  mid=start+direction*.52
  verts.extend([start,mid+side,mid+V((0,0,w*.62)),mid-side,end])
  faces.extend([(n,n+1,n+2),(n,n+2,n+3),(n+1,n+4,n+2),(n+2,n+4,n+3)])
 for level in range(13):
  f=level/13
  for j in range(7):
   a=j*tau/7+2.399*level+rng(-.24,.24)
   r=h*(.25-.215*f)*rng(.72,1.14)
   p=V((x+f*.012,y,z+h*(.286+.695*f+rng(-.026,.026))))
   along=V((cos(a),sin(a),0));across=V((-sin(a),cos(a),0))
   def tip(u):return p+r*(u*along+V((0,0,u*(.57*f-.93)+.52*u*u)))
   spray(p,tip(1),r*.115,'163829')
   for m in range(7):
    u=.115+m*.116
    for sign in [-1,1]:
     end=tip(u+.25)+r*across*sign*(1-u)*rng(.25,.55)
     end.z-=r*rng(.01,.19)
     spray(tip(u),end,r*.125,pick(['163829','29503a','3a5f46','577356']))
     if rng(0,1)<.25:
      spray(tip(u)+V((0,0,r*.055)),end+V((0,0,r*.071)),r*.098,snow)
 for color,(verts,faces) in sprays.items():mesh(verts,faces,color)
for x,y,h in [(-1.51,.21,1.28),(-1.15,.11,.817),(1.603,.147,1.06),(1.356,.095,.617),(-1.658,-.464,.508)]:spruce(x,y,h)
if not mountain:
 for x,y,h in [(-1.28,1.12,1.92),(-.83,.87,1.22),(1.46,1.09,1.68),(.48,1.16,1.02)]:spruce(x,y,h)
# Broken granite along the trail. Keep the standing area clear.
for j in range(170):
 x=rng(-1.81,1.81);y=rng(-1.32,.26)
 if abs(x)<.32 or (not mountain and abs(x)<.97):continue
 r=rng(.012,.139)
 bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=2,radius=r)
 for vert in bm.verts:
  v=vert.co;v*=rng(.76,1.15);v.y*=.79;v.z*=.65
  v.z=min(v.z,r*.41+.14*v.x)
 data=b.data.meshes.new('Stone');bm.to_mesh(data);bm.free()
 obj=add(data,pick(['625f56','767065','494943','a39d92']))
 obj.location=(x,y,height(x,y));obj.rotation_euler.z=rng(0,tau)
# Trail marker painted on the post

