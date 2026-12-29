"""The camera finds a sleeping face. Moon, string and bead are projected
in the same 1920 x 1080 image as the swinging star on the next moon.
The glass and the heart turn separately, and both paws stay in front."""
from paper import *
import stardrift as sky
from indicate import xy,turn
from typing import NamedTuple
import sleepingpaw as cat

PIN=960.+995j
SIX=150.567
class Pose(NamedTuple):
 hub:complex
 radius:float
 rot:complex
 opaque:float
 base:complex
 axes:complex
 def project(self,z):
  return self.base+(z-(276+264j))*self.axes
 def place(self,v):
  v.push(*xy(self.base),abs(self.axes),degrees(atan2(self.axes.imag,self.axes.real)))
  v.c.translate(-276.,-264.)

def focus(t):
 p=S(t,147.929,148.140)
 cam=sky.camera(t)
 aim=432.+468j
 c=lerp(sky.onfilm(cam,aim),sky.DIAL,S(t,147.630,148.092))
 r=lerp(cam[3],-4.,p)
 mag=lerp(cam[2],1.157,p)
 base=c+mag*(sky.PIVOT-aim)*turn(r)
 return c,(base.real,base.imag,mag,r),132.*mag

def rocking(t):
 d=S(t,148.179,148.976)
 end=S(t,149.792,150.514)
 arc=sin((t-148.269)*4.74)*S(t,148.312,148.616)*(1.-end)
 height=536.+159.*d+11.7*event(t,148.676,.66)
 center=lerp(complex(960.-10.*arc,height),PIN,end)
 size=lerp(152.724-35.*d,13.92,end)
 return center,turn(arc*5.7),size/152.724
@lru_cache(maxsize=96)
def pose(t):
 z,T,r=focus(t)
 q=S(t,148.10,148.428)
 base=z-r*q*(.072+.19j)
 axes=turn(lerp(T[3],6.,q))*lerp(1.,.86,q)*r/396.
 c,roll,k=rocking(t)
 return Pose(c+(z-sky.DIAL)*roll*k,r*k,roll,1.-S(t,150.133,150.349),
             c+(base-sky.DIAL)*roll*k,axes*roll*k)

def exposure(v,t):
 cx,cy,r=sky.centre(t)
 z,T,r0=focus(t)
 # Let the outer two antialias samples fall inside the new painting
 # before removing the old one, so both outlines share a single edge.
 r0-=3.2*S(t,148.114,148.168)
 f=S(t,147.629,147.964)
 v.dot(cx,cy,r-21.,U,1.-S(t,147.671,147.994))
 v.dot(cx,cy,r,L,.43*S(t,148.291,147.926),2.)
 v.c.saveLayer(None,None)
 v.dot(*xy(z),r0,U)
 if f>=1.:v.disc(*xy(z),r0)
 sky.lit(v,T,.955)
 if 0.<f<1.:
  with v.at():
   v.disc(*xy(z),r0,True)
   p=sk.Paint(pm(U,.865*S(t,147.632,147.945)))
   p.setBlendMode(sk.BlendMode.kSrcATop)
   v.c.drawPaint(p)
   p=sk.Paint(pm(C,1.-f))
   p.setBlendMode(sk.BlendMode.kDstIn)
   v.c.drawPaint(p)
 v.end()

class Weight(NamedTuple):
 pad:complex
 bead:complex
 alpha:float
 radius:float
 angle:float
@lru_cache(maxsize=96)
def weight(t):
 pad=pose(t).project(207.+589j)
 settle=149.225
 lift=S(t,148.379,settle)
 theta=.143*event(t,148.379,settle-148.379)
 z=pad+lift*(PIN-pad)*complex(cos(theta),sin(theta))
 alpha=S(t,148.406,148.557)*S(t,150.323,150.053)
 r=(19.3+4.5*event(t,148.56,.495)-2.2*event(t,150.102,.157)+13.4*event(t,150.276,.282))*S(t,148.424,148.566)
 tilt=90.+27.*(1.-S(t,148.394,149.019))
 return Weight(pad,z,alpha,r,tilt)
def strand(v,t):
 pad,z,a,r,_=weight(t)
 if r<.006 or a<=0.:return
 d=(z-pad)/abs(z-pad)
 v.line(*xy(pad-5.*d),*xy(z-r*.58*d),R,3.2,a)
def light(v,t):
 pad,z,h,r,angle=weight(t)
 if r<.006:return
 # Keep a fine dark keyline only where warm yellow lies on yellow.
 plate=pose(t)
 if abs(z-plate.hub)<plate.radius+46.:
  with v.at():
   v.disc(*xy(plate.hub),plate.radius+.32)
   v.star(*xy(z),1.38*r,N,plate.opaque,angle,1.09)
 v.star(*xy(z),r,P,1.,angle,1.09)
 v.star(*xy(z),r*5.2/19.3,C,1.,angle)
def cradle(v,t,p):
 import cradlemotion as k
 from moonwake import shape_at
 q=S(t,148.10,148.428)
 e,s=shape_at(.7,k.pose(.421+.135*q),p.hub,p.radius)
 shadow=p.hub+(e-p.hub)*p.rot*lerp(-.13,.713,S(t,148.04,148.366))
 x,y=xy(p.hub)
 with v.at():
  v.disc(x,y,p.radius)
  v.all(mix(U,D,S(t,148.112,148.337)))
  p.place(v)
  cat.chest(v)
  v.end()
  with v.at():
   v.disc(*xy(shadow),s,True)
   v.all(P,S(t,148.073,148.157))
def paint(v,t):
 p=pose(t)
 q=S(t,148.10,148.428)
 alpha=S(t,148.066,148.173)
 if t<148.291:
  if alpha<1.:exposure(v,t)
  else:
   cx,cy,r=sky.centre(t)
   v.dot(cx,cy,r,L,.43*S(t,148.291,147.926),2.)
 if p.opaque>0.:
  if alpha>0.:
   v.c.saveLayerAlpha(None,round(p.opaque*alpha*255))
   cradle(v,t,p)
   strand(v,t)
   with v.at():
    v.disc(*xy(p.hub),p.radius)
    p.place(v)
    cat.relax(v,t,q)
    v.end()
   v.end()
  rim=.90-.47*q
  v.dot(*xy(p.hub),p.radius+6.*q,mix(P,L,q),rim*p.opaque*S(t,147.722,147.998),2.88)
 light(v,t)

def marker(t,p,q):
 # Dial graduations yield to the thread. Restore all sixty before
 # the shutter opens for its one-second exposure.
 stem,z,a,r,_=weight(t)
 box=pose(t)
 def project(x,m,n):
  d=n-m
  s=sat(((x-m)*d.conjugate()).real/max(1.e-8,abs(d)**2))
  return abs(x-m-s*d)
 d=min(project(p,stem,z),project(q,stem,z),project(stem,p,q),project(z,p,q))
 pad=project(z,p,q)-.8*r
 clear=project(box.hub,p,q)-box.radius
 return lerp(1.,S(d,12.,34.),a)*S(pad,6.,26.)*S(clear,0.,23.)
