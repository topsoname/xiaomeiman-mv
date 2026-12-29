"""A light catch on the second laugh, in the original crown hand rig.

The palm follows the haunch as the head inclines. The thumb remains in
front of the hair. The kitten's answering blink and presses are untouched.
"""
from functools import wraps
from math import sqrt,cos,sin,radians,atan2
import numpy as np

def install():
 import crownhand as h
 from acting_body import LEAN
 from acting_curves import Curve as K
 old_pose=h.pose
 old_trace=h.tracery
 if getattr(old_pose,'_noon18',False):return
 lean=LEAN['crown']

 reach=K(99.616,0.,99.75,.028,99.911,.361,100.033,.773,100.145,.987,
         100.21,1.,100.394,.997,100.56,.634,100.736,.133,100.91,0.)
 settle=K(99.735,0.,99.894,.25,100.064,.721,100.225,.989,100.332,1.,
          100.455,.784,100.621,.53,100.851,0.)
 shade=K(99.863,0.,100.006,.44,100.139,.98,100.327,1.,100.433,.96,
          100.579,.38,100.731,0.)
 fingers=((-0.12,.394,.049),(.062,.035,.017),(.009,.077,0.),(-.027,-.04,-.028))

 @wraps(old_pose)
 def pose(t,left):
  if left or not 99.616<t<100.91:return old_pose(t,left)
  u=t-.058
  m=h.approach(u)
  g=h.cup(u)
  # The torso moves about 22 drawing units per lean. A degree of
  # palm rotation carries the central pads about four of those units.
  k=reach(t)
  turn=13.72+4.1*(.81-m)-5.06*(lean(t)-.35)
  bend=[h.cup(u-.049*n)-g+b+w*settle(t-lag)
        for n,(b,w,lag) in enumerate(fingers)]
  model=h.hand(-13.4+5.56*m+k*turn,-7.2-6.6*m+4.41*k,11.4+5.4*m-5.65*k,
                g,False,5.57*k,bend,-2*m+5.75*settle(t))
  # Open the opposing thumb over the loose hair when she steadies him.
  # Turn the three links toward the picture plane while preserving the
  # length of each one. The wrist and all four fingertips stay planted.
  joints=[model[-1][0]]
  for (x,y,z),depth,angle in zip(np.diff(model[-1],axis=0),(.76,.54,.72),(4.3,.55,-11.)):
   a=atan2(y,x)+radians(k*angle)
   dz=z*(1.-k*depth)
   length=sqrt(x*x+y*y+z*z-dz*dz)
   joints.append(joints[-1]+np.array([cos(a)*length,sin(a)*length,dz]))
  return (*model[:-1],np.array(joints))

 @wraps(old_trace)
 def trace(v,m,left,debug=False):
  a=0. if left else shade(v.t)
  if a>.002:
   # Clip the warm edge to cream fur, behind the pads and well clear
   # of the thigh line, the tail and the red sun.
   k=357.6-22.*lean(v.t)
   with v.at():
    v.clipshape(h.shape((k+23.,210.),(k+6.,234.,k-1.,261.,k,289.),
           (k+1.,306.,k+7.,326.,k+12.,336.),(400.,336.),(385.,210.),()))
    with v.at(4.,6.):
     for n,p in enumerate(h.project(m[-2])):
      top,bottom=h.inkfinger(p,n)
      v.path(h.shape(*(top+bottom[1:]+[()])),0xffeba186,0.,.437*a)
  return old_trace(v,m,left,debug)

 pose._noon18=True
 h.pose=pose
 h.tracery=trace
