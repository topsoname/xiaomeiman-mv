"""Follow the painted face of the first wave all the way to the lower frame.

Append after oa_scene in Pierside01 and Distant02. The floor matte still
comes from the moving crest. Its depth colour and fade keep the existing
245-unit profile, even when the low camera sees beyond the last stop.
"""
from functools import wraps

import skia as sk
import oa_breach
from paper import WH, pm


def install():
    old = oa_breach.wall
    if getattr(old, '_shore69', False):
        return

    @wraps(old)
    def wall(v, l, t, r, b, colors, stops):
        if (not 9958. < v.t * 60. < 9991. or b >= 1080. or
                l != -47. or r != 2104. or abs(b-t-245.) > .001):
            return old(v, l, t, r, b, colors, stops)
        p = sk.Paint(pm(WH))
        p.setShader(sk.GradientShader.MakeLinear([(0., t), (0., b)], colors, stops))
        v.c.drawRect(sk.Rect.MakeLTRB(l, t, r, 1088.), p)

    wall._shore69 = True
    oa_breach.wall = wall
