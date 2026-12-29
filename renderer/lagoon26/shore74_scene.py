"""GoldRim01. Keep the daylight reflected below the sun as the window becomes an eye.

The two drawings of the bay are exposed independently. Carry their shared colour
through the overlap in the original water coordinates, before the ferry and lids.
"""
from copy import copy

from paper import S, lerp
from relay import pool
import reflection
import throughtrain


def _transfer(v, q):
    f = 60. * q.t
    m = q.water
    pane = (1. - m) * throughtrain.ride(q.t)
    iris = m * S(q.t, 49.639, 49.966)
    missing = max(0., 1. - pane - iris)
    fade = S(f, 2970.45, 2979.) * (1. - S(f, 2991., 2998.61))
    k = fade * missing * (.51 + .36 * m)
    if k < .001:
        return

    x, y, r = q.sunx, q.horizon, q.r
    # Mirror the low sun along the waterline. There is no extra moving mark.
    pool(v, x, y - .041*r, .854*r, .439*r, 0xffffac4b, .177*k)
    pool(v, x, y + .068*r, 1.03*r, .204*r, 0xffffc55b, .489*k)
    pool(v, x, y + .030*r, .660*r, .053*r, 0xffffdc8c, .526*k)
    # As the horizon contracts, hand the height off to ocular.window's 109-unit path.
    h = lerp(.56*r, .46*109.*q.h, m)
    pool(v, x, y + .835*h, .734*r, h, 0xffffae43, .265*k)


def install():
    land = reflection.Lens.land
    if getattr(land, '_shore74', False):
        return
    ferry = reflection.eye.boatlight

    def bay(self, v):
        if 2970.45 < 60.*v.t < 2998.61:
            v = copy(v)
            v._shore74_projection = self
        return land(self, v)

    def launch(v, *args, **kwargs):
        lens = getattr(v, '_shore74_projection', None)
        if lens is not None:
            _transfer(v, lens)
        return ferry(v, *args, **kwargs)

    bay._shore74 = True
    reflection.Lens.land = bay
    reflection.eye.boatlight = launch
