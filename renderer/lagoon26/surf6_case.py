"""The same drawing of the camera, edge-on and in perspective.
The illustration of the body, the top plate and the shutter all share
the physical origin of the spring. Keep the scarlet shutter readable.
"""
from paper import *
from relay import pool,tint,ray
from surf6_glass import ramp,advance,START,MARK,END
import shorefocus as shore, catchlight, releaser as cam
def tap(t):return event(t,185.492,.208)
def active(t):return START<=t<END
def enamel(v,t):
 settle=S(t,181.867,182.223)
 swing=S(t,181.803,182.503)
 move=advance(t)
 click=tap(t)
 # Finder window. It looks through to the sky; reflected light shifts
 # independently of the sky as we come around to the right of the case.
 with v.at(214.,-136.):
  v.clip(-44.,-20.5,88.,41.,2.)
  v.sq(.0,.0,88.,41.,L)
  ramp(v,-44.,-21.,88.,42.,[(-14.,-20.),(4.,20.)],
   [tint(J,.65),tint(WH,.05),tint(0xfffff0cb,.489)],[.0,.618,1.])
  with v.at(68.-81.*swing+41.*move,.0,1.,23.-7.3*move):
   v.sq(.0,.0,14.,88.,WH,a=.532)
   v.sq(13.3,.0,3.7,88.,WH,a=.466)
  v.line(-42.,-19.,43.,-19.,N,3.1,.272)
 # Camera pilot, flash and two tiny enamel glints. Same order as the
 # start of the film, with a considerably gentler light on the cat.
 x,y=-255.,-135.
 shimmer=event(t,182.772,.612)*.47+event(t,184.882,.215)*.56
 with v.at(x,y):
  v.arc(.0,.0,15.3,194.,68.,0xffffd9aa,2.32,.84*settle)
  v.arc(.0,.0,16.7,46.,76.,0xffc03629,2.47,.592*settle)
  if click+shimmer>.001:
   pool(v,0.,0.,33.+24.*click,32.+21.*click,0xffffa244,.652*(click+shimmer))
   v.dot(0.,0.,12.3,P,shimmer+.94*click)
   v.dot(.0,.0,7.79,WH,shimmer*.847+click)
   if click>.0:ray(v,.0,.0,18.4*click,click*.756,-9.4,.78)
 v.arc(-196.,-134.,8.3,204.,66.,L,1.67,.578*settle)
 with v.at():
  v.clip(-322.,-82.,131.,233.)
  for j in range(4):
   v.line(-261.+15.*j,-28.,-261.+15.*j,56.,L,2.6,.416*settle)

def casing(v,f):
 _body(v,f)
 if not active(v.t):return
 with v.at():
  f.apply(v,.0)
  enamel(v,v.t)
 # Cast the knobs onto the actual top, not over the outlines of the
 # front or beyond the upper edge of the metalwork.
 k=S(f.setup.tilt,.5,11.58)
 if k<.001:return
 with v.at():
  v.clipshape(f.mask)
  v.clipshape(f.surface(cam.BODY,-14.),True)
  for x,z,r in ((-223.,cam.RELEASE,42.5),(-110.,-55.,37.5),(239.,-55.,47.5)):
   pts=f.lathe(x-6.,-193.,z+13.,r+2.65)
   v.path(cam.contour(pts),0xffab824f,0.,.285*k)
   pts=f.lathe(x-1.6,-193.,z+3.3,r+1.74)
   v.path(cam.contour(pts),0xff715c65,0.,.238*k)
