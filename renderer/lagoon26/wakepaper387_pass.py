"""The dog, photograph 03, leaves the frame before the moon opens.
Only the outbound phase of its existing camera-space motion is retimed.
The helical centre motion and the other five pictures retain their clocks.
"""
from functools import wraps
import album
from paper import S
START=171.79
ROUTE=album.ROUTES[2]
def retime(old,u,cast):
 if cast is None:return old
 n=(u+START)*60.
 begin,end,extra,force,gust,angle=cast
 if not begin<n<10449.:return old
 _,_,_,_,dx,dy,lo,hi=ROUTE
 phase=(n-begin)/(end-begin)
 a=album.outside((u-lo)/(hi-lo))
 b=album.outside(phase)
 # The acceleration is still derived from the album. Leave the actor
 # behind the frame until its original corner has also cleared.
 seal=1.-S(n,10438.,10448.)
 v=(b-a)*seal
 easing=S(phase,.0,1.03)
 puff=easing*(1.-S(phase,.83,1.27))*seal
 # Recede in perspective and let the lower corner catch the current.
 x,y=old.point()
 z=old.z+193.*v+extra*puff
 cx=(x-960.)+dx*v+force*puff
 cy=(y-540.)+dy*v+gust*puff
 yaw=old.yaw-7.7*v-angle*puff
 pitch=old.pitch-11.*v+angle*.18*puff
 roll=old.roll+5.4*v+angle*.35*puff
 return album.Slide(2,cx*z/album.F,cy*z/album.F,z,340.,yaw,pitch,roll,footprint=old.footprint)
# Let the bright dog linger for the 'world' word. As the lower-left
# whale stirs, it glides away with the top and bottom pictures on its
# side. At the rider's first sharp exposure the right field is clear.
EXIT=(10383.75,10418.05,164.,-12.,12.,4.2)
def install():
 old=album.pose
 if hasattr(old,'_camera387'):return
 @wraps(old)
 def pose(n,u):
  m=old(n,u)
  if n==2:return retime(m,u,EXIT)
  return m
 pose._camera387=old
 album.pose=pose
