"""Answer to filmstrip. Move only the gate, not the photograph.

The gate's two sides have distinct, continuous velocities measured in
screen pixels per frame at 1920. The lighthouse reaches the edge first.
The central exposure, plate motion, lamp, letter timing and film pull are
the ones already printed by SnapGate01 and BoatPrint57_01.
"""
from functools import wraps

import daystrip
import rp_gate
from paper import C, S


_FIRST = 5260.30
_LAST = 5279.85
# f, left reach and speed, right reach and speed
_PATH = (
    (5262.70, 441.00, 15.60, 441.00, 15.60),
    (5264.00, 467.56, 26.60, 474.96, 34.74),
    (5265.80, 521.68, 33.35, 555.08, 51.08),
    (5267.00, 564.10, 37.35, 617.38, 51.41),
    (5270.00, 695.84, 44.69, 768.36, 46.17),
    (5273.00, 819.22, 37.25, 891.74, 35.77),
    (5276.00, 922.77, 32.10, 984.93, 26.18),
    (5278.00, 981.31, 26.77, 1033.11, 20.11),
    (_LAST, 1026.79, 20.95, 1064.53, 14.28),
)


def _entry():
    # Start tangent to the contracting round photograph in this reel.
    t = _FIRST/60.
    r = 360.*rp_gate.film(t)[1]
    speed = (rp_gate.film(t+1./6000.)[1]-rp_gate.film(t-1./6000.)[1])*18000.
    return _FIRST, r, speed, r, speed


def _reach(f, entry):
    a = entry
    for b in _PATH:
        if f <= b[0]:
            span = b[0]-a[0]
            u = (f-a[0])/span
            v = 1.-u
            def side(i):
                return (v*v*(1.+2.*u)*a[i]+u*u*(1.+2.*v)*b[i]
                        + span*u*v*(v*a[i+1]-u*b[i+1]))
            return side(1), side(3)
        a = b
    return a[1], a[3]


class _Window:
    """The ivory lip and the film mask use the same travelling edge."""
    def __init__(self, v, t, entry):
        self.v = v
        self.stage = 0
        f = t*60.
        scale = rp_gate.film(t)[1]
        left, right = _reach(f, entry)
        self.x = -left/scale
        self.width = (left+right)/scale
        self.rim = 38.*(1.-S(t, 87.646, 87.984))/scale
        # Ease the small vertical rebound as the gate spreads. Let the
        # corners retain some of the circle until the sprockets have passed.
        self.inset = 3.88*S(f, _FIRST, 5269.40)*S(f, _LAST, 5272.96)/scale
        self.rounding = 38.*S(f, 5261.90, 5268.85)*S(f, _LAST, 5273.30)/scale

    def __getattr__(self, key):
        return getattr(self.v, key)

    def sq(self, x, y, w, h, c, r=0., a=1., sw=0.):
        if self.stage == 0 and x == y == 0. and c == C and w >= 720. and 720. <= h < 980.:
            self.stage = 1
            x = self.x+.5*self.width
            w = self.width+self.rim
            h -= 2.*self.inset
            r += self.rounding
        return self.v.sq(x, y, w, h, c, r, a, sw)

    def clip(self, x, y, w, h, r=0.):
        if self.stage == 1 and x == -.5*w and y == -.5*h and w >= 720. and 720. <= h <= 944.:
            self.stage = 2
            x = self.x
            w = self.width
            y += self.inset
            h -= 2.*self.inset
            r += self.rounding
        return self.v.clip(x, y, w, h, r)


def install():
    previous = daystrip.filmgate
    if getattr(previous, '_lensarc316', False):
        return
    entry = _entry()

    @wraps(previous)
    def reveal(v, t):
        if _FIRST < t*60. < _LAST:
            v = _Window(v, t, entry)
        return previous(v, t)

    reveal._lensarc316 = True
    daystrip.filmgate = reveal
