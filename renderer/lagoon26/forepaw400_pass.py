"""Open the two forepaws for the last ear brush. Append after echo267_pass.

All positions are local to the existing running rig. The original gait,
ground pass, contact marks, note animation and temporal samples stay intact.
"""
from dataclasses import replace
from functools import wraps
from math import cos, radians, sin

import noon13_stride as stride
from paper import S


def _open(p, f):
    if not p.front or p.planted or p.lift <= 20.:
        return p
    if p.side:
        # The nearer paw carries the line of the rising chin forward.
        w = S(f, 6219.15, 6222.93) * S(f, 6227.79, 6222.93)
        dx, dy, turn = 32. * w, .5 * w, -9. * w
    else:
        # The other forefoot unfolds below it and lands first as before.
        w = S(f, 6219.25, 6222.85) * S(f, 6226.58, 6222.85)
        dx, dy, turn = -4.8 * w, 19.5 * w, 8. * w
    if w <= 0.:
        return p

    # Swing the paw at constant wrist length, then solve the original elbow.
    x, y = p.pad
    u, v = p.wrist[0] - x, p.wrist[1] - y
    a = radians(.65 * turn)
    c, s = cos(a), sin(a)
    x, y = x + dx, y + dy
    wrist = x + c * u - s * v, y + s * u + c * v
    joint = stride.gait.triangle(p.root, wrist, 40., 43., -1.)
    return replace(p, pad=(x, y), wrist=wrist, joint=joint, tilt=p.tilt + turn)


def install():
    old = stride.ink
    if getattr(old, '_forepaw400', False):
        return

    @wraps(old)
    def ink(v, r, q):
        f = 60. * v.t
        if 6219.15 < f < 6227.79:
            # stepfoam34 already calls this same function for the reflection.
            r = replace(r, paws=tuple(_open(p, f) for p in r.paws))
        return old(v, r, q)

    ink._forepaw400 = True
    stride.ink = ink
