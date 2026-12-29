"""A vessel of revolution and its free surface. Unit of length is the ink
drawing. Y is down. Tilt is a clockwise rotation from upright. Lean is the
apparent surface slope from acceleration, independent of that rotation.
"""
from math import sin,cos,sqrt,pi,tau,radians,degrees,atan2
from functools import cached_property,lru_cache
import numpy as np
from footwork import profile
from dataclasses import dataclass

RINGS=profile([
 (-218.,133.),(-180.,133.),(-155.,137.5),(-134.,155.),
 (-110.,197.),(-87.,225.),(-59.,238.),(-12.,242.),
 (65.,243.),(167.,242.),(242.,239.),(274.,232.),(292.,219.),
 (301.,196.),(305.,151.),(307.,55.),(307.5,.1)],14)
assert np.all(np.diff(RINGS[:,0])>0)
def radius(y,wall=0):
 return np.maximum(0.,np.interp(y,RINGS[:,0],RINGS[:,1],left=0.,right=0.)-wall)
BASE=307.
LIP=-218.
INNER=10.
TOP=296.5
def capacity(n=708):
 y=np.linspace(LIP,TOP,n,endpoint=False)+.5*(TOP-LIP)/n
 r=radius(y,INNER)
 return y,r
def area(z):
 # Area fraction on one side of a chord at signed distance z/r.
 t=np.clip(z,-1.,1.)
 return .5+(np.arcsin(t)+t*np.sqrt(np.maximum(0.,1-t*t)))/np.pi
class Volume:
 def __init__(self,slope,n=736):
  # A free plane slices each circular disk of the lathe into two segments.
  phi=radians(slope)
  y,r=capacity(n)
  self.side=abs(sin(phi))
  self.down=cos(phi)
  self.b=y*self.down
  # Smooth the zero-tilt case through a thin slice one level at a time.
  self.half=(TOP-LIP)/n*.5
  self.radius=r*self.side
  self.norm=r*r
  self.norm/=np.sum(self.norm)
  self.lim=LIP*self.down+(radius(LIP,INNER))*self.side
 def contains(self,h):
  k=(self.b-h)
  if self.side<1.e-6:
   return np.dot(self.norm,np.clip(.5+k/(2*self.half),0,1))
  return np.dot(self.norm,area(k/self.radius))
 def solve(self,f):
  lo,hi=-422.,478.
  if f<=0:return hi
  if f>=1:return lo
  for i in range(26):
   h=(lo+hi)*.5
   if self.contains(h)>f:lo=h
   else:hi=h
  return h

@dataclass
class Jar:
 roll:float=0.
 fill:float=.68
 lean:float=0.
 pitch:float=7.6
 def __post_init__(self):
  a,b=radians(self.roll),radians(self.pitch)
  self.ca,self.sa=cos(a),sin(a)
  self.cb,self.sb=cos(b),sin(b)
  self.delta=a-radians(self.lean)
  self.plane=Volume(self.roll-self.lean)
  self.h=self.plane.solve(self.fill)
  self.m=self.ca*self.sb
  self.k=sqrt(1.-self.m*self.m)
  self.angle=degrees(atan2(self.sa,self.ca*self.cb))
 def cam(self,x,y,z=0.):
  return np.stack(np.broadcast_arrays(x*self.ca-y*self.sa,
     (self.sa*x+self.ca*y)*self.cb+z*self.sb),-1)
 def axis(self,x,y):
  b=radians(self.angle)
  return np.stack(np.broadcast_arrays(x*cos(b)-y*sin(b),x*sin(b)+y*cos(b)),-1)
 def hoop(self,y,a,w=0.):
  r=radius(y)+w
  return self.axis(r*np.cos(a),self.k*y+r*self.m*np.sin(a))
 def silhouette(self,wall=0.):
  Y,R=RINGS.T
  n=(R>=wall)&(Y<=307.-wall)
  y=Y[n];r=R[n]-wall
  dr=np.gradient(r,y)
  t=np.clip(-dr*self.m/self.k,-1.,1.)
  # Stop at the lowest point of the visible envelope. From here
  # the remaining rings are hidden by the base, not a vertical crease.
  if np.any(t>=1):
   stop=int(np.argmax(t>=1))
   y=y[:stop];r=r[:stop];t=t[:stop]
  if t[-1]<1.:
   h=np.linspace(t[-1],1.,26)[1:]
   t=np.r_[t,h]
   y=np.r_[y,np.full_like(h,y[-1])]
   r=np.r_[r,np.full_like(h,r[-1])]
  x=r*np.sqrt(np.maximum(0.,1.-t*t))
  d=y*self.k+r*self.m*t
  q=self.axis(np.r_[x,-x[::-1]],np.r_[d,d[::-1]])
  a=np.linspace(pi,tau,45)
  return np.concatenate([q,self.hoop(LIP,a,-wall)])
 def section(self,n=669,wave=None):
  # Section in the plane of the water. Rotate about actual gravity,
  # intersect with the interior radius and project back and front halves.
  b=self.delta
  X=np.linspace(-410,410,n)
  y=np.full_like(X,self.h)+(0. if wave is None else wave(X))
  x0=X*cos(b)+y*sin(b)
  y0=-X*sin(b)+y*cos(b)
  r=radius(y0,INNER)
  v=r**2-x0**2
  ok=(v>0)&(y0<=TOP)
  if not ok.any():return []
  a=np.r_[False,ok,False]
  begin=np.flatnonzero(~a[:-1]&a[1:])
  end=np.flatnonzero(a[:-1]&~a[1:])
  sections=[]
  for lo,hi in zip(begin,end):
   P=np.stack((x0,y0),-1)
   def boundary(i,j):
    f=max(0.,min(1.,v[i]/(v[i]-v[j]+1.e-9)))
    if y0[j]>TOP:f=(TOP-y0[i])/(y0[j]-y0[i])
    return P[i]+f*(P[j]-P[i])
   q=np.vstack((boundary(lo,lo-1),P[lo:hi],boundary(hi-1,hi)))
   z=np.r_[0,np.sqrt(np.maximum(0.,v[lo:hi])),0]
   back=self.cam(q[:,0],q[:,1],-z)
   front=self.cam(q[:,0],q[:,1],z)
   sections.append((back,front))
  return sections
 @property
 def headroom(self):return self.h-self.plane.lim
 def safe(self):return self.plane.contains(self.plane.lim)
