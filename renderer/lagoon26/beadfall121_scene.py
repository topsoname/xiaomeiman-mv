"""V35. The jar's last white glint takes on the colour of the middle seal.

Append to the live Rosewater03, StitchLight01 and Embroidery01 layers.
Coordinates are the original 1920-unit paper space, time in 60 Hz frames.
The glass keeps its six keepsakes. No label, bottle or score asset is replaced.
"""
from copy import copy
from math import cos
from paper import C, R, J, S, lerp, mix, sat, sk
import droplets as d


class _Rim:
    """Hold a point on a growing seal instead of its eventual resting radius."""

    def __init__(self, v, middle):
        self.v = v
        self.middle = middle

    def __getattr__(self, key):
        return getattr(self.v, key)

    def at(self, x, y, k, angle):
        self.z = complex(x, y)
        self.k = k
        return self.v.at(x, y, k, angle)

    def seat(self, x, y, radius):
        if self.k >= 1.:
            return x, y, radius
        delta = complex(x, y) - self.z
        length = abs(delta)
        if self.middle:
            # Let the red lip print before a smaller bud appears on its rim.
            a = S(self.k, .42, .92)
            radius *= a
        else:
            a = S(self.k, .11, .84)
        z = self.z + delta * (self.k * lerp(216., length, a) / length)
        return z.real, z.imag, radius

    def star(self, x, y, radius, *args):
        self.v.star(*self.seat(x, y, radius), *args)

    def flower(self, x, y, radius, *args):
        self.v.flower(*self.seat(x, y, radius), *args)


def _scale(n):
    return d.fly(n / 60. - d.Q['collect'][1][7], -.18, .40, 1.22)


def _radius(n):
    if n <= 6395.:
        return 57.
    # Join the existing spring at f6400, matching size and velocity.
    s = (n - 6395.) / 5.
    slope = 216. * (_scale(6400.01) - _scale(6399.99)) / .02
    return lerp(57., 216. * _scale(6400.), S(s)) + 5. * slope * s * s * (s - 1.)


def _position(n, t):
    # Release from the lower tip of the ivory catchlight, clear of the glass.
    u = sat((n - 6380.61) / (6394.74 - 6380.61))
    u = lerp(u, S(u), .68 + .32 * S(u, .89, 1.))
    v = 1. - u
    target = complex(960., 544. + 44. * cos(4. * t - 1.3))
    return ((1131.+446.j) * v**3 + (1042.+585.j) * (3.*u*v*v)
            + (959.+702.j) * (3.*u*u*v) + target * u**3)


def _bloom(v, n):
    t = v.t - d.DOWN
    z = _position(n, t)
    k = _radius(n) * lerp(.485, 1., S(n, 6381.12, 6390.41)) / 216.
    turn = 50. * t - 63. * (1. - S(n, 6380.61, 6397.40))
    angle = -1. + 4. * cos(5. * t - 1.5)
    colour = S(n, 6381.87, 6384.93)
    fold = S(n, 6393.08, 6396.78)
    pearl = S(n, 6393.51, 6396.86)
    ink = mix(C, R, colour)
    with v.at(z.real, z.imag, k, angle):
        if fold >= .999:
            v.dot(.0, .0, 216., R)
        else:
            with v.at(.0, .0, 216., turn - angle):
                for _ in range(5):
                    v.oval(.0, -.48 * (1. - fold), .695 + 1.305 * fold,
                           1.06 + .94 * fold, ink)
                    v.c.rotate(72.)
        # Carry the pearl into the white highlight instead of blinking it off.
        v.dot(-93. * pearl, -165. * pearl, lerp(.224 * 216., 9., pearl), mix(J, C, colour))
        if pearl > .46:
            v.arc(.0, .0, 191., 209., 23., C, 14., S(pearl, .46, 1.))
        if n > 6396. and _scale(n) >= .001:
            v.char(d.Q['collect'][0][7], 0., 0., 223. * _scale(n) / k, C, 'm900')
        if fold > .688:
            v.arc(.0, .0, 233., -45., 136., R, 3., .8 * S(fold, .688, 1.))
    if k > .42:
        lip = _Rim(v, True)
        lip.z, lip.k = z, k
        lip.flower(z.real, z.imag + 288., 59. * k, R, C, 50. * t)


def install():
    if getattr(d.bubble, '_beadfall121', False):
        return
    bubble, wet = d.bubble, d.wet

    def glass(v):
        n = v.t * 60.
        if not 6380.63 < n < 6391.:
            return wet(v)
        # Insert between the cool face and the fine moving rim, so neither
        # the rim nor the glass contents have to be painted over.
        q = copy(v)

        def dot(x, y, radius, colour, *args):
            v.dot(x, y, radius, colour, *args)
            if colour != d.J or radius <= 10.:
                return
            alpha = S(n, 6380.63, 6382.79)
            if alpha <= .001:
                return
            if alpha > .99999:
                return _bloom(v, n)
            v.c.saveLayerAlpha(sk.Rect.MakeLTRB(850., 315., 1346., 803.), round(255. * alpha))
            try:
                _bloom(v, n)
            finally:
                v.end()

        q.dot = dot
        return wet(q)

    def seals(v, i):
        n = v.t * 60.
        if i == 1 and 6391. <= n < 6400.:
            return _bloom(v, n)
        if ((i == 0 and 6374.5 < n < 6382.) or
            (i == 1 and 6400. <= n < 6407.) or
            (i == 2 and 6414. <= n < 6425.)):
            return bubble(_Rim(v, i == 1), i)
        return bubble(v, i)

    seals._beadfall121 = True
    d.wet = glass
    d.bubble = seals
