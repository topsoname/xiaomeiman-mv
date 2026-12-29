"""Seat of the spring on the top plate. Re-project the four small cushions
onto the slanted disc; let the penumbra spread as the wrist lifts.
"""
from paper import S,sk
from capsole import Foot
import releaser as mount
from relay import pool
from surf6_paw import Travel
from surf6_glass import MARK
SUN=0xff83303e
BERRY=0xff803143
AMOUNT=.858
def plane(f,y):
 a=f.A
 b=a[:,3]+y*a[:,1]
 return sk.Matrix.MakeAll(a[0,0],a[0,2],b[0],a[1,0],a[1,2],b[1],a[2,0],a[2,2],b[2])
def release(v,f,press):
 base(v,f,press)
 t=v.t
 if not 184.768<t<185.893:return
 r=Travel(t-MARK)
 strength=AMOUNT*S(t,184.77,184.877)*(1.-S(t,185.744,185.882))
 y=-225.+13.*press
 gap=max(0.,r.gap)
 if strength<.002 or gap>42.:return
 weight=strength*(1.-S(gap,1.,42.))
 up=mount.contour(f.lathe(-223.,y,mount.RELEASE,32.46))
 points=Foot(r).lowest()
 with v.at():
  v.clipshape(up)
  v.c.concat(plane(f,y))
  x=r.x-.71*gap
  z=r.z+.47*gap
  b=.262*weight
  pool(v,x,z,62.+gap*.31,46.+gap*.61,SUN,b)
  for k,(xx,yy,zz)in enumerate(points):
   air=max(0.,y-yy)
   k=weight*(1.-S(air,.23,26.))
   pool(v,xx-.71*air,zz+.47*air,22.6+.439*air,27.5+.541*air,BERRY,.445*k)
   pool(v,xx,zz,16.,19.,BERRY,.315*k)
def install():
 global base
 if getattr(mount,'_contact27',False):return
 mount._contact27=True
 base=mount.cap
 mount.cap=release
