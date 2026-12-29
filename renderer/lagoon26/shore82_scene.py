"""Seaglass. Let the two long locks return to the portrait before the iris closes.

Append after paperwake26. Only the far right hair of the tear cel is addressed.
"""
from functools import lru_cache, wraps

import numpy as np
import motion
import paperwake26 as wake
from indicate import turn
from paper import S, res, ease, sk


def _smooth(value, start, end):
    h = np.clip((value - start) / (end - start), 0., 1.)
    return h * h * (3. - 2. * h)


@lru_cache(2)
def _grid(x, y, w, h):
    return (np.arange(x, x + w, dtype='f')[None, :],
            np.arange(y, y + h, dtype='f')[:, None])


def _return(field, t, left, top):
    """Retain the live wind map. Roll each lock in its own phase before sampling."""
    n = t * 60.
    X, Y = _grid(852, 243, 402, 544)
    part = field[243 - top:787 - top, 852 - left:1254 - left]
    fade = _smooth(Y, 243., 324.) * (1. - _smooth(Y, 689., 787.))
    phase = _smooth(Y, 397., 570.) + .351 * _smooth(Y, 539., 674.)
    lift = _smooth(n, 11436.51 + 1.5 * phase, 11445.1 + 1.74 * phase)
    rest = _smooth(n, 11445.5 + .92 * phase, 11457.7 + .71 * phase)

    y = Y - 2.
    layer = _smooth(y, 439., 548.)
    first = _smooth(Y, 346., 463.)
    pull = _smooth(n, 11436.64 + .51 * first + 1.43 * layer,
                       11445.52 + .68 * first + 1.1 * layer)
    strength = 132. * _smooth(X, 873., 1159.) * pull * fade
    start, end = 11445.24 + 1.52 * layer, 11457.22 + 1.83 * layer
    base = strength * (1. - _smooth(n, start, end))

    # Before the outer curve goes behind the rim, unroll its hairpin turn.
    # Blend along the moving strand so the tip always follows the stem.
    upper = np.maximum((y - 402.) / 79., 0.) ** 2.10 * (1. - _smooth(y, 481., 496.))
    lower = np.maximum((y - 584.) / 105., 0.) ** 2.52
    lead = 5.15 * upper + .58 * _smooth(y, 543., 596.) + 4.98 * lower
    gap = strength * (1. - _smooth(n + lead, start, end)) - base
    join = 1059. + 12. * layer
    span = 61. - 29. * layer
    along = np.clip((X + base - join) / (span - gap), 0., 1.)
    part[:, :, 0] += base + along * gap
    part[:, :, 1] += _smooth(X, 842., 1150.) * lift * fade * (1. - rest) * -2.


def _rim(t):
    """The visible blue circle transformed from card to live cel space."""
    u = res(t, wake.image.AT, 191.076)
    d, q = wake.image.dolly(t, 1)
    z = complex(532 + 20 * u, 1146.)
    c = turn(1.6 - 1.4 * ease(u)) * (1109 + 59 * u) / 1254.
    h = S(t, wake.BEGIN, 191.025)
    offset = complex(25. * h, 5. * h) + wake.R * (
        d + q * (z - c * complex(.47, 1.) * 1254.) - 637. - 536.j)
    scale = wake.R * q * c
    center = (12. * wake.R * (1. - ease(u)) - offset) / scale
    n = t * 60.
    slack = 22. * (1. - S(n, 11444.6, 11446.77)) + 8. * S(n, 11454.8, 11457.48)
    return center.real + slack, center.imag, wake.R * (461. + 8. * u) / abs(scale)


class _HairOnly:
    """Local premultiplied coverage. Leave AA on the paper, face and dress alone."""
    def __init__(self, canvas, t):
        self.canvas = canvas
        self.quickReject = canvas.quickReject
        self.rim = _rim(t)

    def drawImageRect(self, cel, *args):
        x, y, r = self.rim
        X, Y = _grid(1010, 253, 244, 501)
        limit = x + np.sqrt(r ** 2 - (Y + .5 - y) ** 2)
        alpha = np.clip(limit - X, 0., 1.)
        cel_data = np.asarray(cel).copy()
        tile = cel_data[253:754, 1010:]
        tile[:] = np.round(tile * alpha[:, :, None]).astype(np.uint8)
        local = sk.Image.fromarray(cel_data, cel.colorType(), cel.alphaType(), copy=False)
        return self.canvas.drawImageRect(local, *args)


def install():
    previous = motion._Rig.render
    if getattr(previous, '_shore82', False):
        return

    @wraps(previous)
    def expose(rig, canvas, t, *args, **kw):
        n = t * 60.
        if rig.name != 'tear' or not 11436.5 < n < 11459.38:
            return previous(rig, canvas, t, *args, **kw)
        lock = next(f for f in rig.fields if f.rect[:2] == (738, 157))
        ordinary = lock.evaluate
        saved = vars(lock).get('evaluate')

        def wrap(u, work):
            field = ordinary(u, work)
            _return(field, u, *lock.rect[:2])
            return field

        lock.evaluate = wrap
        try:
            if 11444.6 < n < 11457.48:
                canvas = _HairOnly(canvas, t)
            return previous(rig, canvas, t, *args, **kw)
        finally:
            if saved is None:
                del lock.evaluate
            else:
                lock.evaluate = saved

    expose._shore82 = True
    motion._Rig.render = expose
