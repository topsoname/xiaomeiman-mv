"""One continuous optical pass. The cloud bank is furthest from the lens,
the view through the pupil widens with the approaching front element."""
from paper import *
import sunfinder as s
import sunroad as sea
import shutter
from indicate import xy,keys
from relay import pool,tint,ray
import relay, math
from math import log
MODE=1
T0=14.828; T1=16.096
def run(t,a,b,r=.27):
 # Integrate a raised-cosine velocity with a soft landing.
 q=res(t,a,b)
 if q<r:return (.5*q-.5*r/pi*sin(pi*q/r))/(1.-r)
 if q<=1.-r:return (q-.5*r)/(1.-r)
 q=1.-q
 return 1.-(.5*q-.5*r/pi*sin(pi*q/r))/(1.-r)
def surfaces(t,base):
 pct=run(t,T0,T1,.302)
 d=S(t,T0+.09,T1-.081)
 if MODE==1:
  front=base*exp(log(1133./base)*pct)
  far=lerp(base/s.SIGHT,1.,.82*d+.18*pct)
  case=front
 else:
  front=base+(1122.-base)*(.56*S(t,15.141,T1)+.44*pct)
  case=base*exp(log(2.9)*S(t,T0+.01,15.714))
  far=lerp(base/s.SIGHT,1.,S(t,14.971,15.968))
 return front,case,far,d
def curve_of_glass(v,r,t,k):
 # All bright edges are reflections of the same light on the convex glass.
 # The reflection moves independently from the rising sun below.
 if k<.003:return
 with v.at(.0,.0,r*.01):
  v.disc(.0,.0,99.97)
  g=sk.Paint(pm(WH))
  p=sk.GradientShader.MakeRadial((0.,0.),100.,[tint(N,0.),tint(N,.009*k),tint(N,.178*k),tint(D,.49*k),tint(D,.71*k)],[0.,.642,.842,.97,1.])
  g.setShader(p);v.c.drawCircle(.0,.0,102.,g)
  leave=S(t,14.711,15.97)
  with v.at(.0,.0,1.,-37.+12.*leave):
   # A soft warm window on the upper crescent, reflected in the lower lip.
   z=-66.-21.*leave
   v.curve([(-82.,z+7.),(-63.,z-19.,-18.,z-31.,24.,z-22.),
      (41.,z-16.,52.,z-10.,57.,z-2.),(29.,z-9.,2.,z-9.,-21.,z-4.),
      (-51.,z+1.,-61.,z+15.,-73.,z+26.),(-80.,z+21.,-83.,z+13.,-82.,z+7.),()],WH,0.,.266*k)
  a=211.+58.*leave
  v.arc(.0,.0,90.8,a,38.,0xffe9f8ff,2.35,.82*k)
  v.arc(.0,.0,90.8,a+45.,6.,WH,1.94,.92*k)
  v.arc(.0,.0,94.6,30.-27.*leave,59.,0xff82c8ff,2.78,.66*k)
  v.arc(.0,.0,96.8,57.-27.*leave,19.8,0xffc7ecff,1.05,.77*k)
  v.arc(.0,.0,95.,147.-16.*leave,17.,L,1.21,.55*k)
def landscape(v,t,r,far,d,front):
 with v.at():
  v.disc(.0,.0,r)
  with v.at(.0,.0,far):
   v.c.translate(-lerp(1016.,960.,d),-lerp(523.,540.,d))
   sea.scenery(v,sea.Bay(t))
  ink=S(t,14.677,14.989)*(1.-S(t,15.483,15.971))
  curve_of_glass(v,r,t,ink)
def slide(v):
 t=v.t
 if t<T0-.199 or t>=T1:return original(v)
 p=s.Pose(t);q=p.q
 base=p.k*s.lens.scale(q);edge,case,far,d=surfaces(t,base)
 x=p.focus.real;y=lerp(p.focus.imag,540.,d)
 if edge<1104.:
  with v.at(x,y,case/base):
   v.c.translate(-p.focus.real,-p.focus.imag)
   if t<13.896:s.lens.shorebreak(v,t,p.orb)
   else:
    v.all(U);v.dot(*p.orb,C)
   with v.at(*xy(p.h),p.k):
    s.lens.sunhands.act(v,q)
    s.lens.glass(v,q)
   s.marks(v,p)
 if t<T0:return
 if MODE==1 and edge<1104.:return
 with v.at(x,y):
  landscape(v,t,edge,far,d,base)
  if MODE==2:
   f=S(t,14.975,15.272)*(1.-S(t,15.618,15.974))
   v.dot(.0,.0,edge+4.,N,f,8.)
   v.dot(.0,.0,edge+11.,C,f,6.)
   v.dot(.0,.0,edge+23.,N,f,14.)
def glint(v,q):
 if v.t>=T0:
  if MODE==1:
   r=s.lens.scale(q)
   edge,case,far,d=surfaces(v.t,r*1.91)
   with v.at(*xy(s.lens.point(q.box(s.lens.SCOPE)))):
    landscape(v,v.t,r,far*r/case,d,r)
  return
 old_glass(v,q)
 if v.t<=14.674:return
 with v.at(*xy(s.lens.point(q.box(s.lens.SCOPE)))):
  curve_of_glass(v,s.lens.scale(q),v.t,S(v.t,14.677,14.989))
def shutter_angle(t):
 if 14.88<t<15.181:return 5,.279
 if 15.181<=t<15.92:return 9,.296
 if 15.92<=t<16.097:return 5,.231
 return default_angle(t)
def install(edition=1):
 global MODE
 MODE=edition
 if getattr(s,'_diopter',False):return
 relay.install()
 s._diopter=True
 global original,old_glass,default_angle
 original=s.opening;old_glass=s.glass;default_angle=shutter.samples
 s.opening=slide;s.glass=glint
 shutter.samples=shutter_angle
