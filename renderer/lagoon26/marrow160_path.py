"""A short catch of light beneath the central, full moon.

Install after moonwake35 in SevenTides01.  No additional shapes.  Reuse the
two base pools, seven phase reflections and moving bright ripples.  The town,
the lamp and its reflection, the deep blue waves and the sky keep their cues.
"""
from functools import lru_cache, wraps
from math import sin

import ns_harbor as port
import lunawater35 as bay

S = port.S
START, CLEAR = 8225.74, 8309.4


@lru_cache(maxsize=1)
def _incoming():
    """Sample the original path at the join, including its tangent."""
    def x(n):
        return port.Tide(n / 60.).river
    return x(START), (x(START + .01) - x(START - .01)) / .02


def _ease(t):
    # An almost constant crossing with gentle acceleration at either end.
    if t <= 0.:
        return 0.
    if t >= 1.:
        return 1.
    if t < .158:
        u = t / .158
        return .158 * u**3 * (1. - .5 * u) / (1. - .158)
    if t > 1. - .158:
        return 1. - _ease(1. - t)
    return (t - .5 * .158) / (1. - .158)


def _depth(y):
    return max(0., min(1., y / 181.))


class _Phase:
    """Let the drawing surface know which moon is currently reflected."""
    def __init__(self, v, q):
        self.v, self.q = v, q

    def __getattr__(self, key):
        return getattr(self.q, key)

    def location(self, i):
        self.v.phase = i
        return self.q.location(i)


class _Water:
    def __init__(self, surface, q):
        self.v = surface
        self.n = q.t * 60.
        self.head, self.target = q.river, q.location(3).real
        self.entry, self.speed = _incoming()
        fade = 1. - S(self.n, 8297.4, CLEAR)
        self.gain = .602 * fade + (.902 - .602) * S(self.n, 8240., 8275.) * fade
        self.layer, self.phase = 'base', -1
        self.k, self.full, self.heat = 1., 0., 0.

    def __getattr__(self, key):
        return getattr(self.v, key)

    def _offset(self, y, x=None):
        # The narrow, distant ripples catch first.  The wider, nearer band
        # turns up to nine frames later.  Avoid dragging a rigid column.
        h = _depth(y)
        lead = 0. if x is None else max(-1., min(1., (x - self.head) / (56. + 86. * h)))
        span = 8264.4 + 8.65 * h - START - .94 * (2.14 * lead)
        ramp = span * .158
        u = min(1., max(0., (self.n - START) / ramp))
        k = _ease((self.n - START) / span)
        push = self.speed * ramp
        route = self.entry + (self.target - self.entry - .5 * push) * k + push * (u - u**3 + .5 * u**4)
        return (route - self.head) * self.gain

    def _sample(self, x, y):
        self.heat = self.full = 0.
        if self.layer == 'phases' and self.phase == 3:
            t = self.n - 5.01 * _depth(y)
            self.full = S(t, 8245.5, 8260.) * (1. - S(t, 8268.6, 8297.66))
            return x, 1. + .528 * self.full
        if self.layer == 'ripples' and 342. < x < 1224. and 0. < y < 202.:
            t = self.n - 4.68 * _depth(y)
            ebb = S(t, 8226., 8246.) * (1. - S(t, 8247.5, 8265.8))
            warm = S(t, 8247.7, 8261.) * (1. - S(t, 8264., 8294.6))
            turn = S(t, 8240.6, 8255.24) * (1. - S(t, 8257.45, 8272.8))
            wind = sin(.0924 * y + .023 * (x - self.head) - 1.15)
            self.heat = .254 * warm
            light = (1. - .163 * turn) * (1. - .173 * ebb * (.91 + .097 * wind)) * (1. + .051 * warm)
            return x + self._offset(y, x), light
        return x, 1.

    def at(self, x=0, y=0, s=1, r=0, v=None):
        if self.layer == 'ripples' and y > 700.:
            self.layer = 'quay'
        if self.layer == 'base' and x == self.head and y in (6., 3.):
            x += self._offset(y)
            self.k = 1.
        else:
            x, self.k = self._sample(x, y)
        if self.full and v:
            boost = .202 * self.full
            if v < 10.:
                s *= 1. + boost
                v *= 1. + .66 * boost
            elif v > 70.:
                s *= 1. + .81 * boost
        return self.v.at(x, y, s, r, v)

    def _ink(self, color):
        if self.full and color != bay.C:
            return bay.mix(color, 0xffffefc4, self.full * .30)
        if self.heat and color == bay.C:
            return bay.mix(color, 0xffffd997, self.heat)
        return color

    def curve(self, ops, c, sw=0, a=1):
        return self.v.curve(ops, self._ink(c), sw, a * self.k)

    def oval(self, x, y, w, h, c, a=1, sw=0):
        x, k = self._sample(x, y)
        if self.full:
            w *= 1. + .202 * self.full
            h *= 1. + .66 * .202 * self.full
        return self.v.oval(x, y, w, h, self._ink(c), a * k, sw)

    def star(self, x, y, rad, c, a=1, r=0, thin=.95):
        x, k = self._sample(x, y)
        return self.v.star(x, y, rad, c, a * k, r, thin)

    def dot(self, x, y, r, c, a=1, sw=0):
        x, k = self._sample(x, y)
        return self.v.dot(x, y, r, c, a * k, sw)


def install():
    old, phases = port.lagoon, bay.exposure
    if getattr(old, '_marrow160', False):
        return

    @wraps(phases)
    def expose(v, q, a):
        if not isinstance(v, _Water):
            return phases(v, q, a)
        v.layer = 'phases'
        phases(v, _Phase(v, q), a)
        v.layer = 'ripples'

    @wraps(old)
    def lagoon(v, q):
        if START < q.t * 60. < CLEAR:
            v = _Water(v, q)
        return old(v, q)

    lagoon._marrow160 = True
    bay.exposure = expose
    port.lagoon = lagoon
