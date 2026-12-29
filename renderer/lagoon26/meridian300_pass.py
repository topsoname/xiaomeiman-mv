"""V61 #300, hold the moon's companion and let the watch catch up with it.

Append to V58 MoonMilk63_01, MoonMilk63_02, PorcelainTime01.
The crescent, clock phase, glass and the reveal of the sea keep their time.
"""
from copy import copy
import numpy as np

from paper import S, lerp, mix, P, R, C
from indicate import turn, xy
import hn_hour as h
import sandthought as d


START = 4901.16       # last fully opaque glint in the dark thought
JOIN = 4926.84        # needle begins to show with the star on its tip
FACE = 4933.25        # the entire light pool now fits inside the face
END = 4945.26         # inherited radius catches up at 82.421 s
REACH = 324. - h.GAP


def moon(t):
    """Lunar center and scale of the enamel, in the native thought space."""
    center = lerp(94. - 154.j, 0.j, S(t, 81.831, 82.294))
    radius = lerp(51., 409. * 350. / 431., S(t, 81.888, 82.413))
    return center, radius / 409.


def _lens(n, scale, phase):
    pickup = 21. + 13.6 * S(n, 4908.2, 4919.)
    settle = lerp(pickup, 22.8, S(n, 4919.6, 4930.1))
    r = lerp(settle, (38. - h.STAR) * scale, S(n, 4930.1, 4940.))
    roll = S(n, 4915.3, 4933.7)
    return r, roll * phase * .26, lerp(.95, 1.037, roll)


def motion(t, bubble):
    """Hold the point in screen space while the bubble deepens into the dial."""
    n = 60. * t
    center, scale = moon(t)
    phase = d.clock_phase(t)
    basis = turn(bubble.angle) * bubble.x / 350.
    tip = center + turn(phase) * scale * REACH
    goal = bubble.z + tip * basis
    origin = bubble.z + (16. - 172.j) * basis
    x = lerp(origin.real, 1501., S(n, 4904., 4912.6))
    # A smooth minimum removes the reversal from the drifting moon center.
    x = min(x, goal.real) - max(0., 20. - abs(x - goal.real))**2 / 80.
    y = lerp(origin.imag, 213.3, S(n, 4901.3, 4908.))
    y = lerp(y, goal.imag, S(n, 4914.25, JOIN))
    pt = (complex(x, y) - bubble.z) / basis
    return pt, *_lens(n, scale, phase)


def pierce(n, pt):
    """Signed distance from the actual lit patch of #63's rolling hemisphere."""
    if n < 4910.:
        return -100.
    if n >= 4932.61:
        return 100.
    # Only the two MoonMilk reels own the projection. PorcelainTime has none.
    import clearface63 as film
    center, scale = moon(n / 60.)
    r = 409. * scale
    p = np.array(xy(pt - center))
    limb = film.project(n)
    shade = np.interp((p @ film.pend) / r, limb[:, 1], limb[:, 0]) * r
    return min(r - abs(pt - center), p @ film.axis - shade)


def _light(v, n, pt, radius, spin, thin, warmth):
    # Both inks belong to the one original star. Carry its point through
    # the glass and end at exactly the clock printer's star and light radius.
    alpha = lerp(.50, 1., S(n, 4915., 4937.)) * S(n, 4909., 4919.)
    k = radius / (38. - h.STAR)
    if alpha > .001:
        h.pool(v, *xy(pt), 66. * k, 66. * k, 0xffffc565, .361 * alpha)
    v.star(*xy(pt), radius, mix(P, R, warmth), 1., spin, thin)
    if warmth > .001:
        v.star(*xy(pt), 12.3 * k, C, .664 * warmth, spin, thin)


def _hand(v, t, bright):
    """Keep a single connected outline. Expose it from the tip to the flower."""
    n = t * 60.
    a = d.clock_phase(t)
    arc = a - d.clock_phase(t - .145)
    grow = S(n, JOIN, 4937.8)
    hub = S(n, 4929.8, 4939.2)
    k = bright * grow
    r = REACH
    with v.at(0., 0., 1., a):
        if arc > .01:
            tail = [h.pt(0., 0., r * .971, -arc * i / 16.) for i in range(17)]
            band = h.polygon([(0., 0.), *tail, (0., 0.)])
            power = hub * S(arc, .26, 2.61)
            h.wash(v, tail[-1], tail[0],
                   [h.op(R, (.121 - .119 * bright) * power),
                    h.op(R, (.121 - .051 * bright) * power),
                    h.op(R, (.121 + .057 * bright) * power)],
                   [0., .48, 1.], band)
        shaft = h.shape(
            (-66. * hub, 0.), (-44. * hub, -6. * grow), (.33 * r, -6. * grow),
            (r, -3.42 * grow), (r, 3.62 * grow), (.33 * r, 5.6 * grow),
            (-44. * hub, 6.21 * grow), ())
        with v.at(*xy(complex(-3., 6.) * turn(-a))):
            v.path(shaft, 0xffaa6d4d, 0., .152 * k)
        if grow < 1.:
            # Clear the counterweight before changing to the native solid ink.
            step = r * (1.03 - 1.42 * grow) - 33. * S(n, 4935.2, 4937.8)
            h.wash(v, (step - 83., 0.), (step + 83., 0.),
                   [h.op(R, .115 * grow), h.op(R, .635 * grow), h.op(R, grow)],
                   [0., .5, 1.], shaft)
        else:
            v.path(shaft, R)
        v.line(54., -1.9, r - 24., -1.25, 0xffffc687, 1.82, .63 * k * S(n, 4931., 4937.))
    v.flower(-2. * k, 5. * k, 47.3 * hub, 0xffb67153, None, a * .173, .149 * k)
    v.flower(0., 0., 47.3 * hub, R, C, a * .173, hub)
    if n > FACE:
        _, scale = moon(t)
        radius, spin, thin = _lens(n, scale, a)
        _light(v, n, turn(a) * r, radius / scale, spin, thin, 1.)


def install():
    if getattr(d.ring, '_meridian300', False):
        return
    words0, ring0, sweep0 = d.text_and_tide, d.ring, h.sweep

    def words(v, j, sky, alpha, pin=True):
        if not j or not START < 60. * v.t < 4920.66:
            return words0(v, j, sky, alpha, pin)
        page = copy(v)

        def star(x, y, radius, ink, *args, **kwargs):
            if (x, y, radius, ink) != (16., -172., 21., P):
                return v.star(x, y, radius, ink, *args, **kwargs)

        page.star = star
        return words0(page, j, sky, alpha, pin)

    def ring(v, t, bubble):
        ring0(v, t, bubble)
        n = t * 60.
        if START < n <= FACE:
            p, r, spin, thin = motion(t, bubble)
            warmth = S(pierce(n, p), -1.5 * r, .486 * r)
            with v.at(*xy(bubble.z), bubble.x / 350., bubble.angle):
                _light(v, n, p, r, spin, thin, warmth)

    def sweep(v, t, bright):
        n = t * 60.
        if not START < n < END:
            return sweep0(v, t, bright)
        if n > JOIN:
            _hand(v, t, bright)

    ring._meridian300 = True
    d.text_and_tide, d.ring, h.sweep = words, ring, sweep
