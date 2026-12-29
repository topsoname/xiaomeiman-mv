"""The pad is above a moving, circular surface, in the coordinates of
the actual finder. +Z is towards the camera. Y increases downwards.
"""
from math import *
import numpy as np
from paper import S,lerp,event,sat
from stagebody import Rxyz

class Foot:
 def __init__(self,r,yaw=-6.,depth=1.,width=1.):
  t=r.t
  press=r.press
  m=S(r.gap,.18,27.)
  # Fold the wrist when raised. The four lower cushions lie flat
  # against the cap when it starts travelling. The first digit stays up.
  self.yaw=yaw-6.24*m+4.2*event(t,.314,.255)+4.6*m*event(t,1.386,.242)
  self.pitch=m*(6.31+1.6*r.ready-1.41*r.hold)
  self.roll=m*(-3.7+4.1*r.hold)
  self.rot=Rxyz(self.pitch,self.yaw,self.roll)
  self.origin=np.array((r.x,r.y,r.z))
  self.press=press
  # Distal tufts and their first contacts in the local paw frame.
  x=np.array([-28.12,-9.56,10.57,27.56])*width
  z=np.array([3.4,13.3,15.56,5.66])*depth
  z+=m*np.array([-3.16,-.84,.39,-1.63])
  up=np.array([3.,1.29,.36,1.89])+m*np.array([.89,.78,.61,1.34])
  relaxed=(up-.36)*(1.-S(press,.0,.192))
  ratios=np.array([.849,1.,.966,.804])
  # Use two transverse scale factors for constant volume.
  sy=1.-.193*press*ratios
  sx=sy**(-.595)
  sz=1./(sy*sx)
  u=np.array([15.79,16.78,16.58,14.71])*width*sx
  v=np.array([17.42,19.19,19.88,18.32])*sy
  w=np.array([17.68,19.41,19.62,18.83])*sz*depth
  self.radii=np.column_stack((u,v,w))
  self.roots=np.column_stack((x,-v-relaxed,z))
  self.centres=self.xyz(self.roots)
  self.digits=self.rot[None,:,:]*self.radii[:,None,:]
  self.pressure=1.-sy
  self.dew=self.xyz([33.,-37.,-13.])
  self.palm=self.xyz([1.8,-38.5*(1.-.086*press),-11.2])
  self.knuckle=self.xyz([12.,-47.*(1.-.117*press),-26.9])
 def xyz(self,local):return self.origin+np.array(local)@self.rot.T
 def lowest(self):
  # Point of tangency of each ellipsoid with its horizontal support.
  row=self.digits[:,1,:]
  uv=row/np.linalg.norm(row,axis=-1,keepdims=True)
  return self.centres+np.einsum('ijk,ik->ij',self.digits,uv)
 def projections(self,f):
  return [Ellipse(f,c,d)for c,d in zip(self.centres,self.digits)]
class Ellipse:
 def __init__(self,f,c,d):
  # Projection of the dual quadric. Includes full perspective, so the
  # centre of this ellipse need not be the projection of its centre in 3D.
  pc=f.A[:,:3]@c+f.A[:,3]
  b=f.A[:,:3]@d
  conic=np.outer(pc,pc)-b@b.T
  conic/=conic[2,2]
  z=conic[:2,2]
  self.z=complex(*z)
  self.mat=G=np.outer(z,z)-conic[:2,:2]
  self.width=sqrt(G[0,0])
  self.slope=G[0,1]/G[0,0]
  self.height=sqrt(max(.0001,G[1,1]-self.slope*G[0,1]))
  self.axis=complex(1.,self.slope)*self.width
  self.side=self.height*1j
 def point(self,a):return self.z+np.cos(a)*self.axis+np.sin(a)*self.side
 def deriv(self,a):return -np.sin(a)*self.axis+np.cos(a)*self.side
 def pos(self,x):return acos(max(-1.,min(1.,(x-self.z.real)/self.width)))
 def bottom(self,x):return self.point(self.pos(x))
 def low(self):
  a=atan2(self.height,self.axis.imag)
  return self.point(a)

def unit(x):return x/max(.0001,abs(x))
def inner(a,b):return (a*b.conjugate()).real
class Fringe:
 def __init__(self,f,r,style=.661):
  self.style=style
  self.foot=s=Foot(r)
  el=s.projections(f)
  self.m=m=f.weight(r.x,r.y,r.z)
  self.mid=f.vec(r.x,r.y,r.z)
  self.nodes=d=[p.low()for p in el]
  self.seams=[]
  for i,(e,a,b)in enumerate(zip(el,d,d[1:])):
   span=abs(b-a)
   scale=(1.-.24*r.press)*m
   # The tiny notch belongs to both tufts. Its position is tied to
   # their projected contact points. The furry coat rounds the cusp.
   x=lerp(a.real,b.real,.519)
   edge=max(e.bottom(x).imag,el[i+1].bottom(x).imag)
   depth=max(0.,(a.imag+b.imag)*.5-edge)
   emboss=style*(.52*depth+max(.065,.112*span))*scale
   notch=(a+b)*.5-1j*min(.267*span,emboss)
   start=notch-.31j*m
   c=.5*(el[i].z+el[i+1].z)
   y=lerp(start,c,(.58,.79,.72)[i])-m*complex((.76,1.26,.295)[i],.15)
   self.seams.append((notch,y))
 def edge(self,left,right,toward):
  m=self.m
  x=self.nodes
  result=[]
  def arc(a,b,c):result.append((a.real,a.imag,b.real,b.imag,c.real,c.imag))
  k=x[-1]
  arc(right+toward*abs(right-k)*.369,k+abs(k.real-right.real)*.633,k)
  for i in (2,1,0):
   z,h=self.seams[i]
   a,b=x[i+1],x[i]
   up=max(.42,min(.89,abs((z.imag-a.imag)/(z.real-a.real+.01))))
   w=.91
   a1=abs(z.real-a.real)
   b1=abs(z.real-b.real)
   arc(a-.593*a1,z+(.184+.181j*up)*a1,z)
   arc(z+(-.134+.165j*w)*b1,b+.46*b1,b)
  k=x[0]
  arc(k-.718*abs(k.real-left.real),left+.556j*abs(k.imag-left.imag),left)
  return result
 def ink(self,v,col):
  for i,(a,b) in enumerate(self.seams):
   span=b-a
   m=self.m
   mid=a+.51*span+complex(.126-.556*i,.132)*m
   cen=mid*2.-.5*(a+b)
   if abs(span)<.001:continue
   thick=(2.25,2.64,2.42)[i]*m
   v.curve([(a.real,a.imag+.257*m),(cen.real,cen.imag,b.real,b.imag)],col,thick)
