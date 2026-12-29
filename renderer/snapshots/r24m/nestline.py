"""Weight-bearing Béziers in the double portrait. Coordinates are kept
in the design camera until each point has been assigned a depth and joint."""
from paper import *
from indicate import xy,turn,stamp
from stagebody import local,project,vec,smooth,lerp3,Bone,Rxyz
import nestpose as n
from cmath import phase
from acting_curves import Curve as K
DARK=0xff152647
CREAM=0xfffff3e2
PAPER=0xfffff6e9
WARM=0xfffceedd
SCARLET=0xfffa513a
def unit(a):return a/max(abs(a),1.e-9)
def un(a,b):return sk.Op(a,b,sk.PathOp.kUnion_PathOp)
def intersection(a,b):return sk.Op(a,b,sk.PathOp.kIntersect_PathOp)
def remove(a,b):return sk.Op(a,b,sk.PathOp.kDifference_PathOp)
def ink(v,p,c=CREAM,w=6.,stroke=DARK):
 if c is not None:v.path(p,c)
 if w>0.:v.path(p,stroke,w)
def knots(fn,ops):
 # Project in one pass. Most short curves share their transform.
 dims=[len(r)for r in ops]
 pts=np.fromiter((m for row in ops for m in row),float).reshape(-1,2)
 u=project(fn(pts[:,0],pts[:,1])).ravel().tolist()
 rows=[];k=0
 for d in dims:
  rows.append(tuple(u[k:k+d]));k+=d
 return rows
class Plate:
 def __init__(self,m,z=0.):
  self.m,self.z=m,z
 def form(self,x,y):
  z=self.z(x,y) if callable(self.z) else self.z
  return self.m(local(x,y,z))
 def __call__(self,x,y):return n.point(self.form(x,y))
 def controls(self,ops):return knots(self.form,ops)
 def path(self,ops):return shape(*self.controls(ops))
 def paint(self,v,ops,c=CREAM,w=6.,stroke=DARK):
  p=self.path(ops);ink(v,p,c,w,stroke)
  return p
 def mark(self,v,ops,c=DARK):
  p=self.path(ops)
  v.path(p,c);return p
def taper(v,p,q,r,w,c=DARK):
 u=1j*w*unit(r-p)
 b=2.*q-.5*(p+r)
 v.curve([xy(p),(*xy(b+u),*xy(r)),(*xy(b-u),*xy(p)),()],c)

@lru_cache(64)
def segments(ops,n):
 # Subdivide in the material, then project. Transforming the four
 # handles of a long curve separately kinks a stripe over the shoulder.
 out=[];A=0j
 for r in ops:
  if len(r)!=6:
   out.append(r)
   if r:A=complex(*r[-2:])
   continue
  B,C,D=complex(*r[:2]),complex(*r[2:4]),complex(*r[4:])
  j=B-A
  for k in range(1,n+1):
   u=k/n
   h=1.-u
   f=((A*h+B*3.*u)*h+C*3.*u*u)*h+D*u**3
   d=(B-A)*h*h+2.*u*h*(C-B)+(D-C)*u*u
   p=complex(*out[-1][-2:])
   out.append(stamp(p+j/n,f-d/n,f))
   j=d
  A=D
 return out
class Fabric(Plate):
 def controls(self,ops):
  return knots(self.form,segments(tuple(ops),6))
