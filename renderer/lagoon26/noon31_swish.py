"""V. The free end of a running cat's tail follows the change in grade.

Install after noon13_stride on Tuck02. Read the existing animated skeleton,
including its original tail wave. The torso, legs, scarf, and contact marks
never enter a replacement draw pass. All links retain their sampled lengths.
"""
from functools import lru_cache,wraps
from math import radians,floor
import numpy as np
from scipy.ndimage import gaussian_filter1d
import noon13_stride as stride
from paper import sk,S

FIRST,LAST=6092,6264  # read-only padding on both ends of the passage

def amount(frame):
 # Include the original exposure samples at the two reel boundaries.
 return S(frame,6120.15,6134.53)*S(frame,6239.84,6228.25)

class Sample:
 def path(self,p,*args):self.p=p
 def dot(self,*args):pass
def controls(path):
 pts=path.getPoints(path.countPoints())
 return np.array([complex(p.x(),p.y())for p in [pts[0]]+pts[1::2]])
def read(r,q):
 out=Sample()
 stride.gait.tail(out,r,q,0)
 return controls(out.p)
@lru_cache(1)
def frames():
 result=[]
 for n in range(FIRST,LAST+1):
  m=stride.scene.Stage(n/60.)
  r,q=stride.sprint(m)
  p=read(r,q)*r.zoom
  world=p*np.exp(1j*radians(r.theta))+complex(*r.origin)
  result.append((p,world))
 return tuple(np.stack(seq)for seq in zip(*result))
def delay(x,d):
 ticks=np.arange(len(x))
 return np.interp(ticks-d,ticks,x)
def sq(x):return np.clip(x,.0,1.)**2*(3.-2.*np.clip(x,.0,1.))

def counter(p,world):
 # A restrained pass releases each brief hip impulse. Where the
 # distal end is already nearly upright, shorten its lift gradually.
 h=world.imag
 root=h[:,0]
 theta=np.angle((world[:,-1]-world[:,0])/(p[:,-1]-p[:,0]))
 back=p.imag-p.imag[:,:1]
 s=np.linspace(.0,1.,h.shape[1])
 spans=np.sum(abs(np.diff(world,axis=1)),axis=1)
 pitch=(root-h[:,-1])/spans
 pressure=gaussian_filter1d(sq((pitch-.343)/.354),2.58)
 grade=gaussian_filter1d(sq((np.rad2deg(theta)-2.)/9.4),4.47)
 strong=pressure*grade
 y=h.copy()
 for j,a in enumerate(s[1:],1):
  wake=delay(root,3.35*a)
  drift=delay(back[:,j],1.6*a)
  aim=h[:,j]+.352*a**.8*(wake+back[:,j]-h[:,j])+.141*(drift-back[:,j])
  easy=gaussian_filter1d(aim,2.52*a**.86)
  fuller=gaussian_filter1d(aim,5.68*a**.83)
  y[:,j]=easy+.80*grade*(fuller-easy)+.064*spans*strong*a**1.46
  # Keep the long turn. Retard only the much shorter bounding motion.
  raw=y[:,j]-gaussian_filter1d(y[:,j],9.45)
  y[:,j]+=delay(raw,4.2*(a**1.187))-raw
 return y

@lru_cache(1)
def delta():
 p,world=frames()
 desired=counter(p,world)
 d=np.diff(world,axis=1)
 raw=np.angle(-d)
 target=np.arcsin(np.clip(-np.diff(desired,axis=1)/np.abs(d),-.976,.976))
 turn=target-raw
 # Distribute the bending moment rather than asking the tail base
 # to take the entire impulse at once.
 turn=gaussian_filter1d(turn,1.89,axis=1,mode='reflect')
 turn=gaussian_filter1d(turn,.91,axis=0,mode='nearest')
 factor=np.array([.25,.51,.79,.94,1.,1.,1.,1.,1.,1.,1.,1.,1.])
 goal=np.sum(np.sin(target)-np.sin(raw),axis=1)[:,None]
 turn*=factor
 for _ in range(2):
  y=np.sin(turn+raw)-np.sin(raw)
  rest=goal-y.sum(axis=1)[:,None]
  turn+=factor*(rest/np.sum(factor*np.cos(raw+turn),axis=1)[:,None])
 turn=gaussian_filter1d(turn,.49,axis=0,mode='nearest')
 turn=.292*np.tanh(turn/.292)
 return turn,np.gradient(turn,axis=0)

def move(path,n):
 k=amount(n)
 if not k:return path
 angles,v=delta()
 j=int(floor(n))-FIRST
 a=n-(FIRST+j);b=1.-a
 turn=angles[j]*b*b*(1.+2.*a)+angles[j+1]*a*a*(1.+2.*b)+a*b*(v[j]*b-v[j+1]*a)
 dz=np.diff(path)*np.exp(1j*k*turn)
 return path[0]+np.r_[0j,np.cumsum(dz)]

def curve(points):
 p=sk.Path();p.moveTo(float(points[0].real),float(points[0].imag))
 for a,b in zip(points[1:-1],points[2:]):
  middle=.5*(a+b)
  p.quadTo(float(a.real),float(a.imag),float(middle.real),float(middle.imag))
 p.lineTo(float(points[-1].real),float(points[-1].imag))
 return p
class Trail:
 def __init__(self,v):
  self.base=v;self.mark=None;self.done=False
 def __getattr__(self,key):return getattr(self.base,key)
 def path(self,p,c,sw=0,a=1.):
  if not self.done and sw==20.5 and p.countPoints()==26:
   r=move(controls(p),self.base.t*60.)
   self.mark=r[-1]
   p=curve(r)
  return self.base.path(p,c,sw,a)
 def dot(self,x,y,r,c,a=1.,sw=0.):
  if not self.done and self.mark is not None and r==10.5:
   self.done=True;x=float(self.mark.real);y=float(self.mark.imag)
  return self.base.dot(x,y,r,c,a,sw)


def install():
 current=stride.ink
 if getattr(current,'_noon31',False):return
 @wraps(current)
 def brush(v,r,q):
  if amount(v.t*60.)>0.:v=Trail(v)
  return current(v,r,q)
 brush._noon31=True
 stride.ink=brush
