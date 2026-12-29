"""Ahead of the phase sequence the moon is in the sky. Keep it at an
infinite focus distance until the last shutter has nearly cleared frame."""
from paper import *
from functools import cached_property
from softstop26 import e
import ns_scene,ns_harbor as h,shutter
from indicate import xy
dolly=h.design
arc=h.moon_arc
class Night(h.Tide):
 @cached_property
 def rotation(self):return S(self.t,136.065,137.066)
 @cached_property
 def first_moon(self):
  b=self.rotation;dest=self.location(0)
  x=lerp(1122.-9.*cos(.799*self.u),dest.real,b)
  y=lerp(346.,dest.imag,b)-96.*sin(pi*b)
  r=lerp(95.,32.,S(b,.032,.971))
  return complex(x,y),r
 @cached_property
 def river(self):
  # The glitter path follows the real reflected light until the stars
  # are developed in sequence.
  shift=S(self.t,136.723,137.615)
  return lerp(self.first_moon[0].real,super().river,shift)
class AstralChart:
 def __init__(self,night):self._q=night
 def __getattr__(self,k):return getattr(self._q,k)
 @property
 def u(self):return self._q.u-.484*(1.-S(self.t,136.866,138.761))
def rising(v,q):
 return arc(v,AstralChart(q)if 136.22<q.t<138.761 else q)
class Wood(h.Louver):
 def frame(self,v,*args):
  k=S(self.t,135.481,136.135)
  blur=3.78*k
  if blur>.125:
   p=sk.Paint(Alpha=round(255.-22.*k-69.*e(self.t,135.537,135.856,136.305)))
   p.setImageFilter(sk.ImageFilters.Blur(blur,blur,sk.TileMode.kDecal))
   v.c.saveLayer(None,p)
  super().frame(v,*args)
  if blur>.125:v.end()
def wheel(t,i):
 if not 135.39<=t<136.759:return dolly(t,i)
 obj=Wood(t)
 b=S(t,135.432,136.582)
 obj.center-=complex(328.,-3.9)*b
 obj.size*=1.+2.369*(.186*b+.814*b*b)
 obj.bank*=1.-b
 return obj,S(t,136.11,136.411),S(t,136.088,136.358)
def install():
 ns_scene.install()
 if getattr(h,'_tidal',False):return
 h._tidal=True
 h.Tide=Night
 h.moon_arc=rising
 h.lens.design=wheel
 shutterprev=shutter.samples
 def angle(t):
  if 135.574<t<136.42:
   n,base=shutterprev(t)
   return max(n,5),lerp(base,.431,e(t,135.574,135.841,136.42))
  return shutterprev(t)
 shutter.samples=angle
