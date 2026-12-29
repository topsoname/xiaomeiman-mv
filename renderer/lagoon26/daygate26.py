"""Near wrists moving past the focal plane. Coordinates are registered at
the same 60 Hz as the projected scene in Seaframe; the shutter evaluates
subframes on a C1 curve through those samples."""
from paper import *
import throughhands as lake,horizonhands as palm,dayframe26 as cel,framehands as hand
import shutter,rangefinder
import rollingglass as rig
from reflection import density
from relay import pool
from softstop26 import e
from viewline import eased
rig1=rig.Assembly('Seaframe01','0f5be6c05965fd7f192273a4b9d385a7aef36bc7dbd9e8c7a23e66112be06b6b')
active=rig1
taper=(55.199,55.418)
port0=None
def drawn(v,t,j,pose,ops,sea,light):
 v.curve(ops,hand.CREAM)
 with v.at():
  v.clipshape(shape(*ops))
  cel.palm(v,t,j,pose[j],sea)
  ex,ey=pose[j].p(562.,594.)if j else pose[j].p(778.,451.)
  pool(v,ex,ey,177.,103.,P,light*.147)
  pool(v,337. if j else 889.,669. if j else 273.,176.,163.,0xffacd3eb,sea*.217)
 v.curve(ops,N,3.56)
 (palm.inkA,palm.inkB)[j](v)

def palms(v,t,x,y,r,pan):
 a=S(t,54.494,54.568)*(1.-S(t,*taper))
 if a<.001:return
 h,theta=rangefinder.camera(t)
 board=active.sample(t)
 pose=hand.pose(t)
 sea=S(t,54.664,54.986)
 light=S(t,54.776,55.152)
 if t<54.92:v.c.saveLayer(None,None)
 with density(v,a):
  with v.at():
   v.disc(x,y,r)
   settle=1.-S(t,54.883,55.108)
   for j,ops in enumerate(palm.finger_shapes(t)):
    dx,dy=(-.49,-.72*settle)if j else(-.37,-3.52*settle)
    matrix=rig.transform(board['lower' if j else 'upper'],430.,390.)
    with v.at():
     v.c.concat(matrix)
     with v.at(6.,592.,h/1254.,theta):
      v.c.translate(-627.+dx,-1254.+dy)
      drawn(v,t,j,pose,ops,sea,light)
 if t<54.92:
  lake.iris(v,t,True)
  v.c.restore()
shutter0=shutter.samples
def exposure(t):
 n,span=shutter0(t)
 if not 54.77<t<55.501:return n,span
 h=S(t,54.77,55.168)*(1.-S(t,55.382,55.501))
 return max(n,7 if h>.68 else 3),lerp(span,.485,h)
def install():
 cel.install()
 lake.hands=palms
 shutter.samples=exposure
