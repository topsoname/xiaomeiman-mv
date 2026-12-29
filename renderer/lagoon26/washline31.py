"""Two framed seas with a loose lower edge along the waterline.
Flat emulsion inside the circular print. In the corners we integrate 
the unit tangent, then extrude along the moving normal. Length and
gauge are invariant at every pressure, including along the free edge.
"""
from dataclasses import dataclass,replace
from math import radians,cos,sin,factorial
import numpy as np
@dataclass(frozen=True)
class Rig:
 skew:float=33.
 seat:float=278.
 accel:float=1.60
 press:float=56.
 stern:float=8.
 soft:float=1.
 lead:float=0.
 skewtime:float=.0
 stay:float=.03
 shadow:float=.82
 light:float=.84
 flags:int=0
def ramp(t,a,b):
 r=min(1.,max(.0,(t-a)/(b-a)))
 return r*r*(3.-2.*r)
def heart(t,start,peak,hold,end):
 return ramp(t,start,peak)*(1.-ramp(t,hold,end))
def force(t,j,r):
 # Keel beneath the left edge at 192.090, beneath the right at 192.412.
 center=192.090+.322*j+r.lead+(j-.5)*r.skewtime
 h=(t-center)/r.soft
 shock=heart(h,-.178,.067,.067+r.stay,.419)
 release=heart(h,.367,.556,.558,.803)
 return radians((shock*r.press+release*r.stern)*(.87 if j else 1.))
def direction(q,j):
 a=radians(q.skew)
 return np.array([(1.-2*j)*cos(a),sin(a)],float)
def end(q):
 p=direction(q,0)
 return float(p@np.array([321.,353.]))-q.seat
def axes(xy,j,r):
 return np.clip((xy@direction(r,j)-r.seat)/end(r),.0,1.)
def bend(u,a,r):
 # Dimensionless planar chord and rise. Last nonzero term below 1e-11
 # for a 70 degree bend. The function is regular at zero pressure.
 theta=np.asarray(u)**r.accel * a
 x=np.zeros_like(theta);z=np.zeros_like(theta)
 for n in reversed(range(8)):
  x=(-1)**n/(factorial(2*n)*(1.+2*n*r.accel))+x*theta**2
  z=(-1)**n/(factorial(2*n+1)*(1.+(2*n+1)*r.accel))+z*theta**2
 return np.stack(((x-1.)*u*end(r),-z*theta*u*end(r),np.sin(theta),np.cos(theta)),axis=-1)
def shape(xy,j,r,a,depth=-2.92):
 dx,dz,sn,c=np.moveaxis(bend(axes(xy,j,r),a,r),-1,0)
 return np.concatenate([xy+(dx+depth*sn)[...,None]*direction(r,j),(dz+c*depth)[...,None]],axis=-1)
def frame(r,j,f=66):
 # Samples follow the cross-section's isolines exactly. Never cut the
 # picture circle or the stamp, even at maximum displacement.
 p=np.array([[-321.,-318.],[321.,-318.],[321.,353.],[-321.,353.]])
 v=direction(r,j)
 edge=np.linspace(r.seat,r.seat+end(r),f+1)
 bends=[]
 for a,b in zip(p,np.roll(p,-1,axis=0)):
  u=(edge-a@v)/((b-a)@v)
  rows=np.sort(np.r_[.0,u[(u>.0001)&(u<.9999)]])
  bends.append(a+np.outer(rows,(b-a)))
 return np.vstack(bends)
a=Rig()
options=[a,replace(a,press=77.,accel=1.43,skew=39.,shadow=1.31),
 replace(a,press=72.,skew=24.,accel=1.34,shadow=1.07,light=1.12,lead=.007),
 replace(a,press=83.,accel=1.68,skew=52.,shadow=.65,soft=1.24),
 replace(a,press=45.,accel=1.11,skew=30.,shadow=.0,light=.92),
 replace(a,press=0.,stern=0.,shadow=.0,light=.0)]
b=replace(a,flags=1,skew=40.,soft=1.132,press=72.,stern=0.,accel=1.533,stay=.0,lead=.007)
options.extend([b,replace(b,shadow=1.33,skew=35.,light=1.01,flags=2),replace(b,skew=46.,press=68.,shadow=.92,light=.92,flags=3),replace(b,skew=31.,press=73.,shadow=1.07,light=.95,flags=3),replace(b,skew=39.,press=79.,accel=1.42,light=1.1,flags=4)])
c=replace(b,press=75.,accel=1.437,skew=37.6,flags=4,light=1.04,shadow=.927,lead=-.010,skewtime=.063)
options.extend([c,replace(c,press=77.3,soft=1.04,accel=1.312,skew=43.,lead=-.008,skewtime=.092,flags=5),
 replace(c,press=73.5,soft=1.216,accel=1.365,skew=39.2,light=.945,lead=-.012,skewtime=.052,flags=5),
 replace(c,press=76.,accel=1.24,skew=38.,flags=6,light=.893,shadow=1.04)])
