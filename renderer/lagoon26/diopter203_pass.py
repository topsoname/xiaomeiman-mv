"""Keep the photographer and the button in focus as the lens withdraws.

Append to the four V45 stacks from SnowLens52_01 through Lacquer58_01.
The raised front assembly alone is closer to the viewer than the top plate.
"""
from functools import wraps

from paper import sk
import releaser


def _ramp(n, a, b):
    u = min(1., max(0., (n-a)/(b-a)))
    return u*u*u*(10.+u*(6.*u-15.))


def install():
    original = releaser.barrel
    if getattr(original, '_diopter203', False):
        return

    @wraps(original)
    def barrel(v, f, angle, opn, detail=1.):
        n = v.t*60. - 11100.
        if not 32.44 < n < 65.38:
            return original(v, f, angle, opn, detail)
        # The indicator supplies the lead. Hold until the lid begins
        # to open and resolve the glass before the engraved ring stops.
        spread = _ramp(n, 32.44, 43.68) * (1. - _ramp(n, 47.38, 65.38))
        sigma = 2.26 * spread
        if sigma < .061:
            return original(v, f, angle, opn, detail)

        # Local to the original camera projection. Include the physical
        # lip with the glass, leaving the body and live contact untouched.
        p = sk.Paint()
        p.setImageFilter(sk.ImageFilters.Blur(sigma, sigma, sk.TileMode.kDecal))
        v.c.saveLayer(sk.Rect.MakeLTRB(-53., 10., 475., 525.), p)
        try:
            return original(v, f, angle, opn, detail)
        finally:
            v.c.restore()

    barrel._diopter203 = True
    releaser.barrel = barrel
