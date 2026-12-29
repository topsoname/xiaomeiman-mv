"""A round kitten paw landing on a live, curved support.
The four pads have distinct contact times. Anchor each to a material
point of the supporting hand and change the sole above that point.
"""
from paper import *
from indicate import xy,turn,stamp,keys
from stagebody import local,project,vec
from dataclasses import dataclass
from cmath import phase
from acting_curves import Curve as K
import claspink as ci
def at(c,u):
 a,b,d,e=c
 y=1.-u
 return ((a*y+3.*b*u)*y+3.*d*u*u)*y+e*u**3
def tangent(c,u):
 a,b,d,e=c
 y=1.-u
 return ci.unit((b-a)*(y*y)+(d-b)*(2.*u*y)+(e-d)*(u*u))
def fit(A,c):return (A,*[complex(*q) for q in np.asarray(c).reshape(-1,2)])
class Finger:
 def __init__(self,h):
  self.digit=r=ci.Digit(h,1)
  self.arcs=[fit(a,d) for a,d in zip(r.hi,r.hiPath)]
  self.h=h
 def surface(self,k):
  j=min(int(k),2)
  c=self.arcs[j]
  return at(c,k-j),-tangent(c,k-j),self.h.centre(1,k)
 def hold(self):
  return [self.surface(d)[:2] for d in (2.91,2.113,1.523,1.057)]
@dataclass
class Cushion:
 root:complex
 along:complex
 load:float
 width:float
 height:float
 depth:float
 @property
 def center(self):return self.root-1j*self.height*self.along
 @property
 def heel(self):return self.root-self.width*self.along-1j*self.height*self.along
 @property
 def toe(self):return self.root+self.width*self.along-1j*self.height*self.along
 def edge(self,a):
  return self.center+self.along*(self.width*cos(a)+1j*self.height*sin(a))
class Forefoot:
 def __init__(self,anchors,offset=0.j,angle=0.,press=0.,hold=1.,size=1.,spin=0.):
  self.s=s=size
  self.press=press
  self.base=base=(anchors[1][0]+anchors[2][0])*.5
  self.p=base+offset
  self.u=ci.unit(anchors[1][1]+anchors[2][1])*turn(angle)
  self.spin=spin
  self.pads=[]
  for j,(pos,x) in enumerate(anchors):
   load=press*(.79,1.,.974,.82)[j]
   h=1.-.234*load
   w=h**(-.563)
   d=1./(h*w)
   reach=(pos-base)*turn(angle)
   # The near toe is the first to plant. The whole hand bears weight
   # after the small arch between the middle two has closed.
   airy=(5.94,2.06,0.,3.29)[j]*(1.-hold)
   direction=x*turn(angle)
   root=self.p+reach-1j*direction*(s*airy)
   self.pads.append(Cushion(root,direction,load,s*w*(15.,17.1,17.3,14.6)[j],
                    s*h*(18.4,19.7,20.,18.34)[j],s*d*(18.,19.,19.6,18.33)[j]))
  self.neck=self.p+self.u*s*complex(-47.-6.7*spin,-49.+6.13*press+19.*spin)
  self.bridge=self.p+self.u*s*complex(-19.-5.2*spin,-81.+10.86*press)
  self.creases=[]
 def soles(self):
  self.creases.clear()
  s=self.s
  p=self.pads[::-1]
  arc=[]
  for j,(r,l) in enumerate(zip(p,p[1:])):
   A,B=r.root,l.root
   g=abs(A-B)
   v=ci.unit(A-B)
   x=lerp(A,B,.45 if j<2 else .507)
   y=x-1j*v*(.158-.053*self.press)*g
   coeff=.5 if j==1 else .457
   if j==2:coeff=.529
   arc.extend((stamp(A-r.along*g*.219,y+v*g*(.194+.099j),y),
               stamp(y+v*g*(-.16+.118j),B+l.along*g*.195,B)))
   self.creases.append((y,lerp(r.center,l.center,coeff)-s*(.836+1.4j)*v))
  return arc
 def wrist(self):
  # Controls shared by the forearm and pad outlines.
  r,l=self.pads[-1],self.pads[0]
  u=self.u
  s=self.s
  top=self.bridge+complex(4.9,-2.87)*u*s
  n=self.neck+complex(-5.3,25.1)*s*u
  lip=r.toe+u*s*complex(-.11,-7.1+2.31*self.press)
  return top,n,lip
 def edge(self):
  top,n,lip=self.wrist()
  r,l=self.pads[-1],self.pads[0]
  s=self.s
  u=self.u
  return [xy(top),
     stamp(top+43.51*s*u,lip-1j*r.along*39.91*s,lip),
     stamp(lip+1j*r.along*14.57*s,r.root+12.61*s*r.along,r.root),
     *self.soles(),stamp(l.root-13.86*s*l.along,n+u*(9.6+4.71j)*s,n)]
 def ink(self,v,col):
  for j,(a,b) in enumerate(self.creases):
   u=(b-a)
   m=self.s
   if j==0:b+=self.u*(2.3+5.j)*m
   if j==2:b+=self.u*(3.4+1.33j)*m
   c=(a+b)*.5+m*self.u*(3.11+.53j)
   v.curve([xy(a+1j*self.u*1.86*m),(*xy(c+2.94*self.u*m),*xy(b-.65j*m*self.u)),
            (*xy(c-3.35*self.u*m),*xy(a-2.48*m*self.u)),()],col)
