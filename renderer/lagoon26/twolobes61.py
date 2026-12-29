"""Study the tips as two petals opening into flukes.
Coordinates in the 3D frame at the last vertebra, along, across and normal.
"""
from math import *
import numpy as np
def sat(t):return min(1.,max(.0,t))
def S(t,a,b):
 z=sat((t-a)/(b-a));return z*z*(3.-2.*z)
def bones(i):
 return np.array([(164.,175.,9.),(35.,71.,-8.),(-3.,94.,-11.),
     (121.,107.,25.),(117.,54.,15.),
     (88.,131.,19.)if i==1 else (88.,117.,17.),
     (59.,49.,12.)if i==1 else (46.,33.,14.)])
def downfold(i):
 # Closed: the curved outer lip picks up the lobes of the cotton.
 return np.array([(112.,140.,17.),(2.,71.,-1.),(27.,173.,2.),
     (192.,109.,23.),(104.,49.,24.),(70.,121.,17.),(37.,37.,9.)])
def press(i):
 return np.array([(144.,184.,12.),(4.,84.,-2.),(28.,165.,1.),
     (165.,134.,17.),(126.,58.,18.),(60.,135.,20.),(44.,45.,14.)])
def flight(data,fold,fan,theta,pitch):
 x,s,n=data.T
 u=np.clip((s-19.)/154.,0.,1.)
 t=radians(theta)*u
 a=np.cos(t);b=np.sin(t)
 m,z=a*s-b*n,b*s+a*n
 t=radians(pitch)*np.clip((x-10.)/126.,0.,1.)
 return np.stack((x*np.cos(t)-z*np.sin(t),m,z*np.cos(t)+x*np.sin(t)),axis=1)
def action(f,i,k):
 if k in (0,1):return (0.,0.,0.,0.)
 lag=(i==-1)*(2.48 if k!=4 else 1.38)
 c=1.-S(f,2351.6+lag,2363.76+lag)
 a=S(f,2351.6+lag,2362.35+lag)*(1.-S(f,2362.35+lag,2374.25+lag*.5))
 b=1.-S(f,2350.4,2367.74)
 p=1.-S(f,2349.,2372.12)
 if k>=5:
  lag=(1.66,1.82,1.97,1.34,1.92)[k-5]*(i==-1)
  c=1.-S(f,2353.05+lag,2362.96+lag)
  a=S(f,2353.+lag,2363.12+lag)*(1.-S(f,2363.12+lag,2374.29+lag*.5))
  rot=(14.,20.,27.,8.,19.)[k-5]*i
  pitch=(-12.,7.,10.,11.,1.)[k-5]
  return c*.87,a*(.512 if k!=7 else .79),rot*b,pitch*p
 if k==2:return c,a,.0,.0
 if k==3:return c,a,42.1*b*i,9.6*p
 if k==4:return c,a*.5,24.*b*i,-11.*p
 return c,a*.7,29.*b*i,8.*p
def lobe(f,i,k):
 c,a,b,d=action(f,i,k)
 rest=bones(i)
 knobs=rest+c*(downfold(i)-rest)+a*(press(i)-rest)
 return flight(knobs,c,a,b,d)
