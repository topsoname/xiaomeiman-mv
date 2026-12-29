"""The same clip while the last print is lifted. The local glass follows
the temple while the whole drawing turns and seats in the paper profile."""
import springcrest41 as base
from floret30 import ry,rx,rz,ramp,pulse,lenses
import numpy as np
from dataclasses import dataclass,replace
@dataclass(frozen=True)
class Cut:
 yaw:float
 pitch:float
 turn:float
 size:float
 tilt:float
 fog:float
 hair:int
 hinge:float=7.79
 travel:float=.0
plans=[
 Cut(-16.15,-20.,-13.68,72.37,.81,.91,1),
 Cut(-21.72,-17.,-12.22,72.31,1.04,.88,2),
 Cut(-26.,-19.77,-10.21,73.14,1.24,1.,3),
 Cut(-12.3,-23.,-15.21,71.59,1.,1.,4),
 Cut(-22.,-19.54,-16.41,72.13,.94,.93,5),
 Cut(-17.,-14.89,-14.26,71.4,.98,1.,6),
 Cut(-13.,-16.,-19.63,71.28,.92,.91,7),
 Cut(-21.2,-24.82,-11.6,73.49,.88,.913,8)]
start=94.4
end=96.80
origin=np.asarray([804.,210.])
def bow(t):return pulse(t,94.624,95.331,96.288)-.17*pulse(t,96.147,96.367,96.779)
def root(t,q):
 lean=bow(t-.069)
 wind=pulse(t,95.21,95.636,96.183)
 mat=ry(q.yaw+3.44*q.tilt*lean)@rx(q.pitch-2.16*(wind-.49))@rz(q.turn+2.02*q.tilt*bow(t))
 o=-mat[:,2]*.176
 o[2]=0.
 return mat,o
def axis(t,q,a=None):
 r,o=root(t,q)
 for i in range(5):
  p,u,s=base.part(i,.0,q)
  tilt=[1.82,.92,.438,.66,1.23][i]*q.tilt
  c=pulse(t-.023*i,94.712,95.175,95.714)-.41*pulse(t-.009*i,95.412,95.753,96.345)
  cap=.087*r[:,2];b=r@u
  reach=np.linalg.norm(p-[0.,0.,.087])
  b=b@rx(tilt*c)
  yield o+cap+reach*b[:,1],b,s
 yield o+r[:,2]*.176,r,np.array([.242,.242,.091])
def make(t,q):
 m=np.tile(np.eye(4),(6,1,1))
 for j,(p,r,s)in enumerate(axis(t,q)):
  m[j,:3,:3]=r*s[None,:]
  m[j,:3,3]=p
 return m
def lamp(t,q):
 v=np.asarray([-.34+.265*ramp(t,94.94,95.67),.563+.147*bow(t),1.389])
 return v/np.linalg.norm(v)
def shadow(m,l,t,q):
 return base.shadow(m,l,t,q,root)
def field(t,q):
 m=make(t,q);l=lamp(t,q)
 return m,l,shadow(m,l,t,q)
