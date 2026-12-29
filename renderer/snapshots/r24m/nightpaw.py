"""Reach a little way past the silhouette, with a visible wrist.
At contact, pad 2, the top of that toe and the point of the star
are all evaluated in the same local camera."""
from pupseat import *
from dataclasses import dataclass

A=local(1207.,534.,-87.)
E=local(1340.,569.,-151.)
B=local(1426.,411.,-72.)
@dataclass(frozen=True)
class Reach:
 x:float=1427.
 y:float=411.
 z:float=-73.
 angle:float=23.
 bank:float=-4.
 dip:float=7.
 squash:float=.0
WAVE=((-54.,.0),(-62.,-19.,-68.,-53.,-59.,-76.),
   (-55.,-87.,-49.,-93.,-40.,-94.),
   (-35.,-107.,-21.,-119.,-5.,-111.),
   (6.,-118.,25.,-109.,31.,-96.),
   (42.,-95.,53.,-82.,54.,-70.),
   (68.,-58.,67.,-33.,57.,-4.),(53.,.0))
SPOTS=((-38.,-65.,9.6,14.,-14.),(-14.,-84.,10.7,15.6,-4.),
       (13.,-81.,10.6,14.7,15.),(34.,-61.,9.6,13.2,23.))
CUSHION=((-29.,-31.),(-28.,-48.,-12.,-62.,1.,-62.),
  (16.,-62.,27.,-50.,28.,-34.),
  (29.,-23.,20.,-17.,12.,-20.),
  (.0,-25.,-3.,-20.,-14.,-22.),(-26.,-22.,-29.,-26.,-29.,-31.))
def pos(p):return complex(*project(p))

class Pad:
 def __init__(self,s,q=Reach()):
  self.c=s.c
  self.act=q
  a=s.breath(A)
  target=local(q.x,q.y,q.z)
  pole=vec(.14-.412*S(q.y,384.,519.),1.173-.257*S(q.y,410.,540.),-1.054-.636*S(q.y,396.,547.))
  self.upper,self.front,e,b,self.extension=bend(A,E,B,a,target,pole)
  self.a,self.e,self.b=pos(a),pos(e),pos(b)
  self.m=r=Bone(local(.0,.0,.0),Rxyz(q.dip,q.bank,q.angle),b)
  def pad(A):
   x,y=project(A).T
   w=smooth(y,-53.,-110.)
   A[...,1]+=q.squash*6.*w
   A[...,0]+=x*q.squash*.081*w
   return r(A)
  self.pad=Fabric(pad,0.)
  self.heel=self.pad(-54.,.0)
  self.spot=self.pad(-18.,-114.)
  self.toe=self.pad(31.,-96.)
  self.press=self.pad(-15.,-84.)
  self.axis=unit(self.spot-self.b)
 @cached_property
 def outline(self):
  a,e,b=self.a,self.e,self.b
  middle=lerp(.51*a+.49*b,e,.878)
  band=unit(b-a)
  r=self.axis
  start=self.pad(-54.,.0)
  end=self.pad(53.,.0)
  y=.79j*band
  left=middle-1.j*band*63.
  right=middle+1.j*band*67.
  root=a-y*62.
  tip=a+y*77.
  return shape(xy(root),
      stamp(a-1.j*band*52.,left-.297*(b-a),left),
      stamp(left+.2*(b-a),start-32.*r,start),
      *self.pad.controls(WAVE)[1:],
      stamp(end-56.*r,right+.203*(b-a),right),
      stamp(right-.242*(b-a),tip+18.*band,tip),
      stamp(tip-78.*band,a-48.*band,root),())
 def paint(self,v):
  p=self.outline
  c=self.c
  v.path(p,c.back)
  x=self.b
  d=unit(self.b-self.e)
  axis=unit(self.axis+d)
  with v.at():
   v.clipshape(p)
   mid=x-axis*53.
   v.curve([xy(mid-axis*20.+110.j*axis),stamp(mid-52.j*axis+axis*58.,mid-50.*axis-37.j*axis,mid-110.j*axis),
      xy(x+181.*axis-130.j*axis),xy(x+181.*axis+130.j*axis),()],c.face)
   color=mix(c.blush,c.inner,.46)
   for xx,yy,w,h,a in SPOTS:
    ops=[]
    k=.5522847498
    def mappt(x,y):return xy(complex(xx,yy)+turn(a)*(x*w+1j*y*h))
    ops.append(mappt(-1.,.0))
    for j in range(4):
     t=turn(j*90.)
     pts=[u*t for u in [-1.-k*1j,-k-1j,-1j]]
     ops.append(sum([mappt(z.real,z.imag)for z in pts],()))
    self.pad.mark(v,ops,color)
   self.pad.mark(v,CUSHION,color)
  v.path(p,c.line,7.7)

def show(v,s,p,rim=False):
 c=s.c
 if rim:
  for q in (*s.outline,p.outline,s.face.outline()):v.path(q,c.shade,16.)
 s.rear(v)
 p.paint(v)
 s.weight(v)
 s.medal(v)
 s.face.paint(v)
