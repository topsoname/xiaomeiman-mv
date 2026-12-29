"""Foreshortened arm pair. All fingertip measurements are in cel space.
In the shoulder plane the elbows appear at very different heights. The
lengths must still agree. The wrists settle at different moments."""
from stagebody import local,bend,project,vec,Rxyz,Bone,smooth,lerp3
from acting_curves import Curve as K
import numpy as np
# From camera left: her right hand, her left. Depth towards the lens.
RAYS=(((331,824,0),(139,998,369),(316,660,506)),
      ((957,709,0),(1136,521,373),(847,248,480)))
TIP=((431.,326.),(556.,318.),(778.,481.),(584.,598.))
ARRIVE=(K(52.21,1.,52.394,.968,52.983,.086,53.129,-.027,53.351,0.,
          53.882,0.,54.39,.113,54.88,.069,55.34,.081),
        K(52.23,1.,52.38,1.,52.787,.372,53.165,-.034,53.401,0.,
          53.825,0.,54.252,.064,54.651,.024,55.211,.06))
READ=K(52.28,0.,53.088,0.,53.29,-.117,53.413,1.,53.739,.043,
          53.868,.0,54.019,.0,54.22,.77,54.529,0.,54.963,.05)
def solve(i,m):
 a,b,w=(local(*j)for j in RAYS[i])
 delta=[vec(-10.5,5.5,6.),vec(10.5,-7.9,-7.)][i]*m
 s=a+[vec(-.76,1.7,0.),vec(1.1,-2.7,.91)][i]*m
 arm,bar,p,h,err=bend(a,b,w,s,w+delta)
 rot=Rxyz(m*(-.4 if i else .7),.27*m,(-.84 if i else -.51)*m)
 palm=Bone(w,rot,h)
 return arm,bar,palm,p,h,err
def dist(x,y,a,b):
 u,v=a;l=b[0]-u;h=b[1]-v
 w=np.clip(((x-u)*l+(y-v)*h)/(l*l+h*h),0.,1.)
 return np.hypot(x-u-l*w,y-v-h*w)
def cage(f,i):
 x=f.x;y=f.y
 a,b,w=RAYS[i]
 q=np.clip(((x-b[0])*(w[0]-b[0])+(y-b[1])*(w[1]-b[1]))/
           ((w[0]-b[0])**2+(w[1]-b[1])**2),0.,1.)
 shaft=dist(x,y,b[:2],w[:2])
 arm=dist(x,y,a[:2],b[:2])
 near=smooth(shaft,162.,75.)
 inside=smooth(arm,174.,66.)
 if not i:
  s=dist(x,y,(308.,649.),(379.,525.))
  tip=dist(x,y,(404.,489.),(430.,331.))
  side=dist(x,y,(377.,593.),(584.,598.))
  shade=smooth(side,58.,12.)*smooth(x,635.,562.)*.55
  hands=np.maximum.reduce((smooth(s,145.,54.),smooth(tip,61.,21.),shade))
  control=smooth(y,464.,524.)+smooth(y,464.,391.)*.12
  protect=smooth(x,578.,346.)+(1.-smooth(x,578.,346.))*control
 else:
  s=dist(x,y,(835.,250.),(749.,257.))
  tip=dist(x,y,(688.,312.),(555.,317.))
  side=dist(x,y,(803.,295.),(778.,475.))
  hands=np.maximum.reduce((smooth(s,141.,58.),smooth(tip,98.,21.),smooth(side,66.,15.)))
  protect=1.-smooth(y,322.,415.)*smooth(x,873.,703.)
 gate=np.maximum.reduce((near,inside,hands))*protect
 gate*=1. if i else smooth(x,642.,505.)
 lever=np.maximum(near,hands)
 palm=np.maximum(smooth(q,.75,1.),smooth(hands,.34,.87))
 z=np.where(shaft<arm,b[2]+q*(w[2]-b[2]),b[2]*smooth(arm,185.,71.))
 # When the hand is in front of the forehead, hold it out of the head plane.
 z=z+(w[2]-z)*palm
 P=local(x,y,z)
 return P,palm,lever,gate
def displace(f,i,m,geometry):
 arm,bar,hand,*_=solve(i,m)
 P,palm,lever,gate=geometry
 pos=lerp3(lerp3(arm(P),bar(P),lever),hand(P),palm)
 return (project(pos)-project(P))*gate[...,None]
def bind(r):
 for i,box in enumerate(((0,220,689,1192),(397,76,1254,877))):
  f=r.patch(box,8)
  geom=cage(f,i)
  step=displace(f,i,1.,geom)
  back=displace(f,i,-1.,geom)
  # Symmetric second-order expansion of the two constrained limbs.
  f.pose(ARRIVE[i],*((step-back)*.5).transpose(2,0,1))
  f.pose(lambda t,g=ARRIVE[i]:g(t)**2,*((step+back)*.5).transpose(2,0,1))
 # Settle into the right angle. A near-invisible joint flex precedes the glint.
 f=r.patch((462,180,905,579),6)
 x,y=f.x,f.y
 tap=smooth(dist(x,y,(553.,317.),(659.,314.)),75.,18.)*smooth(x,721.,567.)
 end=smooth(dist(x,y,(788.,375.),(778.,482.)),59.,18.)*smooth(y,351.,477.)
 f.pose(READ,1.41*tap+1.213*end,3.92*tap-1.752*end)
HEIGHT=K(52.13,1069.,52.32,1069.,52.897,1087.,53.115,1090.,
       53.533,1090.,54.102,1087.,54.616,1089.,54.963,1093.,55.344,1093.)
TILT=K(52.136,.36,52.332,.35,53.087,-.33,53.489,-.34,53.847,-.26,
       54.31,.037,54.728,.023,55.326,.028)
def camera(t):return HEIGHT(t),TILT(t)
