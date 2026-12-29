"""The camera has a projected bezel, an inner barrel and glass, at three distances.
Keep its horizon straight as the near field falls out of focus."""
from paper import *
import diopter as ref
from relay import tint,pool
from indicate import xy,keys
from math import log
import daybox
SHELL=0xff172747
def surfaces(t,base):
 pct=ref.run(t,14.85,16.051,.26)
 d=ref.run(t,14.994,15.995,.397)
 front=base*exp(log(1138./base)*pct)
 # The front glass subtends a much greater angle than the image it contains.
 # Transition to the focal plane once the outside of the pupil is clear.
 far=lerp(base/ref.s.SIGHT,1.,.90*d+.1*pct)
 return front,front,far,d
def edge(v,m,t):
 o=m(635.,759.8)
 a=m(678.41,759.8)-o
 b=m(635.,803.21)-o
 k=S(t,14.916,15.329)
 leave=1.-S(t,15.437,15.837)
 if k*leave<.003:return
 z=S(t,15.015,15.872)
 with v.at(o.real,o.imag,.01*abs(a),degrees(atan2(a.imag,a.real)),.01*abs(b)):
  # Knurling engraved into the dark metal resolves only on approach.
  f=k*leave
  with v.at(.0,.0,1.,-5.1+9.*z):
   for j in range(72):
    theta=j*5.
    major=j%6==0
    alpha=.32+.15*cos(radians(theta-45.))+.14*sin(radians(2.*theta+14.))
    v.line(*pt(.0,.0,109. if major else 113.69,theta),*pt(.0,.0,118.50,theta),
      0xfff2ede1,.911 if major else .61,f*alpha)
  # One soft reflection crossing a metal, separate from the glass.
  g=sk.GradientShader.MakeLinear([(-125.,-106.),(104.,97.)],
   [tint(0xff8dd4ff,.42*f),tint(0xffe8f8ff,.22*f),tint(0xff60a4f5,.03*f),tint(0xffffbb61,.25*f),tint(0xfff9e0ad,.12*f)],
   [.0,.204,.476,.731,1.])
  p=sk.Paint(pm(WH,1.,20.))
  p.setShader(g)
  v.c.drawCircle(.0,.0,111.9,p)
  v.arc(.0,.0,104.,161.+z*43.,59.,0xffcfefff,.83,.74*f)
  v.arc(.0,.0,104.,18.-z*28.,56.,0xffffcd7a,1.,f*.77)
  v.arc(.0,.0,119.,19.-z*19.,43.,0xffffda96,1.42,f*.57)
def bevel(m,v,x,y,rx,ry,r,col,*par,**kw):
 if x==635. and y==759.8 and 14.814<v.t<16.103:
  approach=S(v.t,15.095,15.768)
  if m.z in (432.,447.,457.):
   fillet={432.:.032,447.:.049,457.:.01}[m.z]
   rx*=1.-fillet*approach
   ry*=1.-fillet*approach
   col=mix(col,0xff779ac5,approach*(.843 if m.z!=457. else .37))
  if m.z in (429.,438.,453.):
   col=mix(col,0xff294671,approach*.32)
  item=old_ellipse(m,v,x,y,rx,ry,r,col,*par,**kw)
  if m.z==459.:edge(v,m,v.t)
  return item
 return old_ellipse(m,v,x,y,rx,ry,r,col,*par,**kw)
def veil(v,r,t,k):
 if k<.003:return
 with v.at(.0,.0,r*.01):
  v.disc(.0,.0,100.)
  u=ref.run(t,14.704,15.89,.36)
  g=sk.Paint(pm(WH))
  p=sk.GradientShader.MakeRadial((0.,0.),100.,[tint(SHELL,0.),tint(SHELL,.016*k),tint(N,.142*k),tint(D,.39*k),tint(D,.57*k)],[0.,.622,.835,.97,1.])
  g.setShader(p);v.c.drawCircle(.0,.0,102.,g)
  with v.at(.0,.0,1.,-37.+24.*u):
   y=-67.-22.*u
   v.curve([(-79.,y+19.),(-69.,y-6.,-25.,y-26.,12.,y-18.),
      (24.,y-16.,39.,y-9.,48.,y-2.),(23.,y-9.,2.,y-9.,-21.,y-4.),
      (-51.,y+2.,-69.,y+17.,-77.,y+24.),(-79.,y+23.,-79.,y+21.,-79.,y+19.),()],WH,0.,.244*k)
  a=207.+63.*u
  v.arc(.0,.0,90.8,a,39.,0xffe9f8ff,1.81,.83*k)
  v.arc(.0,.0,90.8,a+45.,6.,WH,1.71,.93*k)
  v.arc(.0,.0,94.6,30.-27.*u,59.,0xff82c8ff,2.067,.66*k)
  v.arc(.0,.0,96.8,57.-27.*u,19.8,0xffc7ecff,1.05,.77*k)
  v.arc(.0,.0,95.,147.-16.*u,17.,L,1.21,.55*k)
def landscape(v,t,r,far,d,front):
 with v.at():
  v.disc(.0,.0,r)
  with v.at(.0,.0,far):
   v.c.translate(-lerp(1016.,960.,d)-48.*event(t,14.83,.976),-lerp(523.,540.,d))
   ref.sea.scenery(v,ref.sea.Bay(t))
  veil(v,r,t,S(t,14.677,14.989)*(1.-S(t,15.423,15.956)))
def install():
 if getattr(daybox,'_enamel',False):return
 ref.install()
 global old_ellipse
 old_ellipse=daybox.ellipse
 daybox._enamel=True
 ref.curve_of_glass=veil
 ref.landscape=landscape
 ref.surfaces=surfaces
 daybox.ellipse=bevel
