"""The open half-star's implicit fill edge belongs outside each wood face.
For Cape07 only, installed after ns_scene+clarity28. No state on the canvas.
"""
from math import radians,cos,sin
from paper import sk
import rooflight as roof

def _outside():
    clip=sk.Path(roof.CLIP)
    clip.lineTo(roof.WIDTH+9.,roof.K2)
    clip.lineTo(roof.WIDTH+9.,roof.K1)
    clip.close()
    return clip

_OUTER=_outside()

class _Leaf:
    """Keep the visible stroke and hinge intact. Only change inverse clipping."""
    def __init__(self,canvas):self._v=canvas
    def __getattr__(self,key):return getattr(self._v,key)
    def clipshape(self,p,inv=False):
        return self._v.clipshape(_OUTER if inv and p is roof.CLIP else p,inv)

def install():
    original=roof.Lens.door
    if getattr(original,'_off_leaf',False):return
    def door(self,v,side,i):
        if i==3 and 133.712<=self.t<134.995:
            a=radians(roof.opening(self.t,side))
            # Explicitly restrict the clip to the illuminated face.
            if (self.c*roof.FOCAL-roof.ZA)*cos(a)-roof.PIVOT*sin(a)>1.41:
                v=_Leaf(v)
        return original(self,v,side,i)
    door._off_leaf=True
    roof.Lens.door=door
