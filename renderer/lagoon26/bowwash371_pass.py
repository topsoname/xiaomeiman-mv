"""The same crest under the paper skiff, sampled nearer the lens.

Append after the V64 oa_scene and shore78_scene reels in [9480, 9594).
Keep the original hull clip, passenger and sprays. The near side of the
sea rolls past the broken reflection before the lantern pulls us away.
"""
from functools import wraps

import numpy as np

import brine
import h_sail
import skiff
from paper import S, op, paint, polygon, sk


_SPEED = (skiff.OMEGA + skiff.WIND * skiff.K) / skiff.K
_SHORT = (skiff.G * skiff.K2)**.5 + skiff.WIND * skiff.K2
_T = np.linspace(-1., 1., 185)
_SIDE = 1. - _T * _T
_STEPS = (0., .028, .079, .134, .213, .33, .48, .61, .8, 1.)
_COVER = np.array([0., .93, .99, .96, .902, .771, .572, .441, .202, 0.])[:, None]
_BLUE = np.array([0x3a75ad, 0x325b9a, 0x2a4d8a, 0x233e79, 0x182e5a,
                  0x183569, 0x1d396c, 0x214072, 0x25447a, 0x244177], np.uint32)


def _indices(n):
    i = (np.arange(len(_STEPS) - 1)[:, None] * n + np.arange(n - 1)).reshape(-1, 1)
    return (i + np.array([0, 1, n, n, n + 1, 1])).ravel().tolist()


_TRIS = _indices(len(_T))


def _clock(t):
    f = t * 60.
    return S(f, 9488.85, 9516.5) * (1. - S(f, 9565.3, 9588.67))


def _peak(h):
    # Zero of the primary phase in skiff.water, in the moving camera.
    return _SPEED * (h.u - 1.249)


class _Behind:
    """Keep the long curves in place, less distinct behind the swell."""

    def __init__(self, v, a):
        self.v, self.a = v, a

    def poly(self, points, c, w):
        h = skiff.Skiff(self.v.t - skiff.SHEET)
        x = h.sea([_peak(h)], -170.)[0, 0]
        r = 615. * h.z
        fade = (0., .28, .79, .985, 1., .963, .784, .26, 0.)
        p = sk.Paint(paint(c, w))
        p.setShader(sk.GradientShader.MakeLinear(
            [(x - r, 0.), (x + r, 0.)], [op(c, 1. - .9 * self.a * k) for k in fade]))
        self.v.c.drawPath(polygon(points), p)


def _curve(h):
    # The transverse profile opens toward the lens during the roll.
    # Keep the smaller component of the original water moving through it.
    u, t = h.u, _T
    x = _peak(h) + 670. * t
    phase = _SHORT * (u - .528) - skiff.K2 * x
    turn = 3.47 * u
    roll = .5 + .5 * np.sin(turn - 1.77)
    p = .605 + .395 * np.sin(phase + 1.12)
    d = 157. + 78. * (t - .025)**2 + 33. * roll + 25. * np.sin(t * 2.19 - turn)
    d += p * 14.3 + 16. * np.exp(-((t + .48) / .39)**2)
    d += np.sin(phase * 1.64 + 3.15) * 6. + 17. * t
    d += 38. * np.exp(-((t + .23) / .371)**2) * S(u, .568, 1.119) * (1. - S(u, 1.231, 1.761))
    d -= 9. * np.exp(-((t - .121) / .391)**2) * S(u, .831, 1.125) * (1. - S(u, 1.367, 1.645))
    pressure = 1. + .33 * np.cos(t * 2.61 - 2.55 * u) + .18 * p
    return x, d, phase, turn, roll, p, pressure


def _surface(h, x, d, pressure):
    height = _SIDE * 410. * pressure
    return np.vstack([h.sea(x, -d - height * r) for r in _STEPS])


