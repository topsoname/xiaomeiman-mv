"""The top lobe of the enamel clip yields to one paw, then rises clear.
Use the actual three Beziers of the paw in the head's local coordinate
frame. A unilateral stop drives one hinge. Other lobes keep their lengths."""
from math import sin,cos,radians,pi,sqrt
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
import numpy as np
import sys
from acting_curves import Curve
from floret30 import ry,rx,rz,pulse,ramp,lenses
push=Curve(98.16,0.,98.495,-.21,98.718,-.38,98.966,.05,99.167,.903,99.236,.898,
           99.517,.04,99.689,-.329,99.883,-.113,100.111,.992,100.198,.978,
           100.516,.04,100.766,-.081,101.318,0.,101.884,-.03)
@dataclass(frozen=True)
class Mount:
 yaw:float
 pitch:float
 turn:float
 size:float
 hinge:float
 land:float
 freq:float
 loss:float
 fog:float=1.
 travel:float=.0
looks=[
 Mount(-18.,-19.,-5.8,68.,7.8,1.31,34.,.57),
 Mount(-18.,-22.,-3.,68.4,7.8,1.63,40.,.58),
 Mount(-14.,-24.,-1.2,68.7,8.3,1.094,38.,.52),
 Mount(-19.,-26.,2.2,69.8,7.79,1.56,40.,.51),
 Mount(-19.,-20.,-5.,68.1,7.55,1.58,35.,.48),
 Mount(-24.,-20.,-7.,69.,7.63,1.64,35.,.55),
 Mount(-17.,-17.,-12.,68.75,6.3,1.84,37.,.5),
 Mount(-20.,-24.,-6.,69.92,7.12,1.74,37.,.42),
 Mount(-16.21,-22.78,-3.8,67.62,8.15,2.26,35.,.52,.83,.014),
 Mount(-14.51,-24.76,-4.66,67.67,7.77,2.1,39.,.48,.94,.012),
 Mount(-19.8,-23.2,-5.14,68.1,8.8,2.64,37.,.46,.87,.017),
 Mount(-18.,-24.,-6.12,68.33,8.12,2.37,34.,.53,1.,.015),
 Mount(-17.8,-20.05,-6.14,66.7,8.82,2.14,33.,.51,.96,.026),
 Mount(-20.,-19.73,-4.4,66.43,8.,2.55,36.,.49,.93,.024),
 Mount(-20.41,-23.8,-5.1,68.65,8.2,2.65,34.2,.468,.93,.016),
 Mount(-14.4,-23.35,-3.01,66.84,7.58,2.23,31.,.47,.94,.018),
 Mount(-17.54,-22.64,3.13,66.17,7.72,2.87,36.,.482,.93,.017),
 Mount(-15.3,-21.3,7.04,66.15,8.2,2.42,37.,.47,.89,.018),
 Mount(-18.6,-23.7,5.26,67.15,7.84,2.63,37.5,.443,.94,.014),
 Mount(-22.62,-17.89,3.51,65.13,7.66,2.94,32.,.451,1.01,.026),
 Mount(-13.4,-21.02,9.1,66.89,8.03,2.6,38.,.44,.91,.025),
 Mount(-17.,-21.,13.19,67.2,7.81,2.4,39.,.51,.92,.012),
 Mount(-16.,-24.,4.06,67.86,7.34,2.71,37.,.47,.97,.022),
 Mount(-16.,-19.,6.16,65.86,6.92,2.54,36.,.48,.87,.022)]
start=98.0
end=101.8
hz=480.
origin=np.array((440.,396.))
def lower(p):
 x=5.47*p;y=11.26*p;a=1.68*p
 return np.array([(396.2+1.2*p,300.+.62*y),
   (386.6+1.88*p,325.5+y),(409.+x-1.3*p,343.3+y),(447.1+x,325.34+y),
   (457.8+x,325.7+y),(464.5+x,330.7+y),(480.66+x,326.17+y),
   (489.23+x+a,323.52+y),(495.+x+a,318.82+y),(496.32+x+a,313.85+y)])
h=np.linspace(.0,1.,81)[:,None]
basis=np.hstack(((1.-h)**3,3.*h*(1.-h)**2,3.*h**2*(1.-h),h**3))
def rim(t):
 v=lower(push(t));return np.vstack([basis@v[j:j+4]for j in (0,3,6)])
def root(t,q):
 # Place the cream button on the former registration, with the plane
 # of the hair slightly behind the centre of the round pearl.
 tw=q.turn+.69*pulse(t,98.371,98.94,99.47)-.96*pulse(t,99.501,100.227,100.871)
 mat=ry(q.yaw+.88*pulse(t,98.21,99.065,99.716))@rx(q.pitch+1.08*pulse(t,99.42,100.15,100.803))@rz(tw)
 c=-mat[:,2]*.176
 c[2]=.0
 return mat,c
