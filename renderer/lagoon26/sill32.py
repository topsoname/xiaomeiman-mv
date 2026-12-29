"""Measured takeoff points in local glass, on the mid-depth free surface."""
from paper import *
import starwell as jar,jarcamera,seawater
from functools import lru_cache
from dataclasses import dataclass,replace
from scipy.optimize import brentq
seq=(3,5,1,3,1,5)
def where(q,i,e=0):
 return jar.outpath(q,jar.SEND[i],seq[i],.054*e if e<2 else .107,i*3+e,.284+.04*e)
def foam(t,x):
 u=t-jar.START
 return np.clip(1.-(x/216.)**2,0.,1.)*np.cos(.021*x+4.1*u)*6.6
def local(m,t,x):
 s,c=sin(m.delta),cos(m.delta)
 # screen x = cos(lean)*X - sin(lean)*Y
 a,b=cos(radians(m.lean)),sin(radians(m.lean))
 X=(x+b*m.h)/a
 for _ in range(3):
  height=m.h+foam(t,X)
  X=(x+b*height)/a
 xx=X*c+height*s
 yy=-X*s+height*c
 z=np.sqrt(np.maximum(seawater.radius(yy,jar.INNER)**2-xx*xx,0.))
 y=(X*b+height*a)*m.cb
 return X,y,z
def cross(t,i,e=0):
 q=jarcamera.camera(t,3)
 x,y=where(q,i,e)
 return y-local(q.m,t,x)[1]
def sample(i,e=0):
 stop=jar.SEND[i]+(.054*e if e<2 else .107)
 t=brentq(lambda t:cross(t,i,e),stop-.284-.04*e,stop-.005)
 q=jarcamera.camera(t,3)
 x,y=where(q,i,e)
 X,_,z=local(q.m,t,x)
 velocity=(where(jarcamera.camera(t+.0001,3),i,e)-where(jarcamera.camera(t-.0001,3),i,e))/.0002
 return t,x,y,X,z,*velocity
