"""Birds over the day print. Fold as the wrists recover."""
from paper import *
from indicate import keys,turn,xy
from math import sin,cos,radians
def angles(f):
 f%=1.
 # Upper stroke and return pass the same height with very different spans.
 arm=keys(f,((0.,41.,0.),(.236,17.,-162.),(.45,-3.4,0.),(.694,23.,163.),(1.,41.,0.)))
 tip=keys(f,((0.,6.,63.),(.092,12.,0.),(.244,-6.,-151.),(.537,-41.,0.),(.74,-34.,69.),(1.,6.,63.)))
 fold=keys(f,((0.,8.,-70.),(.229,2.,0.),(.478,13.,85.),(.741,55.,0.),(1.,8.,-70.)))
 return arm,tip,fold
def stick(f):
 a,b,c=angles(f)
 c=radians(c)
 def joint(theta,d,y):
  return complex(d*cos(y)*cos(radians(theta)),-d*sin(radians(theta)))
 p=joint(a,.473,c*.64)
 q=joint(b,.527,c)
 return p,q
def flap(v,x,y,f,w,bank):
 with v.at(x,y,w/2,bank):
  for side in [-1,1]:
   with v.at(0,0,side,0,1.):
    p,q=stick(f+.019*side)
    end=p+q
    # One tapered arc. The elbow is the highest break of the contour.
    m=p-.029j
    v.curve([(0.,.077),(*xy(p*.25-.035j),*xy(m-.31*q-.035j),*xy(m-.042j)),
             (*xy(m+.33*q-.049j),*xy(end-.14*q-.034j),*xy(end)),
             (*xy(end-.23*q+.017j),*xy(m+.262*q+.026j),*xy(m+.047j)),
             (*xy(m-.34*q+.060j),*xy(p*.24+.096j),0.,.077),()],N)
  v.oval(0.,.021,.196,.174,N)
def flock(v,u):
 flap(v,134.+10.5*u,-104.-4.*sin(u*5.84),u*.972,59.,5.6+7.72*sin(u*4.5))
 flap(v,107.+14.*u,-157.+6.*sin(u*5.24),u*1.24+.358,33.,-4.9+8.12*sin(u*3.96))
