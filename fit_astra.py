"""Two reference photos. Pixel coordinates manually marked on the supplied 1920x1080 and 2048x1536 images.
Joint perspective fit, metric wheelbase held fixed. This measures sparse points only."""
import numpy as np
from math import sin,cos
def fit():
 # wheel centres, top/bottom of rim, handles, B-pillar base/top, rear quarter glass, mirror, rear lamp
 obs=np.array([[(359,734),(1327,849),(354,658),(362,812),(1327,751),(1327,941),(462,550),(758,580),(701,510),(701,356),(415,484),(995,522),(269,485)],
 [(1346,1140),(122,923),(1344,958),(1345,1328),(122,824),(124,1024),(1091,821),(602,772),(744,692),(819,458),(1260,715),(318,648),(1595,789)]],float)
 initial=np.array([-1.22,-.258,.132,-.44,-1.45,.68,.982,0.])
 limit=np.array([.135,.1,.049,.091,.092,.084,.051,.035])
 def residual(v):
  a,b,d,p,r,m,h,z=v[14:]
  xyz=np.array([(-1.398,.86,.315),(1.216,.86,.315),(-1.398,.85,.515),(-1.398,.85,.115),(1.216,.85,.515),(1.216,.85,.115),(a,.886,.969+z-d),(b,.886,.939+z-d),(p+.02,.808,.964+z),(p,.65,1.416),(r,.799,.997+z),(m,.948,h),(-1.76,.842,.928+z)])
  errors=[]
  for i,(yaw,pitch,roll,dist,f,cx,cy) in enumerate(v[:14].reshape(2,7)):
   x,y,t=xyz.T
   if i==0:y=-y
   u=x*cos(yaw)+y*sin(yaw)
   depth=x*sin(yaw)-y*cos(yaw)
   w=(t-.75)*cos(pitch)-depth*sin(pitch)
   mag=f/(dist-depth*cos(pitch)-(t-.75)*sin(pitch))
   uv=np.stack([cx+mag*(u*cos(roll)-w*sin(roll)),cy-mag*(u*sin(roll)+w*cos(roll))],1)
   errors.extend((uv-obs[i]).flatten())
  return np.array(errors)
 start=np.r_[.46,.17,0,5.6,1800,950,550,3.8,.14,0,4.2,1370,1050,760,initial]
 def solve(v,count,free):
  def loss(v):return np.r_[np.clip(residual(v),-1200,1200),14*(v[14:]-initial)/limit,(v[:14]-start[:14])/np.tile([.05,.05,.01,.5,200,30,30],2)]
  for i in range(count):
   y=loss(v)
   J=np.array([(loss(v+e*.00001)-y)/.00001 for e in np.eye(len(v))[:free]]).T
   step=np.linalg.lstsq(J,-y,rcond=None)[0]
   for k in range(12):
    candidate=v.copy();candidate[:free]+=step*2**(-k)
    candidate[3]=max(3.,candidate[3]);candidate[10]=max(2.5,candidate[10])
    candidate[14:]=initial+np.clip(candidate[14:]-initial,-limit,limit)
    if np.linalg.norm(loss(candidate))<np.linalg.norm(y):break
   else:break
   if np.linalg.norm(v-candidate)<.00001:break
   v=candidate
  print('RMS (px)',np.sqrt(np.mean(residual(v)**2)),v)
  return v
 v=solve(start,35,14)
 return solve(v,45,22)[14:].tolist()
if __name__=='__main__':fit()