def _wash(v, h, gain):
    x, d, phase, turn, roll, p, pressure = _curve(h)
    pts = _surface(h, x, d, pressure)
    dx, y = pts[:len(_T)].T
    # Taper before meeting the lowest long stroke. Occlude the distant
    # facets at the lip, letting them reappear down the camera-facing side.
    dim = .5 + .5 * np.cos(np.pi * np.clip((y - 920.) / 87., 0., 1.))
    weight = _SIDE**1.67 * (.815 + .174 * p) * dim
    alpha = np.rint(_COVER * weight * gain * 255.).astype(np.uint32)
    colors = (alpha << 24) | _BLUE[:, None]
    mesh = sk.Vertices.MakeCopy(sk.Vertices.kTriangles_VertexMode,
        list(map(tuple, pts.tolist())), None, colors.ravel().tolist(), _TRIS)
    v.c.drawVertices(mesh, sk.Paint(Color=0xffffffff))

    # Each edge is a depth sample in the same perspective as the keel.
    # Use continuous paths at the crest, where the edge needs antialiasing.
    stops = ((dx[::2] - dx[0]) / (dx[-1] - dx[0])).tolist()
    def edge(a, b, color, strength, field):
        near = h.sea(x, -d - a * _SIDE)
        front = h.sea(x, -d - b * _SIDE)
        path = polygon(np.r_[near, front[::-1]])
        path.close()
        shader = sk.GradientShader.MakeLinear([(dx[0], 0.), (dx[-1], 0.)],
            [op(color, strength * gain * q) for q in field[::2]], stops)
        v.c.drawPath(path, sk.Paint(Shader=shader, AntiAlias=True))

    weight = _SIDE**1.7 * dim
    rim = .08 + .92 * (.5 + .5 * np.sin(phase * 1.79 + h.u * 1.12))**2.81
    finger = .073 + .927 * (.5 + .5 * np.sin(phase * 2.14 + 1.03))**1.4
    ripple = (.5 + .5 * np.sin(phase * 1.65 + 2.45 + turn))**1.79
    shoulder = .32 + .68 * np.maximum(finger, ripple * .9)
    facets = .33 + .67 * (.5 + .5 * np.sin(phase * 2.08 + turn * .441 - .262))**2.24
    edge(-3., 16. + 14. * facets + 13. * (.19 + .81 * p), 0xff5186c5, .842,
         weight * shoulder * (.34 + .66 * p))
    edge(-5., 22. * finger * pressure * facets + 4., 0xff7fb1ea, .861,
         weight * (.48 + .52 * finger) * facets**.415)
    edge(-10., 17. * rim * facets + 1., 0xffbddaf9, .793,
         weight * (.18 + .82 * rim) * facets**.64)

    # The sun stays on x=1394 throughout this shot. Only the fraction
    # of the crest crossing its original reflection can turn warm.
    sun = np.exp(-((dx - 1394.) / (96. + 48. * roll))**2)
    glint = .118 + .882 * (.5 + .5 * np.cos(phase * 2.56 + .187 * turn))**1.63
    seam = .16 + .84 * np.sin(5.07 * _T + turn)**4
    edge(-7., 4. + 14. * seam * glint, 0xffffd990, .954,
         sun * weight * seam * (.25 + .75 * glint))


def install():
    old_wave, old_trail = h_sail.wave, brine.ribbon
    if getattr(old_trail, '_bowwash371', False):
        return

    @wraps(old_wave)
    def wave(v, t, y, amp, period, c, ph=0, speed=115, d=1500, tilt=0, w=0):
        if w == 2 and period == 1570 and speed == 91 and ph in (0, 1):
            a = _clock(v.t)
            if a > .002:
                v = _Behind(v, a * (.74 if ph == 1 else 1.))
        return old_wave(v, t, y, amp, period, c, ph, speed, d, tilt, w)

    @wraps(old_trail)
    def surf(v, h):
        old_trail(v, h)
        a = _clock(v.t)
        if a > .001:
            _wash(v, h, a)

    surf._bowwash371 = True
    h_sail.wave, brine.ribbon = wave, surf
