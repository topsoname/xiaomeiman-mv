"""Briefly bank the two pectoral fins clear of the belly as the cloud calf coasts.
Append to Spindrift02. The photo negative, the spray and the camera stay put.
"""
from math import sin,cos,pi
from copy import copy
import numpy as np
import sugarloft

BEGIN=40.599
END=41.947
LAG=.073

def far(q,angle):
 # Wheel the far fin at its actual shoulder before perspective. The hinge
 # follows the same cross-section as the original skinned flipper.
 x,r,y,z=(np.interp(-121.,q.stations,a) for a in (q.x,q.rad,q.y,q.z))
 z+=.778*r
 y+=.347*r
 c,s=cos(.143*angle),sin(.143*angle)
 b,a=cos(.179*angle),sin(.179*angle)
 def turn(points):
  dx=points[:,0]-x
  dy=points[:,1]-(y+.13*dx)
  dz=points[:,2]-(z+.02*dx)
  depth=.02*dx+c*dz-s*dy
  return q.proj(np.stack((x+b*dx-a*depth,
                          y+.13*dx+c*dy+s*dz,
                          z+b*depth+a*dx),axis=1))
 far_side=copy(q)
 far_side.proj=turn
 return far_side

def bank(q,t):
 # Only the live calf uses this. The near-side shoulder and its cast
 # shadow share one scull parameter. The far side follows four frames on.
 q.scull-=.114*sin(pi*(t-BEGIN)/(END-BEGIN))**2
 if t<=BEGIN+LAG:return q
 remote=far(q,sin(pi*(t-BEGIN-LAG)/(END-BEGIN-LAG))**2)
 posed=copy(q)
 posed.fin=lambda side:(remote if side>0 else q).fin(side)
 return posed

def install():
 if getattr(sugarloft,'_shore15',False):return
 make=sugarloft.puppy
 def swimmer(v,t,*a,**kw):
  q=make(v,t,*a,**kw)
  return bank(q,t) if BEGIN<t<END else q
 sugarloft.puppy=swimmer
 sugarloft._shore15=True
