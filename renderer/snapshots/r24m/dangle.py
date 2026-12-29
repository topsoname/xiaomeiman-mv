"""Dangling feet on the open sea bench. Time is local to each cut.
The drives are finite muscle impulses in degrees per second. Everything
between the beats is a damped physical pendulum about a fixed knee.
"""
from math import pi,tau,sqrt,hypot,atan2,sin,cos,radians,degrees
from functools import lru_cache
from dataclasses import dataclass
import numpy as np

@dataclass(frozen=True)
class Load:
 length:float=.423
 mass:float=.36
 down:float=.475
 front:float=.06
 radius2:float=.0035
 drag:float=.15
 def factors(self):
  I=self.length**2/3+self.mass*(self.down**2+self.front**2+self.radius2)
  D=self.length*.5+self.mass*self.down
  Z=self.mass*self.front
  g=9.81*hypot(D,Z)/I
  return g,-atan2(Z,D),2*self.drag*sqrt(g)

def integrate(body,drives,a0=0.,w0=0.,begin=-.60,stop=5.,rate=240):
 g,base,b=body.factors()
 def rhs(t,q,u):
  effort=0.
  for center,half,force in drives:
   if abs(center-t)<half:
    effort+=radians(force)*.5/half*(1.+cos(pi*(center-t)/half))
  return effort-g*sin(q-base)-b*u
 samples=round((stop-begin)*rate)+1
 table=np.empty((samples,3),float)
 h=1./rate
 a=base+radians(a0)
 w=radians(w0)
 for i in range(samples):
  t=begin+i*h
  table[i]=(t,degrees(a),degrees(w))
  k1=rhs(t,a,w)
  w2=w+k1*h*.5
  k2=rhs(t+h*.5,a+h*w*.5,w2)
  w3=w+k2*h*.5
  k3=rhs(t+h*.5,a+h*w2*.5,w3)
  w4=w+h*k3
  k4=rhs(t+h,a+h*w3,w4)
  a+=h*(w+2*w2+2*w3+w4)/6
  w+=h*(k1+2*k2+2*k3+k4)/6
 return table

SCORES={
 'day':(
  ((.121,.157,158),(1.328,.165,74)),
  ((-.228,.138,55),(.473,.173,148),(1.154,.172,-68),(1.765,.19,36))),
 'dusk':(
  ((-.10,.161,33),(.65,.195,-57),(1.661,.127,-20)),
  ((-.35,.21,-36),(.78,.217,28),(1.89,.155,66))),
}
@lru_cache(None)
def track(scene,s):
 return integrate(Load(drag=.158 if s==-1 else .182),SCORES[scene][int(s>0)])
def angle(scene,t,s):
 x=track(scene,s)
 return float(np.interp(t,x[:,0],x[:,1])),float(np.interp(t,x[:,0],x[:,2]))
