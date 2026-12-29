"""Daylight whale. Answer the opened flower on the crest of the rise.

Append after shore61_scene on the Capstan01 source only. The bluecalf26
eye owns the approach, the spray and its later downward-curving blink.
"""
from functools import wraps
from math import atan2, degrees, hypot
from paper import C, N, S, shape
from softstop26 import e
import kitecalf


def _lid(k):
    # Carry the standing oval's four cubic segments into an upward arc.
    # The lower lid travels farther, pushed by the rising cheek.
    r = 16. + (21.8 - 16.)*k
    tip = 5.8*k
    crown = -19. + (19. - 13.8)*k
    lower = 19. + (-4.06 - 19.)*k
    high = -10.39 + (10.39 - 1.3)*k
    low = 10.39 + (3.4 - 10.39)*k
    left = r - .81*k
    inner = r - 4.9*k
    shoulder = 8.82 + (21.8*.51 - 8.82)*k
    return shape(
        (-r, tip),
        (-left, high, -shoulder, crown, 0., crown),
        (shoulder, crown, left, high, r, tip),
        (inner, low, shoulder, lower, 0., lower),
        (-shoulder, lower, -inner, low, -r, tip), ())


def _smile(w, k, cheek):
    v = w.v
    # The same two points on the skin establish origin, angle and scale.
    x, y = w.skin(-257., .009)
    dx, dy = w.skin(-222., .009) - [x, y]
    zoom = hypot(dx, dy)/35.
    watch = e(v.t, 41.416, 42.087, 42.639)
    with v.at(x, y, zoom, degrees(atan2(dy, dx))):
        lens = _lid(k)
        v.path(lens, N)
        # Keep bluecalf26's original lower iris, two catches and returning
        # pinpoint. The upcoming spray still owns its own lighting cue.
        if k < .99:
            with v.at():
                v.clipshape(lens)
                v.curve([(-13., 1.), (-5., 9., 5., 8., 14., .0),
                         (12., 21., -11., 24., -13., 1.), ()], 0xff446ca9, 0., .94)
                catch = (1. - k)*(1. - S(k, .62, .88))
                v.dot(-4.2 + 1.6*watch, -5.07 - 1.54*k, 5.89, w.bright, catch)
                v.dot(5.36, 7., 2.47 + 1.19*watch, C, catch)
                v.star(-3.9, -4.72, 6.1*watch, C, .944*watch, 8., 1.08)
        rise = 6.1*cheek
        for j in range(3):
            v.line(14. + 10.*j, 24. - rise, 8. + 10.*j, 34. - rise, w.accent, 5.)


def install():
    previous = kitecalf.Calf.eye
    if getattr(previous, '_smilewhale423', False):
        return

    @wraps(previous)
    def eye(w):
        n = w.v.t*60.
        if 2461. < n < 2492.:
            k = S(n, 2462.25, 2467.45)*(1. - S(n, 2481.15, 2491.2))
            cheek = S(n, 2461.5, 2466.1)*(1. - S(n, 2482.35, 2491.73))
            if max(k, cheek) >= .0001:
                return _smile(w, k, cheek)
        return previous(w)

    eye._smilewhale423 = True
    kitecalf.Calf.eye = eye
