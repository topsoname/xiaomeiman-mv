"""A pair of hand straps. The body moves through the same distance as
the point of view, measured in metres. Angles are positive toward the rear.
"""
from math import cos,sin,radians,degrees,floor,exp,pi,sqrt
from functools import lru_cache
import numpy as np
G=9.81
STEP=1./480
START=-1.75
# Length to centre of the ring, damping coefficient. The straps share a
# roof, and thus their support acceleration. Slightly different age / drop.
GRIPS=((.327,1.32),(.349,1.26))
def smooth(t,a,b):
 x=min(1.,max(0.,(t-a)/(b-a)))
 return x*x*(3-2*x)
def pull(t):
 # Leaving the curve, the train eases off the throttle, then coasts.
 v=1.13*smooth(t,-1.73,-.835)*(1-smooth(t,-.328,.305))
 v-=.56*smooth(t,.659,1.11)*(1-smooth(t,1.437,1.711))
 v+=.36*smooth(t,1.956,2.428)*(1-smooth(t,2.855,3.67))
 for at in (.514,1.533,2.626):
  w=(t-at)/.083
  v+=2.76*w*exp(-w*w)
 return v
def step(t,Z,L,drag,acc=pull,dt=STEP):
 def change(t,state):
  q,dq=state
  return dq,(acc(t)*cos(q)-G*sin(q))/L-drag*dq
 q,w=Z
 a,b=change(t,Z)
 c,d=change(t+dt*.5,(q+a*dt*.5,w+b*dt*.5))
 e,f=change(t+dt*.5,(q+c*dt*.5,w+d*dt*.5))
 g,h=change(t+dt,(q+e*dt,w+f*dt))
 return q+(a+2*c+2*e+g)*dt/6,w+(b+2*d+2*f+h)*dt/6
@lru_cache(None)
def history():
 wheels=[]
 x,speed=0.,12.96
 chains=[(0.,0.) for _ in GRIPS]
 for j in range(round((4.15-START)/STEP)):
  t=START+j*STEP
  wheels.append([x,speed,*(q for q,dq in chains),*(dq for q,dq in chains)])
  chains=[step(t,z,*info) for z,info in zip(chains,GRIPS)]
  acceleration=pull(t+.5*STEP)
  x+=STEP*(speed+.5*STEP*acceleration)
  speed+=STEP*acceleration
 series=np.asarray(wheels)
 series[:,0]-=series[round(-START/STEP),0]
 return series
def car(t):
 z=history()
 k=(t-START)/STEP
 r=min(len(z)-2,max(0,int(k)))
 return z[r]+(z[r+1]-z[r])*(k-r)
