"""From the lathed Blender profile to two restrained cel strokes.
Read the projected strength before any overlay, on a 120 Hz clock.
"""
import numpy as np
from functools import wraps
from dataclasses import dataclass
from math import pi
from paper import S,polygon,sk
import seaglass
import starwell
from bevel163_field import radiance
import wick163
def sense(t):
    u=t*120.-15744.
    if u<.0 or u>=186.:return None
    j=int(u);k=u-j
    h=S(u,0.,5.)*(1.-S(u,175.,185.75))
    if h<.001:return None
    return (radiance[j]*(1.-k)+radiance[j+1]*k)*h
@dataclass(frozen=True)
class Grade:
    gold:int=0xffffbd60
    body:float=.95
    edge:float=.88
    cream:float=.91
    rear:float=.61
    cutoff:float=.036
    delay:float=0.
    soften:float=0.
    power:float=.92
    tint:int=0xffffe3a7
    warmth:float=.56
    cool:int=0xff4473bd
    line:float=.28
    follow:float=.0
# Number 11, glint held for a fraction of a beat through the far wall.
cfg=Grade(gold=0xffffe292,delay=.031,body=1.23,edge=.24,warmth=.76,
          power=.64,soften=.021,follow=.33,rear=.31,cream=.73,line=0.,tint=0xffffed91,cutoff=.01)
arc=np.linspace(.0,pi,181)
def line(v,p,q,col,a):
 if a<=.002:return
 b=sk.Paint(Color=col,AntiAlias=True)
 b.setAlphaf(min(1.,float(a)))
 v.c.drawPath(polygon(np.vstack((p,q[::-1]))),b)
def ink(v,m,u,vv,col,a,lane,back=False):
 if a<.004 or lane.max()*a<.004:return
 b=sk.Paint(AntiAlias=True)
 pts=[tuple(x) for x in m.hoop(-218.,np.array([pi,.0]),-12. if back else 19.)]
 n=np.linspace(.0,1.,69)
 # The edge is parameterised in azimuth, but the paint lives in image space.
 s=np.interp(np.arccos(n*2.-1.),arc,lane)
 alpha=np.rint(np.clip(s*a*255.,0.,255.)).astype(np.int64)
 cc=(col&0xffffff)+(alpha<<24)
 b.setShader(sk.GradientShader.MakeLinear(pts,cc.tolist(),n.tolist()))
 v.c.drawPath(polygon(np.vstack((u,vv[::-1]))),b)
def rise(x,c):
 return np.clip((x-c.cutoff)/(1.-c.cutoff),0.,1.)**c.power
def response(t,c):
 low=sense(t-c.delay)
 if low is None:return
 x=low
 if c.soften:
  l=sense(t-c.delay-c.soften);r=sense(t-c.delay+c.soften)
  x=.50*low
  if l is not None:x+=.25*l
  if r is not None:x+=.25*r
 x*=S(t*60.,7872.1,7875.7)*(1.-S(t*60.,7960.8,7964.76))
 return x
def trace(v,m,x,front,c):
 a=arc if front else -arc
 lo=m.hoop(-218.,a,-12.)
 hi=m.hoop(-218.,a,19.)
 step=m.axis(0.,m.k)
 if front:
  h=rise(x[0],c);k=rise(x[1],c);f=rise(x[2],c)
  b=.18*h+.59*k+.23*f
  c0=hi+2.66*step;c1=hi+21.6*step
  ink(v,m,c0,c1,c.gold,c.body,b)
  # A soft gold in the thickness, a lighter meniscus and the fine reflected line.
  z=hi+16.1*step
  line(v,z,z+step*(4.4*f*c.line)[:,None],c.cool,.55*max(f))
  p=hi+step*(4.9+6.8*c.follow*(f-h))[:,None]
  ink(v,m,p-2.06*step,p+step*(3.2*h+1.)[:,None],0xffffefb5,c.edge,h)
  z=hi+step*(5.65+6.1*c.follow*(f-h))[:,None]
  line(v,z,z+step*(3.85*h**1.16)[:,None],0xfffffcdf,c.cream*max(h))
  ink(v,m,.78*lo+.22*hi,.34*lo+.66*hi,c.tint,c.warmth,h)
 elif c.rear:
  k=rise(x[3],c)
  ink(v,m,lo+2.*step,lo+8.81*step,c.gold,c.rear,k,True)
  line(v,lo+2.*step,lo+step*(2.+3.9*k)[:,None],0xfffff7d1,c.rear*max(k))
def bind():
 old=seaglass.rim
 if getattr(old,'_foilglass',False):return
 @wraps(old)
 def rim(v,m,front,night):
  old(v,m,front,night)
  t=v.t
  if not night or cfg is None or t*60.<7872. or t*60.>7965.:return
  x=response(t,cfg)
  if x is not None and np.max(x)>.014:trace(v,m,x,front,cfg)
 rim._foilglass=True
 seaglass.rim=rim
def install():
 wick163.install()
 bind()
