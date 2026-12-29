"""Carry the existing dusk grade to the foreground during the final pullback.

Append to GentlePalm01. The optical ramp is still exactly 238 units long.
Only the extent of the painted rectangle changes, so its last colour can
continue to the bottom clip when the new camera reveals the near water.
"""
from functools import wraps

import skia as sk
import lead6_tide


def install():
    old = lead6_tide.gradient
    if getattr(old, '_shore68', False):
        return

    @wraps(old)
    def gradient(v, x0, x1, y0, y1, inks, stops):
        if (not 12438. < v.t * 60. < 12852. or y1 >= 1080. or
                x0 != -8. or x1 != 1930. or abs(y1-y0-238.) > .001):
            return old(v, x0, x1, y0, y1, inks, stops)
        p = sk.Paint(AntiAlias=True)
        p.setShader(sk.GradientShader.MakeLinear([(0., y0), (0., y1)], inks, stops))
        # Clamp to the same last ink, under the existing surface clip.
        v.c.drawRect(sk.Rect.MakeLTRB(x0, y0, x1, 1091.), p)

    gradient._shore68 = True
    lead6_tide.gradient = gradient
