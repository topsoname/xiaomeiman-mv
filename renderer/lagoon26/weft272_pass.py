"""From tide to thread. The reflection continues to be occluded by lid and
pupil. A little V of white water is handed off to the existing linen model."""
import numpy as np
from dataclasses import dataclass
from math import pi
from paper import S,C,lerp
import daytide as world,afterglow,lightskipper as boat
from stagebody import smooth
@dataclass(frozen=True)
class Travel:
 start:float
 run:float
 lift:float
 scale:float
 sweep:float
 swell:float=1.
 timing:float=0.
 handoff:float=.0
 drape:float=.0
 drag:float=.0
FILM=Travel(9322.68,30.,46.,.267,31.5,1.029,-1.978,16.88,57.,19.)
def active(t):
 if FILM.start<60.*t<9369.43:return FILM
def courses(w,r,p):
 x,y,a,scale=r
 if not p:return r
 t=w.t*60.
 u=S(t,p.start,9345.45)*(1.-S(t,9352.8,9369.43))
 s=S(t,p.start,9344.6)*(1.-S(t,9347.08,9364.639))
 return x-u*p.sweep,y+1.4*s,a,scale*(1.+p.scale*s)
def profile(w,original,r,k,p):
 """Two lips of a single crest. Lift travels downwind. The leading edge
 starts out tapered under the ferry's stern. The water becomes the upper fold;
 the foam following sets the position of the row of blue stitches."""
 s=w.t*60.
 r,k=np.broadcast_arrays(r,k)
 x,y=np.moveaxis(original,-1,0)
 t=p.timing
 phase=S(s,p.start,9347.+t)
 crest=S(s,p.start+1.9,9349.45+t)*(1.-S(s,9348.42,9356.49))
 swell=phase*(1.-S(s,9346.23,9356.16))
 roll=S(s,p.start+.86,9346.17+t)*(1.-S(s,9344.8,9356.8))
 lip=.5-.5*k
 belly=np.sin(np.pi*r).clip(.0,1.)**.824
 lace=smooth(r,.218,.801)
 # The far side of the wake curls. It does not read as a rectangle
 # until it leaves the iris. Follow the red pennant to the left.
 pressure=(.13+.87*lip)*(lace+.319*bulge(r,s)*belly)
 wedge=lerp(1.-smooth(r,.775,1.),1.,S(s,9342.+t,9351.62))
 top=crest*p.lift*pressure*lerp(.336,1.,wedge)
 drift=p.run*roll*r**1.273
 broad=belly*11.093*p.swell*swell
 draw=2.*pi*(1.261*r-(s-9326.)*.022)
 white=4.9*p.swell*swell*belly*np.sin(draw+.183)
 slide=4.77*swell*lip*np.sin(draw-.44)*belly
 high=crest*lip*smooth(r,.031,.516)*smooth(r,.957,.697)
 # Water forms a tapered edge. Only once clear of the iris does it
 # acquire the two corners and straight ends of the cloth.
 amount=(1.-S(s,9345.7,9353.22))
 end=smooth(r,.794,1.)*amount
 top=lerp(top,.108*crest*p.lift,end)
 broad*=1.-.447*end
 white*=1.-.668*end
 # Begin inside the heel of the hull. Bend must stay continuous from
 # the aft quarter until the occluding layer comes forward.
 drift-=phase*8.*(1.-smooth(r,.0,.34))*(1.-S(s,9350.14,9356.6))
 return np.stack((x+drift+slide-5.4*high,y-top+broad*k+white-2.4*high),axis=-1)
def bulge(r,s):
 return np.exp(-((r-.426-.011*(s-9326.))/.143)**2)
