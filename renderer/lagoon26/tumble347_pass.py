"""The red blossom rides the last wave into the jar. Take 9.

Append after cask176_scene on Windfall69_01, _02 and _03. Keys use the
original 1920-wide coordinates at 60 fps. The clock and sound stay put.
"""
from functools import wraps

import bottlesong
import seaglass


# Each key is frame, position, velocity and acceleration. The two shallow
# curves share their tangents at the wave and at the pause above the lip.
_ACROSS = (
    (6242., 1715.88, -.97, -2.35),
    (6266., 1330., -3.2, .1),
    (6277.1, 1277.53, -1.03, 0.),
)
_OVER = (
    (6242., 117., 1.83, -2.34),
    (6250., 100., 0., 2.05),
    (6265., 187., 0., -.48),
    (6270.6, 183., 0., 1.1),
    (6278., 253.043, 31., 9.12),
)


def _ease(n, a, b):
    u = max(0., min(1., (n - a)/(b - a)))
    return u*u*u*(10. + u*(-15. + u*6.))


def _at(curve, n):
    for (lo, x, v, a), (hi, end, vel, acc) in zip(curve, curve[1:]):
        if n <= hi:
            span = hi - lo
            u = (n - lo)/span
            h = 1. - u
            w = u*u*u*(10. + u*(6.*u - 15.))
            d0 = h**3*u*(1. + 3.*u)
            d1 = -u**3*h*(1. + 3.*h)
            return (x + (end - x)*w + span*(v*d0 + vel*d1)
                    + .5*span**2*(a*u*u*h**3 + acc*h*h*u**3))
    return curve[-1][1]


def install():
    flight = bottlesong.flight
    approach = seaglass.approach
    if getattr(flight, '_tumble347', False):
        return

    @wraps(flight)
    def glide(t):
        x, y, r, spin = flight(t)
        n = t*60.
        if not 6243.1 < n < 6276.84:
            return x, y, r, spin

        # Detach with the character, cross the moving crest and wait in
        # the clear paper above the rim. Leave all five petals to the rig.
        start = _ease(n, 6243.1, 6247.4)
        weight = start*(1. - _ease(n, 6274.7, 6276.7))
        lift = _ease(n, 6246., 6259.)*(1. - _ease(n, 6264., 6276.4))
        x += (_at(_ACROSS, n) - x)*weight
        y += (_at(_OVER, n) - y)*start
        return x, y, r*(1. + .13*lift), spin

    @wraps(approach)
    def enter(i, age):
        x, y, phase = approach(i, age)
        if i:
            return x, y, phase
        t = seaglass.CONTACT[0] + age
        n = 60.*t
        if not 6276.78 < n < 6284.1:
            return x, y, phase

        # The original bottle takes over the occlusion at 104.614 s.
        # Pass through the exact old centre on f6278. Ease back onto its
        # falling speed before the first impact, leaving the water untouched.
        z = bottlesong.scale(t)
        if n < 6278.:
            y = (_at(_OVER, n) - 549.)/z
        else:
            y -= 10.21*(n - 6278.)*((6284.1 - n)/6.1)**3 / z
        return x, y, phase

    glide._tumble347 = True
    bottlesong.flight = glide
    seaglass.approach = enter
