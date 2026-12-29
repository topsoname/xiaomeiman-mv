"""The kitten moves through the light of her own photograph."""
from paper import *
from relay import pool
from indicate import turn,xy
import pinwheel,catline,kitlook,pounce
from vane_flight import push
class Coat(Paper):
 def __init__(self,v,q):
  self.__dict__.update(v.__dict__)
  self.animal=q
 def edge(self,p,x,y,col,a):
  with self.at(x,y):
   self.clipshape(p,True)
   self.all(col,a)
 def path(self,p,c,sw=0.,a=1.):
  super().path(p,c,sw,a)
  if sw!=0. or c not in (kitlook.FUR,kitlook.SHELL) or a<.98:return
  x=p.getBounds()
  if x.height()<16. or x.width()<17.:return
  q=self.animal
  s=q.s
  # Key from the right of the print. Use a single cutout per filled patch,
  # so its interior tangents never become extra ink lines.
  head=abs(x.width()-122.)<.02 and abs(x.height()-96.)<.02
  with self.at():
   self.clipshape(p)
   r=1.24 if head else .772*s
   self.edge(p,-3.28*r,3.67*r,0xffffdda0,.632)
   self.edge(p,2.94*r,-4.88*r,0xffd3abcd,.279)
   if head:
    pool(self,29.,-15.,59.,42.,0xffffd39b,.267)
    self.edge(p,-1.39,2.11,0xffffefc7,.839)
   elif x.width()>125.*s:
    with self.at(*xy(q.head),s,kitlook.BANK(q.t)):
     self.oval(-6.15,9.12,122.84,97.18,0xffbf8c84,.194)
    z=q.boat.local(q.mass)
    with self.at(*xy(q.boat.p),1.,q.boat.angle):
     pool(self,z.real,-1.,108.,45.,0xff8b9cca,.216)
def body(v,q):
 catline.body(Coat(v,q),q)
def install():
 if getattr(pinwheel,'_vane_contact',False):return
 pinwheel._vane_contact=True
 freeze=pinwheel.floating
 action=pinwheel.draw
 def floating(t,card):
  z,r,a=freeze(t,card)
  if getattr(card,'_vane_active',False):
   # The old solution met the flower's cream margin. The pad presses
   # a few pixels farther so the dyed part actually reaches the toe.
   bed=S(t,1.106,pinwheel.MEET)*(1.-S(t,pinwheel.FREE,1.536))
   z+=(3.89+.81*pinwheel.pressure(t))*bed*turn(a-18.)
  return z,r,a
 def play(v,t,card):
  if not getattr(card,'_vane_active',False):return action(v,t,card)
  q=push(t,1.018,pounce.TAP,1.589)
  if q>.002:
   z,r,a=floating(t,card)
   pool(v,*xy(z+turn(a-18.)*r*.768),74.,68.,0xffffb965,.334*q)
  action(v,t,card)
 pinwheel.floating=floating
 pinwheel.draw=play
