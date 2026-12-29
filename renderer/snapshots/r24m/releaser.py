"""Camera on the pier, in units of the dial drawing used for its first shot.
Depth increases toward the observer. The origin of the truck is the centre
of the spring-loaded release, 53 units behind the enamel faceplate.
"""
from graphics import *
import cv2
from math import asin
from dataclasses import dataclass
def contour(points):
 s=cv2.convexHull(np.asarray(points,dtype=np.float32)).reshape(-1,2)
 p=polygon(s)
 p.close()
 return p
def rounded(w,h,r):
 return [(x+r*cos(a),y+r*sin(a))
         for j,(x,y) in enumerate(((w-r,h-r),(-w+r,h-r),(-w+r,-h+r),(w-r,-h+r)))
         for a in np.linspace(.5*pi*j,.5*pi*(j+1),15)]
BODY=tuple(rounded(330.5,197.,43.5))
FAR=-114.
RELEASE=-53.
@dataclass(frozen=True)
class Stage:
 x:float
 y:float
 z:float
 roll:float
 bearing:float
 tilt:float
 perspective:float
 def window(self,v):return v.at(self.x,self.y,self.z,self.roll)
 def world(self,b):
  a=radians(self.roll)
  return complex(self.x,self.y)+b*self.z*complex(cos(a),sin(a))
class Finder:
 def __init__(self,stage):
  self.setup=stage
  a,b=radians(stage.bearing),radians(stage.tilt)
  r=np.array(((cos(a),0.,sin(a)),(0.,1.,0.),(-sin(a),0.,cos(a))))
  q=np.array(((1.,0.,0.),(0.,cos(b),sin(b)),(0.,-sin(b),cos(b))))
  self.cam=q@r
  A=np.column_stack((self.cam,self.cam@np.array([223.,211.,-RELEASE])))
  A[2]*=-stage.perspective
  A[2,3]+=1.
  self.A=A
 def plane(self,z):
  a=self.A
  u=a[:,3]+z*a[:,2]
  return sk.Matrix.MakeAll(a[0,0],a[0,1],u[0],a[1,0],a[1,1],u[1],a[2,0],a[2,1],u[2])
 def weight(self,x,y,z):
  a=self.A[2]
  return 1./(a[0]*x+a[1]*y+a[2]*z+a[3])
 def vec(self,x,y,z):
  a=self.A
  w=self.weight(x,y,z)
  return w*complex(a[0,0]*x+a[0,1]*y+a[0,2]*z+a[0,3],a[1,0]*x+a[1,1]*y+a[1,2]*z+a[1,3])
 def plane_pt(self,pts,z):
  mat=self.plane(z)
  return [tuple(mat.mapXY(*p)) for p in pts]
 def apply(self,v,z):
  v.c.concat(self.plane(z))
 def xy(self,x,y,z):
  v=self.vec(x,y,z)
  return v.real,v.imag
 def surface(self,pts,z):
  return contour(self.plane_pt(pts,z))
 def lathe(self,x,y,z,r,n=60):
  return [self.xy(x+r*cos(i*tau/n),y,z+r*sin(i*tau/n)) for i in range(n)]
 @property
 def mask(self):
  return contour(self.plane_pt(BODY,FAR)+self.plane_pt(BODY,0.))
def body(v,f):
 with v.at():
  p=f.mask
  v.path(p,N)
  if f.setup.tilt>.03 or abs(f.setup.bearing)>.03:
   v.clipshape(p)
   back=f.surface(rounded(326.,193.,39.),FAR)
   v.path(back,C,3.4)
   rim=contour(f.plane_pt(rounded(325.,192.,39.),FAR+6.)+f.plane_pt(rounded(325.,192.,39.),-22.))
   v.path(rim,C)
   v.path(f.surface(BODY,-14.),N)
   v.path(p,N,3.5)
 with v.at():
  f.apply(v,0.)
  fascia(v)
def wheel(v,f,x,r,top):
 lower=f.lathe(x,-189.,-55.,r)
 high=f.lathe(x,top,-55.,r)
 v.path(contour(lower+high),N)
 if f.setup.tilt>.5:
  p=f.lathe(x,top,-55.,r-4.)
  v.path(contour(p),C,1.65,sat(f.setup.tilt/8.))
 if x<0:
  for j in range(5):
   dx=(j-2)*.378
   a=asin(dx)
   d=-55.+r*cos(a)
   v.line(*f.xy(x+dx*r,top+3.3,d),*f.xy(x+dx*r,-197.,d),C,2.)
def seat(v,f):
 p=f.lathe(-223.,-191.,RELEASE,42.5)
 q=f.lathe(-223.,-207.,RELEASE,42.5)
 k=f.lathe(-223.,-207.,RELEASE,37.)
 v.path(contour(p+q),N)
 if f.setup.tilt>.6:
  v.path(contour(k),C,1.8,S(f.setup.tilt,0.,9.))
def cap(v,f,press):
 top=-225.+13.*press
 k=f.lathe(-223.,top,RELEASE,32.5)
 p=f.lathe(-223.,-205.,RELEASE,32.5)
 body=contour(k+p)
 v.path(body,C,6.17*(1.-press*.69))
 v.path(body,R)
 if f.setup.tilt>.3:
  v.path(contour(k),F,a=S(f.setup.tilt,0.,12.))
  rim=f.lathe(-223.,top,RELEASE,28.75)
  v.path(contour(rim),R)
def barrel(v,f,angle,opn,detail=1.):
 front=[pt(0.,16.,205.,6.*j)for j in range(60)]
 mask=contour(f.plane_pt(front,0.)+f.plane_pt(front,63.))
 v.path(mask,C)
 for z,r,hue in ((.0,199.,N),(34.,199.,C),(43.,199.,N),(59.,199.,C)):
  edge=[pt(0.,16.,r,6.*j)for j in range(60)]
  v.path(f.surface(edge,z),hue)
 with v.at():
  f.apply(v,63.)
  v.dot(.0,16.,205.,C)
  lens(v,0.,16.,193.,angle,opn,detail=detail)
def prop(v,f,press,angle,detail=1.):
 body(v,f)
 barrel(v,f,angle,.56-.53*press,detail)
 wheel(v,f,-110.,37.5,-210.5)
 wheel(v,f,239.,47.5,-210.5)
 seat(v,f)
 cap(v,f,press)
