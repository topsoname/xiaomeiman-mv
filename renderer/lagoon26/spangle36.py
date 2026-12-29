"""Light from the hoop. Project one moving lamp in each of the original
irises. Keep every reflection inside the ink, including partly lifted lids."""
from paper import *
from pathlib import Path
from dataclasses import dataclass,replace
import hashlib,json,numpy as np,math
from functools import lru_cache
import toward36 as cat
import haberdashery as h, pinwhorl as rim,spool,harbour
import shore9_enamel as clip
from indicate import turn,xy
from cmath import phase

@dataclass(frozen=True)
class Key:
 glass:float=.81
 amber:float=.64
 soft:float=.148
 wide:float=.932
 limb:float=.72
 line:float=.72
 star:float=.846
 echo:float=.46
 tint:int=0xfffee6b8
 def tweak(self,**kw):return replace(self,**kw)
base=Key()
design=base
@lru_cache(1)
def beams():
 d=Path(__file__).resolve().parent/'blender'
 file=d/'Thimble01-lights.npz'
 assert hashlib.sha256(file.read_bytes()).hexdigest()=='04f91709c5aa60b1883d64009bd1b188a9c8f67254f880ff7b20defd4e928dba'
 with np.load(file,allow_pickle=False)as k:
  return k['eye'].copy(),k['petals'].copy()
@lru_cache(7)
def sample(f):
 pos=min((7449-7352)*4-.000001,max(.0,(f-7352.)*4.))
 j=int(pos);u=pos-j
 return tuple(x[j]*(1.-u)+x[j+1]*u for x in beams())
def upper(a,x):
 # Original left and right glints are mirrored by the local socket.
 shut=S(a,.69,.0)
 y=3.54*(1.-a)+.37
 d=11.59+1.38*a
 g=2.04+10.4*a
 c=(-d,-d+.68+4.6*shut,d-.95-4.6*shut,d+.27)
 lo,hi=.0,1.
 for j in range(15):
  t=(lo+hi)*.5
  u=1.-t
  px=u**3*c[0]+3*u*t*(u*c[1]+t*c[2])+t**3*c[3]
  if px<x:lo=t
  else:hi=t
 return y+u**3*1.18-3*u*t*((1.21-.01*t)*g)-t**3*.99*shut
def floor(a,x,rx,ry):
 return max(upper(a,x+rx*dx)+ry*dy for dx,dy in arc)
arc=tuple((sin(i*math.pi/16),cos(i*math.pi/16))for i in range(-8,9))
class Window:
 def __init__(self,v,s,g,d):
  self.v=v;self.s=s;self.q=g;self.d=d;self.root=None
 def __getattr__(self,k):return getattr(self.v,k)
 def oval(self,x,y,w,b,c,a=1.,sw=0.):
  s=self.s;d=self.d
  v=self.v
  if c==h.INK:self.root=(x,y)
  elif c==h.GLOW and self.root is not None:
   f=v.t*60.
   strength=S(f,7367.,7376.5)*(1.-S(f,7421.,7424.6))
   if strength<.001:return v.oval(x,y,w,b,c,a,sw)
   p,q=self.root
   fx,fy,_,_,distance=sample(f)[0][int(s>0.)]
   m=sat((self.q.left if s<.0 else self.q.right))
   if m<.41:m*=S(m,.159,.41)
   warm=S(f,7372.5,7383.)*(1.-S(f,7387.,7407.))+event(f,7397.4,26.)*.63
   if (x-p)*s>.0:
    # Preserve a margin with the ink. An unmodified ellipse would lose
    # the upper-right arc when the kitten looks up and to the right.
    size=S(m,.355,.865)*(1.-.135*S(f,7401.,7420.))
    if size<.07:return
    weight=d.glass*strength
    x=lerp(x,p+s*float(fx)*.622,weight)
    y=lerp(y,q+float(fy)*.75,weight)
    w*=size*d.wide;b*=size*d.wide
    y=max(y,floor(m,x,.5*w,.5*b)+.435)
    cover=S(m,.381,.64)
    if d.soft>.001:
     v.oval(x-.28*s,y+.15,w*1.38,b*1.32,d.tint,d.soft*strength*.31*warm*cover)
    c=mix(c,d.tint,d.amber*warm*.69)
    v.oval(x,y,w,b,c,a*cover)
    if d.amber>.001:
     v.oval(x+.31*s,y-.43,w*.613,b*.644,WH,a*cover*d.amber*warm)
    return
   # Second pinpoint is the fixed skylight. Let it fade before the lid
   # would cut a notch out of it. Both points remain distinct at phone size.
   f1=S(m,.503,.814)
   if f1<.077:return
   w*=f1;b*=f1
   c=mix(c,0xffffcba3,d.echo*warm)
   y=max(y,floor(m,x,.48*w,.48*b)+.256)
  return v.oval(x,y,w,b,c,a,sw)

def lip(draw,v,m,wide):
 f=v.t*60.
 if not 7352.<f<7424.72 or m>.294:return draw(v,m,wide)
 # Close through a solid little crescent instead of dissolving a dark
 # bowl over the ivory face. Its upper corners tuck under the W stroke.
 opening=S(m,.067,.291)
 w=(42.2+1.93*m)*wide
 if opening<.00001:return draw(v,.0,w/42.2)
 r=29.+3.*m
 d=3.+(4.+61.*m)*(1.-(1.-opening)**1.44)**.471
 with v.at():
  # The contact line belongs to the heavier under-edge of the smile,
  # even at sub-frame times. Fill downward from inside that ink.
  lower=shape((w,-5.55),(w+.8,5.65,17.,16.65,.0,2.65),
              (-15.5,16.65,-w,7.15,-w,-4.35),(-w,52.),(w,52.),())
  v.clipshape(lower)
  b=shape((-r,6.),(-17.,5.,-6.,4.,.0,-.8),
          (8.2,5.,19.3,7.,r,6.),(.842*r,5.+d*.5,.429*r,d,.0,d),
          (-.434*r,d,-.839*r,4.+d*.5,-r,6.),())
  v.path(b,h.INK)
  v.clipshape(b)
  v.curve([(-30.1,8.),(-13.,6.,-9.,7.,.0,2.),
     (10.,7.,16.,7.,29.,8.),(25.,.61*d+1.,12.4,d-5.,.0,d-5.),
     (-12.,d-5.,-23.,.68*d,-30.1,8.)],h.ACC,0.,S(d,8.5,13.3))
 draw(v,.0,w/42.2)

def install():
 if getattr(h,'_spangle36',False):return
 cat.install()
 h._spangle36=True
 class Watch(h.Head):
  def eye(self,v,s,level):
   f=v.t*60.
   if design and 7367.<f<7424.7:v=Window(v,s,self.q,design)
   return super().eye(v,s,level)
 h.Head=Watch
 prior=harbour.line
 def closing(v,m,wide=1.):
  if not design:return prior(v,m,wide)
  return lip(prior,v,m,wide)
 harbour.line=closing
