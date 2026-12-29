"""Hang the shrinking clock by its own bezel before the signal opens.

Append to Arcade76_07 [1400, 1410) and Arcade76_08 [1410, 1430).
The single red pane keeps noon11's original centre, radius and time.
All distances inside the housing use the original lantern coordinates.
"""
from functools import wraps

import lantern as lamp
import noon11_glass as pane
import sunwatch as clock
from conch27_bellows import parts
from paper import C, N, R, S, lerp, mix


_IN = 1404.45
_OUT = 1429.65


def _width(n, r):
    # Round watch first. Join the fixed-width case at zero width velocity.
    extra = 10.25*S(n, _IN, 1412.3) + 3.75*S(n, 1412.3, 1418.25)
    w = r + extra
    blend = 17.
    d = w - 129.5
    if d <= -blend:
        return 129.5
    if d >= blend:
        return w
    return 129.5 + (d + blend)**2 / (4.*blend)


def _unfold(n, k):
    # The bottom starts at the edge of the circle. Join the source
    # bellows in both position and velocity before the next source reel.
    a, b = 1411.65, 1429.24
    if n <= a:
        return 0.
    if n >= b:
        return 414.*k
    p, q = 23.402*60., 24.177*60.
    u = (b-p)/(q-p)
    end = 414.*S(u)
    tangent = 414.*6.*u*(1.-u)*(b-a)/(q-p)
    x = (n-a)/(b-a)
    return x*x*(end*(3.-2.*x) - tangent*(1.-x))


def _housing(v, n, w, up, corner, length):
    d = .5*length
    span = 2.*up + length
    v.sq(0., d, 2.*w, span, N, corner)

    # Retain both original dark lenses, their spacing and rolled enamel.
    lenses = parts(length/414.)
    with v.at():
        v.clip(-113., -114., 226., span-31., 60.)
        for y, z, opacity, _ in reversed(lenses):
            if opacity > .0001:
                with v.at(0., y, z):
                    lamp.blend(v, opacity, lamp.dark, 0.)

    # The corner fasteners show only after the red disk has cleared them.
    hinge = S(n, 1418., 1428.)
    rivet = S(n, 1421.35, 1427.9)
    stations = [(0., S(length, -56., 16.))] + [(y, f) for y, _, _, f in lenses]
    for side in (-1., 1.):
        for y, f in stations:
            g = f*hinge
            if g > 0.:
                v.sq(side*(w-2.5+6.*g), y, 12.*hinge, 72.*g, N, 4.*hinge)
        for sign in (-1., 1.):
            x, y = 91.*side, d+(d+89.)*sign
            v.dot(x, y, 5.4*rivet, C)
            v.dot(x, y, 2.4*rivet, N)

    gap = 3.1 + 5.9*S(n, 1411.55, 1419.)
    line = S(n, 1410.8, 1417.6)
    v.sq(0., d, 2.*w-2.*gap, span-2.*gap, C, corner-gap, line, 4.92*line)
    v.dot(0., 0., 98., N)
    v.dot(0., 0., 93., mix(R, N, .28))
    lamp.visor(v, -12.)


def _hang(v, t, z, a):
    n = 60.*t
    w = _width(n, pane.glass(t)[1]/lamp.Z)
    rounded = 1. - S(n, 1413., 1427.)
    up = w - .5*(1.-rounded)
    corner = lerp(72., up, rounded)
    length = _unfold(n, S(t, 23.402, 24.177))
    anchor = z - lamp.Z*(up+14.)*1j*lamp.turn(a)
    lamp.blend(v, S(n, _IN, 1416.3), lamp.cable, t, anchor.real, anchor.imag)
    with v.at(z.real, z.imag, lamp.Z, a):
        lamp.blend(v, S(n, _IN, 1407.45), _housing, n, w, up, corner, length)


class _Bezel:
    """Clear just the outer red rule as the metal picks up the same edge."""
    def __init__(self, pen, n):
        self._v = pen
        self._fade = 1. - S(n, 1406.1, 1411.8)

    def __getattr__(self, key):
        return getattr(self._v, key)

    def dot(self, x, y, r, c, a=1., sw=0.):
        if r == 374. and c == R and sw == 3.:
            a *= self._fade
        return self._v.dot(x, y, r, c, a, sw)


def _transfer(v, t):
    # Linger on the original hands, without shifting the sweep or centre.
    # Carry the same upper-left glass arc forward as the numerals recede.
    n = t*60.
    z, r, a = pane.glass(t)
    hold = .744*S(n, 1410.15, 1415.9)*(1.-S(n, 1416.8, 1422.4))
    if hold >= .001:
        with v.at(z.real, z.imag, r/360.):
            lamp.blend(v, hold, clock.hands, t)
    light = .62*S(n, 1410.35, 1416.15)*(1.-S(n, 1416.5, 1425.75))
    if light > .001:
        p = S(t, 23.588, 23.876)
        with v.at(z.real, z.imag, r):
            v.arc(0., 0., lerp(.952, 65./85., p), lerp(196., 201.+a, p),
                  lerp(78., 46., p), C, lerp(.015, 6.37/85., p), light)


def install():
    rig, dial, casting = lamp.fixture, clock.dial, clock.casting
    if getattr(rig, '_morning459', False):
        return

    @wraps(rig)
    def fixture(v, t, z, a):
        if _IN < t*60. < _OUT:
            return _hang(v, t, z, a)
        return rig(v, t, z, a)

    @wraps(dial)
    def watch(v, t, *args, **kwargs):
        if 1406.1 < t*60. < _OUT:
            v = _Bezel(v, t*60.)
        return dial(v, t, *args, **kwargs)

    @wraps(casting)
    def glass(v, t):
        result = casting(v, t)
        if 1410.15 < t*60. < 1425.8:
            _transfer(v, t)
        return result

    fixture._morning459 = True
    lamp.fixture, clock.dial, clock.casting = fixture, watch, glass
