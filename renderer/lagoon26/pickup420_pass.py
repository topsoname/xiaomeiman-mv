"""One quiet breath between raising the paw and touching the shutter.

Append after headway291_pass on V68 FarView84_01, frames [11040,11085).
The physical button, pressure, camera rail and real shutter keep their timing.
"""
from copy import copy
from functools import wraps

from paper import S
from surf6_glass import MARK


def _pulse(n, start, crest, leave, end):
    return S(n, start, crest)*(1.-S(n, leave, end))


def _poise(r):
    n = (r.t+MARK)*60.
    k = _pulse(n, 11044.25, 11050.75, 11078.12, 11084.59)
    if k <= 0.:
        return r

    # One arc in the coordinate system of the actual release. The old
    # shoulder and toe rig still project their four pads into the view.
    gap = 36.15-(36.15-29.52)*S(n, 11044.6, 11054.99)
    gap += 3.46*S(n, 11054.99, 11067.6)
    gap -= (29.52+3.46-27.12)*S(n, 11067.6, 11086.83)
    q = copy(r)
    q.gap = r.gap+k*(gap-r.gap)
    q.y = -225.-q.gap
    return q


def install():
    import detent
    import puma29
    import shorepaw

    if getattr(shorepaw.mount, '_pickup420', False):
        return
    previous_arm = shorepaw.mount
    previous_look = detent.gesture
    previous_focus = puma29.veil

    @wraps(previous_arm)
    def arm(q, f, r, *args):
        return previous_arm(q, f, _poise(r), *args)

    @wraps(previous_look)
    def look(f, r, style=0):
        q = previous_look(f, r, style)
        # Watch the gap, then open the lids just ahead of the wrist.
        # Keep the reflected pinlights inside the lower eyelids.
        n = (r.t+MARK)*60.+2.35
        if 11045.88 < n < 11081.17:
            low = _pulse(n, 11045.88, 11055.53, 11057.39, 11069.83)
            high = _pulse(n, 11060.74, 11068.07, 11069.81, 11081.17)
            q.eye += .925*complex(.041*low-.032*high, -.318*low-.367*high)
            q.lids = tuple(min(1., s-.169*(1.-.136*j)*low+.045*high)
                           for j, s in enumerate(q.lids))
        return q

    @wraps(previous_focus)
    def focus(t):
        # Let the existing rack focus leave the engraving a little earlier.
        # The established depth and end values stay intact.
        k = previous_focus(t)
        n = t*60.
        return k+(1.-k)*.43*_pulse(n, 11042.6, 11057.83, 11063.7, 11078.5)

    arm._pickup420 = True
    shorepaw.mount = arm
    detent.gesture = look
    puma29.veil = focus