def part(i,a,q):
 reach=(1.,1.025,1.,.987,1.)[i]
 tilt=q.hinge*(1.04,.87,.92,1.14,.83)[i]
 u=rz(-72.*i)@rx(tilt-(a if i==0 else .0))@ry(2.37*sin(i*2.-1.016))
 s=np.array([.37736,.42008*reach,.078])
 return np.array([0.,0.,.087])+u[:,1]*.60178*reach,u,s
def axis(t,q,a):
 r,o=root(t,q)
 for i in range(5):
  p,u,s=part(i,a,q)
  yield o+r@p,r@u,s
 yield o+r[:,2]*.176,r,np.array([.242,.242,.091])
def full(t,q,a):
 m=np.tile(np.eye(4),(6,1,1))
 for j,(x,r,s)in enumerate(axis(t,q,a)):
  m[j,:3,3]=x
  m[j,:3,:3]=r*s
 return m
def gap(q,r,o,a,rim):
 p,u,s=part(0,a,q)
 xyz=o+r@p
 xy=origin+xyz[:2]*[q.size,-q.size]
 proj=(r[:2]@u)*s*np.array([q.size,-q.size])[:,None]
 g=proj@proj.T
 dx=rim[:,0]-xy[0]
 valid=np.abs(dx)<sqrt(g[0,0])
 y=xy[1]+dx*g[1,0]/g[0,0]-np.sqrt(np.maximum(0.,1.-dx**2/g[0,0])*(g[1,1]-g[1,0]**2/g[0,0]))
 z=np.where(valid,y-rim[:,1],1.e3)
 i=z.argmin();return z[i],rim[i]
def probe(t,q,a):
 r,o=root(t,q)
 return gap(q,r,o,a,rim(t))
def hardstop(t,q):
 r,o=root(t,q);s=rim(t)
 offset=gap(q,r,o,0.,s)[0]
 if offset>=-q.land:return .0
 low=.0;high=24.
 for _ in range(15):
  d=(low+high)*.5
  if gap(q,r,o,d,s)[0]<-q.land:low=d
  else:high=d
 return (high+low)*.5
def lamp(t,q):
 s=np.asarray([-.212-.137*pulse(t,99.41,100.114,100.775),.55+.08*pulse(t,98.74,99.135,99.49),1.34])
 return s/np.linalg.norm(s)
def clearance(t,q,a):
 # Containment relative to the skull approximated by its osculating sphere.
 p,u,s=part(0,a,q)
 center=np.asarray([.0,.0,-4.18-q.travel])
 x=u.T@(p-center)
 # Closest point of the ellipsoid to the sphere centre, using the
 # unique positive constraint multiplier. The free tip has the least room.
 left,right=.0,4.2
 for j in range(26):
  m=(left+right)*.5
  if np.sum((x*s/(m+s*s))**2)>1.:left=m
  else:right=m
 return q.size*(np.linalg.norm(x*right/(right+s*s))-4.18)
@lru_cache(24)
def sequence(q):
 x=.0;v=.0
 result=[]
 for i in range(round((end-start)*hz)+1):
  t=start+i/hz
  step=hardstop(t,q)
  acc=-q.freq**2*x-2.*q.loss*q.freq*v
  v+=acc/hz
  y=x+v/hz
  if y<step and step>0.:
   y=step
   v=max(-169.,min(176.,(y-x)*hz))
  result.append((step,y))
  x=y
 return np.asarray(result)
def angle(t,q):
 x=min((end-start)*hz,max(0.,(t-start)*hz))
 data=sequence(q)
 j=min(len(data)-2,int(x));return data[j,1]+(data[j+1,1]-data[j,1])*(x-j)
def make(t,q):return full(t,q,angle(t,q))
def shadow(m,l,t,q,ctr=root):
 r,o=ctr(t,q)
 src=o-(4.18+q.travel)*r[:,2]
 p=m[:5,:3,3];A=m[:5,:3,:3]
 d=np.linalg.solve(A,np.broadcast_to(l,(5,3))[:,:,None])[:,:,0]
 d/=np.linalg.norm(d,axis=1)[:,None]
 ex=np.cross(d,[1.,0.,0.])
 ex/=np.linalg.norm(ex,axis=1)[:,None]
 ey=np.cross(d,ex)
 theta=np.arange(44)*np.pi/22.
 b=p[:,None,:]+(np.cos(theta)[None,:,None]*ex[:,None]+np.sin(theta)[None,:,None]*ey[:,None])@A.transpose(0,2,1)
 u=b-src
 h=u@l
 z=h-np.sqrt(np.maximum(0.,4.18**2+h*h-np.sum(u*u,axis=-1)))
 return (b-z[:,:,None]*l)[:,:,:2]*[1.,-1.]
def field(t,q):
 m=make(t,q);L=lamp(t,q)
 return m,L,shadow(m,L,t,q)
