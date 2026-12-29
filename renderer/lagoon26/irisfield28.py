"""Retreat to the hand viewfinder and finish on the existing wink.
The easing curve is part screen travel, part change of angular size.
Restored lashes are always on the same pin as the incoming eyelid."""
import viewline as f,apricot26 as old
from paper import *
from dataclasses import dataclass
from math import log
def cruise(u,a,b):
 u=sat(u)
 vmax=1./(1.-.5*(a+b))
 if u<=a:
  x=u/a
  return vmax*a*(x**3-.5*x**4)
 if u>=1.-b:
  x=(1.-u)/b
  return 1.-vmax*b*(x**3-.5*x**4)
 return vmax*(u-.5*a)
def sizecurve(w0,w1,d,p):
 if p<=0.:return w0
 if p>=1.:return w1
 # A mixed arc length in screen pixels and stops. The velocity at
 # either end is zero; both its absolute and relative peaks are bounded.
 q0=w0+d*log(w0);q1=w1+d*log(w1);q=q0+(q1-q0)*p
 y=w0*(w1/w0)**p
 for _ in range(6):y-=(y+d*log(y)-q)/(1.+d/y)
 return y
base=f.flow

def mag(t,d,z):
 return z*(1.+d.glide*2.67*(1.-f.eased(t,d.zoomend-.17,52.482,.46,.412)))
def tracking(d,t,q):
 if t<51.18 or t>52.273:return base(d,t)
 x0,y0,w0,k0,z0=base(d,t)
 x,y,z,a=f.case(t)
 u=cruise((t-q.t0)/(q.t1-q.t0),q.a,q.b)
 v=cruise((t-q.approach)/(q.settle-q.approach),.473,.447)
 # From the large eye to the precise width of her smiling upper lid.
 w=sizecurve(f.scale(t)*872.,mag(t,d,z)*872.,q.d,u)/872.
 x=lerp(638.,x,v)
 y=lerp(540.,y,v)-7.33*sin(v*pi)
 g=S(t,51.18,51.253)*(1.-S(t,52.094,52.273))
 if g>.999999:return x,y,w,u,v
 return tuple(lerp(a,b,g)for a,b in zip((x0,y0,w0,k0,z0),(x,y,w,u,v)))
def lens(t,d,z,w,q):
 rested=mag(t,d,z)/z+.025*(1.-S(t,51.853,52.161))
 rr=max(1.,w/z/rested)
 # A smooth asymptote limits the weak initial impression of the hair.
 a=q.height-1.
 h=a*(rr-1.)/(a**2+(rr-1.)**2)**.5
 return rested*(1.+h*q.parallax)
def planes(v,t,d,bx,by,w,q):
 if t<51.608 or t>=52.322:return old.planes(v,t,d,bx,by,w)
 x,y,z,a=f.case(t)
 delta=q.breath*(1.-S(t,51.947,52.237))
 extra=lens(t,d,z,w,q)
 opacity=d.breath(t+delta)
 if opacity<.0005:return
 m=S(t,51.749,51.887)*(1.-S(t,51.935,52.282))
 # Prevent the new lashes from drawing across their supersized shadow.
 opacity*=1.-m*(.43+.24*q.parallax)*S(w/z/extra,1.071,1.979)
 alpha=round(255*opacity)
 if alpha<1:return
 soft=S(t,51.713,51.856)*(1.-S(t,51.924,52.283))
 with v.at():
  v.c.saveLayerAlpha(None,alpha)
  with v.at(bx,by,extra):
   v.c.translate(-x,-y)
   f.stage.framegirl(v,res(t,f.WINK,f.WINK+f.DURATION))
  radius=d.radial(t+.947*delta)*lerp(1.,q.shoulder,soft)
  with v.at(bx-216.+76.*soft,by-142.+82.*soft,.853,0.,1.18):
   f.brush(v,.0,.0,radius-211.,316.+14.*soft)
  a,b=d.delay
  s=S(t,q.draw,b-.182*q.breath)
  if s<1.:
   with v.at(bx,by,w,0.,w*.733):
    f.brush(v,.0,19.,d.guard*552.*(1.-s)-s*176.,177.,True)
  v.c.restore()
def tune(q):
 def act(v,t,d):
  amt=1.-q.opacity*old.e(t,51.788,51.89,52.064)
  if amt>.999:return old.previous(v,t,d)
  with f.density(v,amt):old.previous(v,t,d)
 f.makesmile=act
 f.flow=lambda d,t:tracking(d,t,q)
 f.planes=lambda v,t,d,x,y,w:planes(v,t,d,x,y,w,q)

@dataclass(frozen=True)
class Lens:
 t0:float=51.279
 t1:float=52.037
 d:float=603.
 a:float=.529
 b:float=.342
 approach:float=51.421
 settle:float=51.927
 breath:float=.124
 parallax:float=.855
 shoulder:float=.842
 draw:float=51.932
 opacity:float=.158
 height:float=1.795
def exposure(t):
 m,fraction=prev(t)
 if 51.26<t<52.191:
  # Open a little while the same ink edge crosses the display.
  h=S(t,51.264,51.541)*(1.-S(t,51.793,52.058))
  m=max(m,7 if h>.317 else 3)
  fraction=max(fraction,lerp(.141,.386,h))
 return m,fraction
def install():
 import shutter
 global prev
 if getattr(f,'_irisfield28',False):return
 f._irisfield28=True
 prev=shutter.samples
 shutter.samples=exposure
 tune(Lens())
