"""Let the five petals round into the sun during the sea-window reveal.

Append after shore75_scene on [6620, 6650). The original shot supplies
the motion, world scale, porthole, reflected light, rays and expression.
All geometry stays in the moving flower's local coordinate system.
"""
from cmath import exp, phase
from functools import wraps
from math import atan2, cos, pi, sin, sqrt, tan

from indicate import xy
from paper import C, R, S
import sunlace as light

_START, _ROUND = 6620.19, 6639.56
_HALF = pi / 5.
_TURNS = tuple(exp(2j * _HALF * i) for i in range(5))


def _sector():
    """Trace the visible part of one original petal, from notch to notch."""
    # The five ellipses in sunlace.seed are separated by 72 degrees.
    a, b, d = .3475, .53, .48
    t = _HALF
    g = (sin(t) / a)**2 + (cos(t) / b)**2
    h = -d * cos(t) / (b * b)
    k = (d / b)**2 - 1.
    edge = (-h + sqrt(h*h - g*k)) / g
    angle = atan2(edge * sin(t) / a, (edge * cos(t) - d) / b)
    delta = angle / 2.

    def pt(u):
        return complex(a * sin(u), -d - b * cos(u))

    def tangent(u):
        return complex(a * cos(u), b * sin(u)) * (4./3. * tan(delta / 4.))

    petal = [pt(-angle)]
    disk = [petal[0] / abs(petal[0])]
    for i in range(4):
        u = -angle + i * delta
        v = u + delta
        petal.extend((pt(u) + tangent(u), pt(v) - tangent(v), pt(v)))
        # Match every point to a circle point on its own bearing. The tip
        # cannot slip sideways when the petal starts losing its relief.
        z = petal[-1] / abs(petal[-1])
        y = disk[-1]
        handle = 4./3. * tan(phase(z/y) / 4.)
        disk.extend((y * (1. + 1j*handle), z * (1. - 1j*handle), z))
    return tuple(zip(petal, disk))


_PAIRS = _sector()


def _travel(t, ramp):
    """Integral of a raised-cosine speed ramp, in frame units."""
    if t <= 0.:
        return 0.
    if t >= ramp:
        return t - .5 * ramp
    return .5 * (t - ramp/pi * sin(pi*t/ramp))


def _roundness(f):
    span = _ROUND - _START - .5 * (5.9 + 4.3)
    if f >= _ROUND - 4.3:
        return 1. - _travel(_ROUND - f, 4.3) / span
    return _travel(f - _START, 5.9) / span


def _outline(v, r, progress):
    pts = [(1. - progress) * a + progress * b for a, b in _PAIRS]
    # Ease the two tangents into one as each valley fills. Leave the
    # original notch sharp until the flower has cleared the white edge.
    softness = S(progress, .086, .745)
    for end, control, theta in ((0, 1, -_HALF), (-1, -2, _HALF)):
        rot = exp(1j * theta)
        d = (pts[control] - pts[end]) * rot.conjugate()
        pts[control] = pts[end] + rot * complex(d.real, d.imag * (1. - softness))
    pts = [z * r for z in pts]
    ops = [xy(pts[0])]
    for turn in _TURNS:
        for i in range(1, len(pts), 3):
            ops.append((*xy(pts[i] * turn), *xy(pts[i+1] * turn),
                        *xy(pts[i+2] * turn)))
    v.curve(ops + [()], R)


class _Expression:
    """Suppress just the solid disk while its outline is still flowering."""
    def __init__(self, v):
        self.v = v

    def __getattr__(self, name):
        return getattr(self.v, name)

    def dot(self, x, y, r, c, *args, **kw):
        if x == y == 0. and r == 200. and c == R:
            return
        return self.v.dot(x, y, r, c, *args, **kw)


def install():
    seed = light.seed
    if getattr(seed, '_suncup435', False):
        return

    @wraps(seed)
    def open_sky(v, t, x):
        f = 60. * t
        if not _START < f < 6647.:
            return seed(v, t, x)
        z, r, angle = light.position(t, x)
        u = t - light.ZERO
        size = light.MAIN.radius
        p = _roundness(f)
        with v.at(*xy(z), r / size):
            if p < 1.:
                drag = 1.566 * _travel(f - _START, 8.4)
                with v.at(0., 0., 1., angle - drag):
                    _outline(v, size, p)
            # Restore the upstream disk as soon as its radius matches.
            # Keep all expression and ray cues on the original clock.
            with v.at(0., 0., .347 + .653 * S(t, 110.415, 110.6)):
                with v.at(*xy(-light.MAIN.sun(u))):
                    canvas = _Expression(v) if p < 1. else v
                    light.sol(canvas, u, light.MAIN, S(t, 110.594, 110.826))
            v.dot(0., 0., .224 * size * (1. - S(f, 6625.82, 6636.34)), C)

    open_sky._suncup435 = True
    light.seed = open_sky
