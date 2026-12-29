"""Raise the camera in one movement, press the red button, then
stay at the finder through the intervening note. The reflection and
the expanding image use the same view of the same instant."""
from paper import *
from acting_curves import Curve as K
from indicate import keys,xy,turn
from stagebody import local
from sunroad import Bay,scenery
import glass_view as lens, daylight

START=15.086
SPAN=1.011
SIGHT=306.
PRESS=14.54
BARREL=K(14.31,0.,14.406,.0,14.493,4.357,PRESS,5.1,15.112,5.1,15.538,3.68,16.484,3.68)
LIFT=K(12.592,.0,12.84,4.31,13.26,5.122,13.913,7.6,14.128,10.34,14.233,9.84,14.402,.0)
IMAGE=K(PRESS,15.214,14.62,15.362,14.886,15.881,15.137,16.097)
def glass(v,q):
 t=v.t
 f=S(q.emulsion,15.214,15.83)
 if f<=.0:return
 with v.at(*xy(lens.point(q.box(lens.SCOPE)))):
  r=lens.scale(q)
  v.disc(.0,.0,r)
  if f<1.:v.c.saveLayerAlpha(None,round(255.*f))
  with v.at(.0,.0,r/SIGHT):
   v.c.translate(-1016.,-523.)
   scenery(v,Bay(t))
  if f<1.:v.end()

# Keep the lettering legible as the sweep leaves. The sun behind the hair
# tracks a little later, leaving a narrow channel beside the last glyph.
TRACK=K(12.592,.0,12.851,.144,13.282,.49,13.692,.779,14.142,1.)
FRAME=K(12.592,.846,12.821,.897,13.384,1.072,13.833,1.59,14.223,1.91)
class Pose:
 def __init__(self,t):
  self.t=t
  travel=1.-S(t,12.592,12.798)
  # Resolve the elbows all the way to the finder on the first lift.
  q=self.q=daylight.Stage(t,travel,S(t,12.598,13.76))
  q.drop=BARREL(t)
  q.pad=q.drop-LIFT(t)
  if t>PRESS:q.emulsion=IMAGE(t)
  w=lens.point(q.box(lens.SCOPE))
  a,k=q.camera
  u=S(t,12.659,14.095)
  z=FRAME(t)
  ref=(a+k*w).imag
  y=lerp(ref,657.73-119.73*S(t,12.627,13.866),S(t,12.592,12.641))
  cx=lerp((a+k*w).real,960.,TRACK(t))
  pos=complex(cx,y)-z*w
  self.h=pos;self.k=z;self.focus=complex(cx,y)
  self.orb=(lerp(1416.,960.,u),lerp(407.,546.,u),lerp(434.,520.+119.*(z-1.105),u))
  self.pad=pos+z*lens.point(q.box(local(538.24,649.18+q.drop,409.)))
def marks(v,p):
 z=p.pad
 u=p.t-PRESS
 if not(-.031<u<.522):return
 a=S(u,-.018,.057)*(1.-S(u,.298,.504))
 if a<=.0:return
 anchor=z-7.-18.j;alpha=(-71.,-39.,-12.);base=43.;col=P
 for i,theta in enumerate(alpha):
  h=u-i*.012
  f=1.-(1.-S(h,-.018,.157))**2
  g=S(h,.227,.477)
  if f<=g:continue
  k=turn(theta+.47*f)
  ll=56.+27.*(i==1)
  x=base+10.*f+6.6*g
  lo=anchor+k*(x+ll*g)
  hi=anchor+k*(x+ll*f)
  w=12.4+1.6*event(u,-.018,.278)
  v.line(*xy(lo),*xy(hi),N,w+4.87,a)
  v.line(*xy(lo),*xy(hi),col,w,a)
 k=event(u,-.017,.386)
 if k>.0:
  star=z+28.-4.j
  v.star(*xy(star),24.11*k,N,1.,4.+14.*u,1.193)
  v.star(*xy(star),19.41*k,P,1.,4.+14.*u,1.193)

def opening(v):
 t=v.t
 if t>=START+SPAN:return scenery(v,Bay(t))
 p=Pose(t)
 if t<13.896:lens.shorebreak(v,t,p.orb)
 else:
  v.all(U)
  v.dot(*p.orb,C)
 with v.at(*xy(p.h),p.k):
  lens.sunhands.act(v,p.q)
  lens.glass(v,p.q)
 marks(v,p)
 if t<=START:return
 d=res(t,START,START+SPAN)
 z0=lens.scale(p.q)*p.k
 expand=.826*S(d)+.174*S(d,.0,.795)
 g=S(d,.0,.836)
 z=lerp(z0/SIGHT,1.,g)
 x,y=960.,lerp(p.focus.imag,540.,g)
 edge=lerp(z0,1114.,expand)
 with v.at(x,y):
  v.disc(0.,0.,edge)
  with v.at(.0,.0,z):
   v.c.translate(-lerp(1016.,960.,g),-lerp(523.,540.,g))
   scenery(v,Bay(t))
 if d<.88:v.dot(x,y,edge+2.,N,S(d,.0,.046)*(1.-S(d,.42,.88)),4.)
