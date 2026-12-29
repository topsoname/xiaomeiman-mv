"""Keep finger interior strokes inside the hand turning over the upper arm.
The palm-side continuation naturally becomes visible again as it rolls up.
No re-posed bones, no retimed action, and no callbacks on shared paints.
"""
from functools import wraps
import palmrim
from paper import sk,S,lerp
def install():
 if getattr(palmrim.Eased,'_finish6_fingers',False):return
 original=palmrim.Eased.ink
 @wraps(original)
 def roll(self,v):
  t=self.a.g.t
  if not 205.5<t<206.25:return original(self,v)
  # The near pass is clipped against the whole arm. While the two
  # limbs overlap, this lets a secondary ten-unit pinky crease land
  # on the biceps behind the hand. Confine *only* this small area
  # to the palm. Leave the nail and all the other webs alone.
  low=self.d[4].low
  p=lerp(low[0],low[1],.133+.058*S(self.a.t,205.3,206.18))
  disc=sk.Path().addCircle(float(p.real),float(p.imag),12.66)
  spill=sk.Op(disc,self.front,sk.PathOp.kDifference_PathOp)
  if spill.isEmpty():return original(self,v)
  with v.at():
   v.clipshape(spill,True)
   return original(self,v)
 palmrim.Eased.ink=roll
 palmrim.Eased._finish6_fingers=True
