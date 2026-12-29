"""The flower tag follows the lip, with one quiet return.

Append after the existing night jar layers. Only the angular channels
passed to starwell.shine change. Its existing drawing and glass shadow
operate on the same pair. No simulation state or inter-frame cache.
"""
from functools import wraps
import starwell as jar


# Positions are screen angles in degrees; rates and accelerations use
# 60 Hz frame time. Preserve the matching drawing in the contact sheet.
_PHOTO = 131.914
_IN, _TURN, _REST, _OUT = 7912.5, 60.*_PHOTO, 7944., 7955.2


def _cord(frame):
    return jar.RIBBON(frame/60. - jar.AT)


def _tag(frame):
    return _cord(frame) + jar.TREMOR(frame/60. - jar.AT)


_CORD = ((_TURN, _cord(_TURN), 1.368915495, .071767842),
         (7928.27, 11.85, 0., -.147),
         (_REST, _cord(_REST), -.668039479, -.022420669))

# The knot moves left as the glass brakes. The paper takes another
# 2.55 frames to turn. Its lower corner eases away from the final star.
_TAG = ((_IN, _tag(_IN), .849851571, .272367197),
        (_TURN, _tag(_TURN), 1.528, -.087),
        (7920.22, 2.12, 1.47, .063),
        (7930.82, 14.08, 0., -.34),
        (7944.42, -.20, -.22, .082),
        (7949., -1., -.078, -.023),
        (_OUT, _tag(_OUT), -1.006932637, -.045120266))


def _angle(x, keys):
    # Piecewise quintic Hermite arcs. Enter and leave at the angle,
    # velocity and acceleration of the surrounding original movement.
    for (a, y, p, r), (b, z, q, s) in zip(keys, keys[1:]):
        if x <= b:
            h = b - a
            t = x - a
            u = t/h
            d = z - y - h*p - .5*h*h*r
            v = h*(q - p - h*r)
            w = h*h*(s - r)
            return (y + p*t + .5*r*t*t
                    + u**3*(10*d - 4*v + .5*w
                             + u*(-15*d + 7*v - w + u*(6*d - 3*v + .5*w))))
    return keys[-1][1]


def _swing(f, sway, tab):
    if not _IN < f < _OUT:
        return sway, tab
    if _TURN < f < _REST:
        sway = _angle(f, _CORD)
    return sway, _angle(f, _TAG) - sway


def install(enabled=True):
    original = jar.shine
    if hasattr(original, '_marina90_front'):
        if not enabled:
            jar.shine = original._marina90_front
        return
    if not enabled:
        return

    @wraps(original)
    def front(v, m, t, night=False, sway=-15., tab=-10.):
        if night:
            sway, tab = _swing(v.t*60., sway, tab)
        return original(v, m, t, night, sway, tab)

    front._marina90_front = original
    jar.shine = front
