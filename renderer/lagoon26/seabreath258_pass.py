"""One arc from the white whale's wake to the poised fingertip.

Append after the V52 seaedge30 or reed30 stack.  Keep both native flower
models, the moon/profile exposure, the hand pose and every touch sample.
"""
from functools import wraps
from math import floor

# The wake takes the bloom a little down and aft.  The girl reaches up
# through its turn.  Positions are offsets in the common 1920 drawing,
# not positions pinned to a particular pose of the hand or to the frame.
_WIND = (4+21j, 42+70j, 44+98j, -11+79j, -49+51j, -32+24j, -9-4j)
_FIRST, _LAST = 10120., 10211.


def drift(f):
    """Compact cubic B-spline, zero position, speed and curvature at both ends."""
    if f <= _FIRST or f >= _LAST:
        return 0j
    n = len(_WIND)
    u = (f-_FIRST)*(n+3)/(_LAST-_FIRST)
    i = floor(u)
    s = u-i
    b = ((1-s)**3, 4-6*s*s+3*s**3, 1+3*s+3*s*s-3*s**3, s**3)
    return sum(_WIND[k]*b[k-i+3] for k in range(max(0,i-3), min(n,i+1)))/6.


def install():
    import breathingsea, offering, pollen
    lead, follow = breathingsea.flower, offering.reach
    if getattr(lead, '_seabreath258', False):
        return

    @wraps(lead)
    def airborne(t):
        where = lead(t)
        d = drift((166.14+t)*60.)
        if not d:
            return where
        p, r, h = where
        return p+d, r, h

    @wraps(follow)
    def reaching(u):
        where = follow(u)
        d = drift((169.39+u)*60.)
        if not d:
            return where
        tr, tip, (x, y, r, h), arm = where
        if u < 0.:
            # During the prelap the iris must look at the plume's moving
            # flower, not the hand shot's held first sample.
            p, _, _ = lead(u+3.25)
            x, y = p.real, p.imag
        return tr, tip, (x+d.real, y+d.imag, r, h), arm

    airborne._seabreath258 = True
    breathingsea.flower = airborne
    # Pollen binds this callable on import, elation resolves it per pose.
    # Keep the three orbiting lights, corolla and sightline on one point.
    offering.reach = pollen.reach = reaching

    glints = pollen.jewels

    @wraps(glints)
    def cover(u):
        points = glints(u)
        if 0. <= u < .212:
            # The plume paints its three stars at full strength. Let the
            # near star yield to the finger over the rest of the exposure.
            p, size, a = points[0]
            s = u/.212
            return [(p, size, 1.-(1.-a)*s*s*(3.-2.*s)), *points[1:]]
        return points

    pollen.jewels = cover