def release(v,f,press):
 if not active(v.t):return _cap(v,f,press)
 t=v.t
 up=-225.+13.*press
 lower=-205.
 z=cam.RELEASE
 x=-223.
 disc=cam.contour(f.lathe(x,up,z,32.5))
 body=cam.contour(f.lathe(x,up,z,32.5)+f.lathe(x,lower,z,32.5))
 skymix=S(f.setup.tilt,.15,11.)
 rim=5.91-4.08*press
 shade=event(t,182.837,.613)
 v.path(body,C,rim)
 v.path(body,R)
 with v.at():
  v.clipshape(body)
  with v.at(*f.xy(x,(up+lower)*.5,z)):
   ramp(v,-51.,-52.,102.,104.,[(-37.,5.),(37.,-2.)],
     [tint(0xffbf352d,.496),tint(R,.079),tint(0xffffae6c,.223),tint(R,.0),tint(0xffc32929,.412)],
     [.0,.21,.666,.834,1.])
  # The thin highlight wraps round the button. Even in the profile
  # drawing its lower edge remains above the navy release mount.
  r=32.65
  b=[f.xy(x+r*cos(tau*i/70),lower-.67,z+r*sin(tau*i/70))for i in range(1,36)]
  edge=sk.Path()
  edge.moveTo(*b[0])
  for p in b[1:]:edge.lineTo(*p)
  v.path(edge,0xffcb3f36,2.45,.59)
 v.path(disc,0xffffc59f,0.,skymix)
 v.path(cam.contour(f.lathe(x,up,z,29.6)),R,0.,skymix)
 k=shade+.35*event(t,184.803,.244)+tap(t)*.34
 if k>.001:
  c=f.vec(x+22.,up,z+17.)
  pool(v,c.real,c.imag,34.1,20.,P,.392*k)
  ray(v,c.real,c.imag,8.41*k,.837*k,-11.,.92)

_wheel=cam.wheel
def wheel(v,f,x,r,top):
 _wheel(v,f,x,r,top)
 if not active(v.t):return
 # The cool rolled edge remains visible across the brief interval
 # when the rising pads move behind the focusing wheel.
 k=S(v.t,181.869,182.318)*(1.-S(f.setup.tilt,.0,4.7))
 if k>.001:
  a,b=f.xy(x-r*.894,top+.67,-55.)
  h,j=f.xy(x+r*.894,top+.67,-55.)
  v.line(a,b,h,j,L,1.63,.693*k)
def wide_body(v,*args,**kwargs):
 if not START<=v.t<MARK+catchlight.FLAT:return _case(v,*args,**kwargs)
 f=cam.Finder(cam.Stage(0.,0.,1.,.0,.0,.0,.0))
 with v.at(-223.,-211.):
  cam.body(v,f)
  cam.wheel(v,f,-110.,37.5,-210.5)
  cam.wheel(v,f,239.,47.5,-210.5)
  cam.seat(v,f)
  cam.cap(v,f,.0)
def wide_kitten(v,u):
 if not START<=v.t<MARK+catchlight.FLAT:return _cat(v,u)
 shore.see(v,u)
def slant(v,t):
 if not catchlight.FLAT<=t<catchlight.STARTMOVE:return _slant(v,t)
 # At zero tilt both renderers now agree. Avoid the old four-frame
 # dissolve between a rectangular and a cylindrical button.
 f=cam.Finder(catchlight.rig(t))
 catchlight.weather(v,t)
 catchlight.press(v,f,t,1)
 catchlight.marks(v,t)
 catchlight.phrase(v,t)
 catchlight.chime(v,t)
_body=cam.body
_cap=cam.cap
_case=shore.camera_case
_cat=shore.kitten
_slant=catchlight.draw
_phrase=catchlight.phrase
def phrase(v,t):
 if not catchlight.FLAT<=t<-.011:return _phrase(v,t)
 # The two cues originally shared a small patch of blue sky for four
 # frames. Clear the upper line before its successor moves up.
 u=t+2.687
 a=S(t,-.117,-.009)
 b=S(t,-.247,-.117)
 v.sing('so',351.-44.*b,292.,135,N,'m700',1.29,0,2,how='bloom',a=1.-b)
 v.sing('so',506.-103.*a,517,158,N,'m900',1.12,2,6,how='hit',lead=.216,a=1.-a)
 v.flower(591.-72.*b,277.,46.*(1.-b),R,C,u*52.)
 v.sing('keep',350.,315.,125,N,'m700',1.19,0,2,how='rise',lead=(.137,.149),amplitude=.648)
 v.sing('keep',394.,547.,178,N,'m900',1.15,2,4,how='hit',lead=(.146,.189))
def install():
 if getattr(cam,'_surf6_case',False):return
 cam._surf6_case=True
 cam.body=casing
 cam.cap=release
 cam.wheel=wheel
 shore.camera_case=wide_body
 shore.kitten=wide_kitten
 catchlight.draw=slant
 catchlight.phrase=phrase
