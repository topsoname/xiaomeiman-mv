"""Carry the released flower onto the existing orbit of the six prints.

Append after the source reel's spec. Only the flower's parent translation
changes. Keep its own light, petal rig, finger release, print poses, and
the subsequent encounter with the whale exactly on their original beats.
"""
from functools import lru_cache, wraps
from math import cos, radians, sin

import offering
import voyage
import windflower
from paper import S

_LEAVE = 10279.35
_CUT = 10307.4
_JOIN = 10323.
_PEEL = 10340.4
_RETURN = 10378.35


def _source(n):
    if n < _CUT:
        xy = offering.reach(n / 60. - 169.39)[2]
    else:
        xy = windflower.tether(n / 60. - 173.39)
    return complex(*xy[:2])


def _orbit(n):
    # Centre of the existing rear arc in eclipse.trail, after the moon
    # finishes settling at (960,529). Angle falls gently towards the left.
    u = (n - _CUT) / 60.
    R = (481. + 12. * S(u, .031, 1.121)) * (370. + 10. * sin(2.317 * u)) / 372.
    H = R * cos(radians(53. + 1.6 * sin(4. * u)))
    tilt = radians(3. - 13.2 * u)
    span = _PEEL - _JOIN
    s = (n - _JOIN) / span
    a = radians(225.50 + (211.22 - 225.50) * s * s * (3. - 2. * s)
                + span * s * (1. - s) * (-.335 * (1. - s) + .701 * s))
    return 960. + 529.j + complex(cos(tilt), sin(tilt)) * complex(R * cos(a), H * sin(a))


def _jet(n, path):
    d = .002
    p, left, right = path(n), path(n - d), path(n + d)
    return n, p, (right - left) / (2. * d), (right + left - 2. * p) / (d * d)


def _span(n, start, end):
    # Fit position, velocity, and acceleration on both sides.
    a, p, v, f = start
    b, q, w, g = end
    T, t = b - a, n - a
    s = t / T
    D = q - p - v * T - .5 * f * T * T
    V = (w - v - f * T) * T
    A = (g - f) * T * T
    return (p + v * t + .5 * f * t * t
            + s**3 * (10. * D - 4. * V + .5 * A
                      + s * (-15. * D + 7. * V - A + s * (6. * D - 3. * V + .5 * A))))


@lru_cache(maxsize=1)
def _knots():
    # Clear the second fingertip before following the moon.
    margin = (10298.8, 581. + 198.j, .86 + 6.93j, .348 + .153j)
    return (_jet(_LEAVE, _source), margin, _jet(_JOIN, _orbit),
            _jet(_PEEL, _orbit), _jet(_RETURN, _source))


def _center(n):
    if not _LEAVE < n < _RETURN:
        return _source(n)
    start, margin, join, peel, end = _knots()
    if n < margin[0]:
        return _span(n, start, margin)
    if n < _JOIN:
        return _span(n, margin, join)
    if n < _PEEL:
        return _orbit(n)
    return _span(n, peel, end)


def install():
    if getattr(offering.petal, '_moonarc326', False):
        return
    _knots.cache_clear()
    held, released = offering.petal, voyage.blossom

    @wraps(held)
    def lift(v, t, tip, p):
        n = v.t * 60.
        if not _LEAVE < n < _CUT:
            return held(v, t, tip, p)
        d = _center(n) - complex(*p[:2])
        with v.at(d.real, d.imag):
            return held(v, t, tip, p)

    @wraps(released)
    def glide(v, x, y, *args, **kw):
        n = v.t * 60.
        if not _CUT - 1e-7 < n < _RETURN:
            return released(v, x, y, *args, **kw)
        # mistral30 identifies its own rig by the original local x.
        d = _center(n) - complex(x, y)
        with v.at(d.real, d.imag):
            return released(v, x, y, *args, **kw)

    lift._moonarc326 = glide._moonarc326 = True
    offering.petal = lift
    voyage.blossom = glide
