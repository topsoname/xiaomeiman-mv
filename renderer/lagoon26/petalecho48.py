"""Reflect the original five-petal miniature from its six moving ellipsoids.
The eye is seen almost edge on. Use a convex dome, the high light from
the sky is independent of the warm reflection below it.
"""
from functools import lru_cache
from math import cos,sin,radians
import numpy as np
from paper import sk,C,S,event,xywh
import offering,elation as face,touchspring30 as flower
original=face.gaze
LENS=np.array([0.,0.,1.])
def unit_jac(p):
 d=np.linalg.norm(p)
 n=p/d
 return n,(np.eye(3)-np.outer(n,n))/d
def mirror(p):
 incident,j=unit_jac(p)
 bisector,k=unit_jac(incident+LENS)
 return bisector[:2],(k@j)[:2]
@lru_cache(2048)
def surface(u,g):
 tr,_,(x,y,r,spin),_=offering.reach(u)
 gx,gy=offering.place(tr,np.array([455.,210.]))
 a=radians(g+tr[3]+face.NOD(u))
 ca,sa=cos(a),sin(a)
 view=np.array([[ca,sa,0.],[-sa,ca,0.],[0.,0.,1.]])
 # Blender's Y axis points upwards. The soft moon and screen registration
 # must remain independent of the rotation of the cornea.
 m=flower.geometry(u,spin)
 T=view@np.diag([r,-r,r])
 obj=view@np.array([x-gx,y-gy,26.])
 tip,_=mirror(obj)
 R=np.diag([24.,30.])
 centre=R@tip+[.36,4.6]
 points=[];axes=[]
 for block in m:
  d,h=mirror(obj+T@block[:3,3])
  A=R@h@T@block[:3,:3]
  w=A@A.T
  b=np.sqrt(max(0.,np.linalg.det(w)))
  points.append(R@(d-tip))
  axes.append((w+b*np.eye(2))/np.sqrt(np.trace(w)+2*b))
 return centre,np.stack(points),np.stack(axes)
def corona(v,p,c,a,r,k):
 shape=sk.Path()
 for centre,axis in zip(c[:5],a[:5]):
  shape.addPath(flower.covpath(p+r*centre,r*axis))
 v.path(shape,0xffffae64,a=k)
 v.path(flower.covpath(p+r*c[5],a[5]*r*1.58),C,a=min(1.,2*k))
def iris(v,u,a):
 if u<1.078 or u>1.93:return original(v,u,a)
 g=face.angle(u)
 origin,c,h=surface(u,g)
 t=S(u,1.098,1.338)*(1-S(u,1.429,1.912))
 k=t*S(a,.26,.907)
 d=event(u,1.147,.44)
 with v.at(471.29,218.46,1.,g):
  v.oval(-16.72,0.,18.14,43.7,face.INK)
  v.oval(-16.67,11.,10.84,13.18,0xff304a7e)
  v.oval(-16.34,10.96,6.91,8.57,0xff638bd0)
  v.oval(-16.84,-1.04,11.2,19.,face.INK)
  if k>0:
   with v.at():
    rim=sk.Path();rim.addOval(xywh(-16.72,0.,18.14,43.7))
    v.clipshape(rim)
    v.oval(-16.67,11.,10.72,13.07,0xffd799a2,.45*k)
    v.oval(-16.34,10.96,6.91,8.57,0xffffc182,.51*k)
    v.oval(*origin,8.6,10.3,0xffffba80,.188*k)
    corona(v,origin,c,h,2.037,.58*k)
  v.oval(-20.41+.043*(g-23),-5.25+.091*(g-23),5.23,7.65,C)
  v.oval(-11.8,-.3,3.56,4.02,C)
  v.dot(-16.7,11.78,1.9,C)
  if d:
   q=origin+.44*(np.array([-14.91,5.1])-origin)
   v.star(*q,5.01*d,C,1.,52.-g,1.137)
def install():face.gaze=iris
