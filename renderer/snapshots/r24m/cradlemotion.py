"""A rocking moon, a relaxed wrist, and the bead on its thread. Screen y increases downward."""
from math import pi, tau, cos, sin, radians, degrees, ceil
from functools import lru_cache
from typing import NamedTuple

START=151.625
END=153.896
POST=534+479j
ELBOW=650+779j
WRIST=599+878j
PAD=584+939j
BASE=768+1024j
SCALE=448/1024
CAT=-8+228j
LEV=293.
GRAV=4620.
H=1./480.
def turn(d):
 a=radians(d)
 return complex(cos(a),sin(a))
def ribbon(a):
 return complex(sin(a),cos(a))

class Motion(NamedTuple):
 hub:complex
 roll:float
 upper:float
 lower:float
 wrist:complex
 toes:complex
 anchor:complex
def pose(u):
 # The camera movement is applied last; only the rocking of the moon
 # and the two joints of the planted kitten can accelerate the bob.
 f=tau*(u-.665)/2.47
 a=-.120*cos(f)
 hub=POST+462*(ribbon(a)-1j)
 roll=-5.75-degrees(a)
 upper=-5.45*cos(f-.47)
 lower=upper-6.9*cos(f-.98)+1.8*sin(1.9*f-.75)
 wrist=ELBOW+(WRIST-ELBOW)*turn(upper)
 toes=wrist+(PAD-WRIST)*turn(lower)
 anchor=hub+turn(roll)*(CAT+SCALE*(toes-BASE)*turn(6.))
 return Motion(hub,roll,upper,lower,wrist,toes,anchor)
def at_paw(u):return pose(u).anchor
def swing(pivot,seconds,angle,speed,damp=.38,L=LEV,g=GRAV,h=H):
 # RK4 in radians. Account for both axes of the support acceleration.
 def acc(t):
  return (pivot(t+h)+pivot(t-h)-2.*pivot(t))/(h*h)
 def torque(a,w,v):
  return ((v.imag-g)*sin(a)-v.real*cos(a))/L-damp*w
 a=angle
 w=speed
 v=acc(0)
 half=h*.5
 table=[(angle,speed)]
 for i in range(ceil(seconds/h)):
  mid=acc((i+.5)*h)
  end=acc((i+1.)*h)
  A=w
  B=torque(a,w,v)
  C=w+half*B
  D=torque(a+half*A,C,mid)
  E=w+half*D
  F=torque(a+half*C,E,mid)
  G=w+h*F
  K=torque(a+h*E,G,end)
  a+=h*(A+2*C+2*E+G)/6.
  w+=h*(B+2*D+2*F+K)/6.
  table.append((a,w))
  v=end
 return table
@lru_cache(maxsize=1)
def thread():
 return swing(at_paw,END-START+.6,-.01,1.63)
def star_at(u,frames=None):
 if frames is None:frames=thread()
 r=min(len(frames)-1.000001,max(u/H,0.))
 i=int(r)
 a=frames[i][0]+(r-i)*(frames[i+1][0]-frames[i][0])
 return at_paw(u)+LEV*ribbon(a),a