def wave(time,r,k,xy,p):
 # As the corner overtakes the boat, the bottom edge is still held by
 # the water. Let it unroll from the right of frame towards the pennant.
 r,k=np.broadcast_arrays(r,k)
 x,y=np.moveaxis(xy,-1,0)
 a=.5-.5*k
 # Wait until the fold has fully turned before exposing the underside.
 release=S(time,9356.81,9361.11)
 grow=S(time,9354.55,9360.53)*(1.-S(time,9360.217,9369.27))
 soft=S(time,9354.25,9358.23)*(1.-S(time,9358.34,9366.959))
 push=S(time,9357.548,9362.1)
 edge=soft*(1.-smooth(r,.004,.815))*(1.-.039*(1.-a)*push)
 up=grow*(1.-smooth(r,.207,.719))*(.785+.195*release)*(1.-.217*(1.-a)*release)
 return np.stack((x+p.drag*edge,y+p.drape*up),axis=-1)
class Water:
 def __init__(self,v,d,p):
  self.v=v;self.d=d
  self.origin=d.liner()
  f=d.t*60.
  self.amount=S(f,p.start,9336.82)*(1.-S(f,9348.,9359.55))
  self.m=v.c.getTotalMatrix()
 def __getattr__(self,k):return getattr(self.v,k)
 def poly(self,points,c,sw=0,a=1,close=False):
  if sw>0. and c==world.L and len(points)==10:
   x,y,angle,z=self.origin
   p=self.m.mapXY(*points[5])
   dx=p.x()/self.k-x
   dy=p.y()/self.k-y
   fall=(S(dx,8.,49.)*(1.-S(dx,202.,233.))*(1.-S(abs(dy+18.),54.,81.)))
   a*=1.-.968*self.amount*fall
  self.v.poly(points,c,sw,a,close)
def install():
 if getattr(world,'_weft272',False):return
 world._weft272=True
 orig=world.Daybreak.liner;fare=world.Plume
 behind=boat.trailing;silk=world.thread
 face=afterglow.Bay.shipmark
 def course(self):
  return courses(self,orig(self),active(self.t))
 def mark(self,v):
  p=active(self.t)
  if p and self.t<world.LEFT:
   d=world.Daybreak(self.t)
   with v.at():
    v.c.resetMatrix();v.c.scale(v.k,v.k)
    return d.hull(v)
  return face(self,v)
 class Ripple(fare):
  def map(self,r,k):
   q=super().map(r,k)
   p=active(self.world.t)
   if p and self.world.t*60.<9356.8:
    q=profile(self.world,q,r,k,p)
   if p and self.world.t*60.>9353.93:q=wave(self.world.t*60.,r,k,q,p)
   return q
 def soft(v,u):
  behind(v,u)
  p=active(v.t)
  if not p:return
  F=v.t*60.
  if F>=9349.62:return
  solid=S(F,p.start,9342.77+p.timing)
  a=solid*(1.-S(F,9348.6,9349.62))
  if a<=.0001:return
  h=Ripple(world.Daybreak(v.t))
  with v.at():
   # Retain the cornea/lid clip in device space. Return to the same
   # waterline as the developable cloth, before scale of the ship.
   v.c.resetMatrix();v.c.scale(v.k,v.k)
   v.poly(h.edges(),C,a=a,close=True)
   if h.t<-.485:world.blend(v,a,silk,h,earlier(v.t,p))
 def earlier(t,p):
  return t-world.LIFT+p.handoff/60.*(1.-S(t*60.,9334.,9367.99))
 def thread(v,h,s):
  p=active(v.t)
  return silk(v,h,earlier(v.t,p) if p else s)
 base=afterglow.Bay.stripes
 def stripes(self,v):
  p=active(self.t)
  if p and self.t*60.<9359.55:
   v=Water(v,self if isinstance(self,world.Daybreak) else world.Daybreak(self.t),p)
  return base(self,v)
 afterglow.Bay.stripes=stripes
 world.Daybreak.liner=course
 afterglow.Bay.shipmark=mark
 boat.trailing=soft
 world.Plume=Ripple
 world.thread=thread
