"""A cat's first reach. The forearm unfolds toward the shutter; the return tucks low.
Stage units are inherited from the first camera. The shoulder is behind the cheek.
"""
from math import sqrt,cos,sin,radians,hypot
from softstop26 import travel as blocked,cat,swing,S,e,shell,iris,curve
from dataclasses import dataclass,replace
@dataclass(frozen=True)
class Lift:
 sweep:float=1.
 roll:float=.94
 crest:float=9.3
 back:float=1.
 bend:float=.65
 pad:float=1.
 elbow:float=-.52
 settle:float=.94
 aim:float=.69
 tip:float=.45
 fan:float=0.
 rise:float=0.
 ease:float=.0
 follow:float=.0
 tipfall:float=0.
 tighten:float=0.
 q:float=0.
 crown:float=.0
 spread:float=.0
 def copy(self,**kw):return replace(self,**kw)
def xy(x):return x.real,x.imag
def lift37(t,d):
 f=60.*t
 x,y,z,w,q,h,p,g=blocked(t)
 # Project the pad outside the cheek before it leaves the far plane.
 mover=S(f,177.,182.)*(1.-S(f,196.3,201.84))*d.sweep
 sweep=curve(f,[(177.,-4.,-6.1),(182.,-79.,-16.),(187.,-149.,-11.8),
      (191.,-187.,-7.1),(196.,-212.,-3.),(202.,-223.,-.87)])
 x+=mover*(sweep-x)
 k=e(f,180.2,188.9,199.4)
 y-=26.1*k*d.roll
 z-=d.crest*e(f,183.,191.3,200.5)
 # Give the paw room to drop *behind* the case after the release.
 x-=19.6*d.back*e(f,232.1,239.12,244.55)
 y+=17.84*abs(d.back)*e(f,233.81,239.45,244.35)
 z-=10.7*d.settle*e(f,234.72,238.27,243.86)
 return x,y,z,w,q,h,p,z-(shell(t)[0]+h-p)
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def scale(a,b):return tuple(x*b for x in a)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def rig(t,d):
 x,y,z,w,q,h,p,g=lift37(t,d)
 a,b,c=cat(t)
 shoulder=(a-53.,173.,c-59.)
 forward=S(60.*t,192.7,203.72)*(1.-S(60.*t,231.18,238.86))
 wrist=(x+26.+4.21*forward,y+18.+4.8*forward,z-4.+(5.4+.58*p)*forward)
 # A two link solve. The elbow stays in the rear hem of the pose, then
 # dips. The wrist is inside the unchanging contact patch at full press.
 L1,L2=103.,125.
 u=sub(wrist,shoulder)
 l=max(.0001,sqrt(dot(u,u)))
 m=scale(u,1./l)
 along=(l*l+L1**2-L2**2)/(2.*l)
 up=sqrt(max(.0,L1**2-along**2))
 pole=(-.35,1.,d.elbow+.974*forward)
 v=sub(pole,scale(m,dot(m,pole)))
 elbow=add(add(shoulder,scale(m,along)),scale(v,up/sqrt(dot(v,v))))
 return shoulder,elbow,wrist
def projection(t):
 # The layout's camera is a seven-degree orthographic tilt about the lens.
 pitch,yaw=map(radians,swing(t))
 a,b,c,d=cos(yaw),sin(yaw),cos(pitch),sin(pitch)
 def project(x,y,z):
  y+=138.;z+=16.
  return complex(a*x+b*y,d*(b*x-a*y)-c*z)
 return project
def arm(t):return rig(t,chosen)
def travel(t):return lift37(t,chosen)
chosen=Lift(sweep=.711,roll=.621,crest=1.2,back=-.582,bend=.68,elbow=-.549,
            settle=-.763,aim=.449,fan=22.53,rise=-.076,ease=.958,follow=1.,
            tipfall=-1.294,tighten=.117,q=1.129,crown=1.488,spread=.2775)
