"""Day viewfinder. Retain the 2 presses and the measured ink of the train window.
Follow the daylight scene's lid and keep a single pivot until the far wink."""
from paper import *
from acting_curves import Curve
import willow39 as rig,eyelid as eye,rested as live,viewline as lens
import powder39 as brush
from dataclasses import dataclass
from typing import NamedTuple
from math import pi

class Face(NamedTuple):
 x:float
 y:float
 c:float
 pupil:float=123.5
def pose(t):
 u=t-lens.EYE
 if u<=.299:
  c,g,p=eye.resolve(u,False)
  a,b=eye.eyelids(c,p)
  height=-23.
 else:
  c,p,lean,f,w,g=live.glance(u)
  a,b=live.edge(u,c,p,lean,w)
  height=live.height(u)-23.-4.*event(u,1.3,.74)
 return Face(g,height,c),a,b

# Follow the same curl as the night view. Here there is a long press,
# a small second tilt, then a much slower turn toward the daylight.
DIP=Curve(2998,9322.,3005,9320.,3009,9317.46,3012,9313.86,3015.1,9310.04,3019.5,9304.4,
          3026.5,9299.,3030,9297.,3037,9297.,3042,9299.2,3047,9304.7,3050,9308.7,3054,9312.61,
          3059.4,9316.6,3064,9317.33,3072,9316.77,3083,9321.52,3090,9322.11,3108,9322.11)
HUSH=Curve(2998,.0,3004,.0,3011,.23,3014,.61,3018,.82,3022,.0,3039,.0,3045,-.15,3050,-.97,3054,-1.06,3057,-.633,3064,.0,3088,.0)
GLANCE=Curve(2998,0.,3007,0.,3013,-.372,3016,-.63,3019,-.32,3023,.0,3040,.0,3046,.31,
             3050,1.01,3055,1.49,3062,.31,3068,.0,3082,.0)
@dataclass(frozen=True)
class Stage:
 hush:float=.0
 lift:float=.0
 delay:float=.52
 breathe:float=.0
 force:float=.0
 cut:float=1.
 thicken:float=1.
lab={
 'A':Stage(),
 'B':Stage(.96,.0,.34),
 'C':Stage(.0,.79,.62),
 'D':Stage(.48,.0,.83),
 'E':Stage(.363,0.,.41,breathe=.55,force=.06),
 'F':Stage(.637,.33,.55,breathe=.773,force=.0),
 'G':Stage(.612,.19,.476,breathe=.432,force=.14),
 'H':Stage(.561,.151,.422,.407,.082,.55,1.),
 'I':Stage(.48,.189,.526,.412,.084,1.13,.975),
 'J':Stage(.383,.162,.509,.425,.073,.798,1.),
}
edition='J'

def match(t,model=None):
 if model is None:model=lab[edition]
 n=t*60.
 clock=(DIP(n)+model.hush*HUSH(n)+model.lift*GLANCE(n))/60.
 f=rig.model
 if 3016.<n<3048. and edition in 'HIJ':
  # The rim follows the fingertip. Delay the curl by a little less
  # than two frames, with smaller movement at the outer corner.
  u=t-lens.EYE
  pre=live.force(u)
  k=model.cut*S(n,3016.,3021.)*(1.-S(n,3041.,3048.))
  shift=np.array([live.force(u-.0167-.0052*j)-pre for j in range(4)])
  lift=(k*np.array([5.3,6.2,7.5,8.7])*shift)
  sway=k*(live.lean(u-.021)-live.lean(u))*np.array([.175,.237,.336,.411])
  f=f.copy(accent=tuple(np.asarray(f.accent)-lift),sweep=tuple(np.asarray(f.sweep)+sway))
 blend=S(n,3009.,3015.)*(1.-S(n,3023.,3031.))
 return clock,f.copy(delay=model.delay,glance=lerp(f.glance,.209,blend))
def mask(t):
 return S(t*60.,2997.51,3005.86)*(1.-S(t*60.,3085.3,3105.1))

def hold(g,c,t,model=None,W=42):
 if model is None:model=lab[edition]
 u,m=match(t,model)
 x,U,V,*rest=rig.spines(g,c,u,m,W)
 # A narrower root under the ink, across the outer corner of this eye.
 # Keep the tip and the length fixed while the lid is pulled to one side.
 s=np.linspace(0.,1.,W+1)[None,:,None]
 d=np.clip(s/.235,0.,1.)
 w=1.-(1.-d*d*(3.-2.*d))*np.array([model.breathe,model.force,0.,0.])[:,None,None]
 return (x,U*w,V*w,*rest)
def screen(g,c,t,W=42):
 x,u,v,*_=hold(g,c,t,W=W)
 loc=rig.project(x)
 theta=rig.normal(np.gradient(loc,axis=1))[...,::-1]*np.array([1.,-1.])
 A=(rig.project(x+u)-rig.project(x-u))*.5
 B=(rig.project(x+v)-rig.project(x-v))*.5
 a=np.sum(theta*A,axis=-1,keepdims=True)
 b=np.sum(theta*B,axis=-1,keepdims=True)
 inv=1./np.maximum(np.sqrt(a*a+b*b),1.e-7)
 h=(a*u+b*v)*inv
 right=rig.project(x+h)
 left=rig.project(x-h)
 # Bridge the interior of the line with a rounded root, fully under the ink.
 return np.concatenate([right,left[:,::-1,:]],axis=1)

class Palm:
 def __init__(self,v,g,c):
  self.v,self.g,self.cel=v,g,c
  self.drawn=False
 def __getattr__(self,k):return getattr(self.v,k)
 def curve(self,ops,c,sw=0.,a=1.):
  # All four lash strokes are supplied by the same living rim.
  if len(ops)!=5 or len(ops[1])!=6 or len(ops[2])!=6:
   return self.v.curve(ops,c,sw,a)
  if self.drawn:return
  self.drawn=True
  p,t=self.cel,self.t
  q=screen(self.g,p,t)
  k=mask(t)
  if k<1.:
   q=lerp(rig.reference(self.g,p,q.shape[1]//2),q,k)
  for line in q:self.v.poly(line,c,0.,a,True)

def install():
 if getattr(live,'_sienna39',False):return
 brush.day()
 train=eye.upperlid;press=live.pick_up;smile=lens.chord
 def joint(v,g,c):
  return Palm(v,g,c) if mask(v.t)>0. else v
 def early(v,g,c,ink,co=1.):
  return train(joint(v,g,c) if co>=1. else v,g,c,ink,co)
 def late(v,g,c,u):
  return press(joint(v,g,c),g,c,u)
 def iris(v,f,arc,c):
  return smile(joint(v,arc,c),f,arc,c)
 eye.upperlid=early;live.pick_up=late;lens.chord=iris
 live._sienna39=True
