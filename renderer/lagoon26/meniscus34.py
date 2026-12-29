"""Project the waiting cat and the harbour through a spherical cap.
Screen coordinates: x right, y down, z towards our eye.
r is the radius of curvature. An orthographic viewer receives the ray
along +z when the incident ray is inclined twice the normal's angle.
"""
from paper import *
import stroll34 as kerb
from dataclasses import dataclass
@dataclass(frozen=True)
class Street:
 R:float=318.
 cat:float=366.
 ledge:float=156.
 dx:float=1.7
 horizon:float=9.
 h:float=1.
def solve(p,R=318.):
 x,y,z=p.T
 d=np.hypot(x,y)
 u=.5*np.arctan2(d,z+.5*R)
 for i in range(3):
  a=np.sin(u);b=np.cos(u);h=2*a*b;k=b*b-a*a
  height=z+R*(1.-b)
  u-=((R*a-d)*k+height*h)/(R*b*k+2.*height*k+(2.*d-R*a)*h)
 m=R*np.sin(u)/np.maximum(d,1e-8)
 return (np.stack((x*m,y*m),axis=-1),np.maximum(m,1.e-9))
class Set(Paper):
 # The marching paws use the same drawing and ink hierarchy as the
 # original black kitten. Retain the unpainted curves, never a bitmap.
 def __init__(self,t,param):
  self.tiny=sk.Surface(2,2)
  super().__init__(self.tiny.getCanvas(),t)
  self.parameter=param
  self.strokes=[];self.points=[];self.depth=.0
  self.plane=param.cat
  self.layer='kitten'
 def path(self,p,c,sw=0,a=1):
  t=sk.Path();p.transform(self.c.getTotalMatrix(),t)
  verts=t.countPoints()
  ops=tuple(int(v)for v in t.getVerbs())
  z=self.plane+self.depth
  start=len(self.points)
  pts=t.getPoints(verts)
  self.points.extend((v.x(),v.y(),z)for v in pts)
  self.strokes.append((start,len(self.points),ops,c,float(sw),float(a),self.layer))
 def dot(self,x,y,r,c,a=1,sw=0):
  p=sk.Path();p.addCircle(x,y,r);self.path(p,c,sw,a)
 def oval(self,x,y,w,h,c,a=1,sw=0):
  p=sk.Path();p.addOval(xywh(x,y,w,h));self.path(p,c,sw,a)
 def line(self,x,y,X,Y,c,w=3.,a=1):self.curve([(x,y),(X,Y)],c,w,a)
 def world(self):
  parm=self.parameter
  t=self.t
  # House fronts facing the glass. Fix horizontal parallax in the world,
  # independent of the wind turning the housing.
  self.plane=1984.
  self.layer='far'
  with self.at(.0,parm.horizon*11.):
   self.curve([(-2130.,262.),(-1039.,19.,-915.,-238.,-276.,-92.),(866.,71.,791.,-271.,1543.,-179.),
          (2053.,-125.),(2220.,956.),(-2201.,893.),()],0xff456692,0.,.82)
   self.curve([(-2106.,-4.),(0.,-4.),(2106.,-4.),(2176.,951.),(-2176.,950.),()],0xff3b527e)
  self.plane=963.
  self.layer='street'
  # The back of the sea wall rises a little behind the kitten's feet.
  self.curve([(-1140.,144.),(-692.,144.),(-348.,144.),(.0,144.),(348.,144.),(692.,144.),(1140.,144.),
        (1140.,893.),(-1140.,893.),()],0xff34537f)
  self.plane=parm.cat+128.
  self.curve([(-973.,parm.ledge+43.),(-465.,parm.ledge+43.),(-246.,parm.ledge+43.),(.0,parm.ledge+43.),
        (246.,parm.ledge+43.),(465.,parm.ledge+43.),(973.,parm.ledge+43.),(973.,865.),(-973.,865.),()],0xff1b3358,.0,.68)
  self.layer='kitten'
  self.plane=parm.cat
  with self.at(parm.dx,parm.ledge,parm.h):
   self.rig=kerb.performance(self,t)
  return self
def paint(v,strokes,xy,mag,palette):
 pts=list(map(tuple,xy.tolist()))
 for i,j,ops,c,w,a,key in strokes:
  path=sk.Path.Make(pts[i:j],ops,[.7071067811865476]*ops.count(3),sk.PathFillType.kWinding)
  if w>0:w*=mag[i:j].mean()
  c,a=palette(key,c,a)
  if a>.0:v.path(path,c,w,a)
