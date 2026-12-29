"""The narrow dark keyline on a departing sparkle is useful against the
white back rim only. Keep its lower end inside the thickness of the lip.
The luminous star, beads and all existing projection curves are retained.
"""
from contextlib import contextmanager
from functools import wraps
from paper import polygon
import numpy as np
import starwell
enabled=True
class Under:
 def __init__(self,v,m):
  self._v=v
  # Find a continuous cutting plane fully inside the physical rolled lip.
  # Lower = +y. Beyond its outer ends the aperture is already in clear sky.
  reach=121.*m.m
  base=24.9*m.k
  assert reach<base-1.
  d=-218.*m.k+.5*(reach+base)
  p=m.axis(np.asarray([-790.,790.,790.,-790.]),np.asarray([-958.,-958.,d,d]))
  self._guard=polygon(p)
  self._roll=m.axis(0.,1.)
  self._level=d
 def __getattr__(self,k):return getattr(self._v,k)
 @contextmanager
 def at(self,x=0,y=0,s=1,r=0,v=None):
  with self._v.at():
   if v is not None and .001<s<.4 and abs(v-s*1.16)<1.e-7 and self._roll[0]*x+self._roll[1]*y+116.*s+5.8>self._level:
    self._v.clipshape(self._guard)
   with self._v.at(x,y,s,r,v):
    yield self
def install():
 old=starwell.exhale
 if getattr(old,'_wick163',False):return
 @wraps(old)
 def glint(v,q):
  if enabled and 7872.<=q.t*60.<7965.:
   return old(Under(v,q.m),q)
  return old(v,q)
 glint._wick163=True
 starwell.exhale=glint
