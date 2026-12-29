"""Echo the opening red ear cue when the kitten recognizes the release.

Append to V64 UnderPier57_05 through UnderPier57_07. Only the wide view's
shorefocus.alert is replaced. The lens glint, press and chime are separate.
"""
from functools import wraps
from math import radians, sin

import kitlook
import notice
import shorefocus
from indicate import turn, xy
from paper import R, S


def _tip(q):
    # The outer cubic on the flower ear ends at (16, -45) in
    # kitlook.earpiece. Follow the posed tip rather than the flower pin.
    side = sin(radians(q.yaw))
    seam = complex(-16. * (.97 + .23 * side), -45. * (.99 + .09 * side))
    local = kitlook.earbase(-1., q.yaw, q.pitch)
    local += turn(kitlook.tilt(-1., q.age)) * seam
    return q.head + q.s * turn(q.tilt) * local


def _saw_it(v, u, f):
    # Let the lids open first. Ease away before the next lyric settles.
    a = S(f, 10981.6, 10990.6) * (1. - S(f, 10993.35, 11002.7))
    if a < .001:
        return
    q = notice.Take(u)
    angle = -122. + .8 * q.tilt
    origin = _tip(q) + (-16. + 3. * S(f, 10993.6, 11003.)) * turn(angle)
    length = 29.25 * (.28 + .72 * a)**.85
    width = 7.91 * (.32 + .68 * a**.7)

    # Same shape as firstroll.mechanics, with a slight outward release.
    for j in (-1, 0, 1):
        d = turn(angle + j * 23.)
        start = origin + 35.75 * d
        end = start + d * length * (.78 if j else 1.)
        v.line(*xy(start), *xy(end), R, width, a**.6)


def install():
    old = shorefocus.alert
    if getattr(old, '_notice377', False):
        return

    @wraps(old)
    def alert(v, u):
        f = v.t * 60.
        if 10972. < f < 11026.:
            return _saw_it(v, u, f)
        return old(v, u)

    alert._notice377 = True
    shorefocus.alert = alert
