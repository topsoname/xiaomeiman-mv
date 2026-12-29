"""Carry the jar's last star through the existing aperture to the lower cusp.

Append after the night window stack. Only the light behind the real shutters
moves. All timber, crescent geometry, water and wall lettering keep their cues.
"""
from copy import copy
from functools import wraps
from math import pi, sin

from indicate import keys, turn, xy
from paper import C, P, S, mix, sk
from relay import pool
import ns_harbor as harbor
import portlight


def _track(f, lens):
    # The left leaf starts first. Follow the centre of the notch as its
    # two edges separate, then drift downward under the crescent.
    port = lens.aim() - (14. + 20.j) * S(f, 8049., 8063.9)
    disk, radius = harbor.Tide(lens.t).first_moon
    # At this cue the lower pole of the lit rim is rotated by 22 degrees.
    tip = disk + radius * turn(112.)
    u = S(f, 8059.66, 8088.42)
    spot = port + (tip - port) * u + 59.j * sin(pi*u*(.914 + .086*u))
    reach = keys(f, ((8045.16, 68., 0.), (8059., 35., -2.06),
                     (8079., 20.83, -.26), (8089., 31.7, 0.), (8104.94, 8., 0.)))
    opacity = 1. - S(f, 8089.7, 8104.94)
    warmth = S(f, 8051.87, 8061.61) * (1. - S(f, 8073.45, 8079.79))
    return spot, reach, opacity, u, warmth, S(f, 8047.13, 8055.44)


def _light(v, lens):
    f = lens.t * 60.
    spot, r, a, u, warmth, attack = _track(f, lens)
    if a <= .001:
        return
    x, y = xy(spot)
    ink = mix(C, P, warmth * .879)
    spin = lens.bank * (1. - u)
    # Only the spill is lightened. The moving core keeps the amber of
    # the jar until just before it meets the moon's ivory contour.
    extent = 3.07*r + 2.
    patch = sk.Rect.MakeLTRB(x-extent, y-extent, x+extent, y+extent)
    v.c.saveLayer(patch, sk.Paint(BlendMode=sk.BlendMode.kLighten))
    try:
        pool(v, x, y, r*2.87, r*2.97, P, a*attack*.266)
        pool(v, x, y, r*1.41, r*1.49, C, a*attack*.313)
    finally:
        v.end()
    v.star(x, y, r, ink, a, spin, 1.16)
    if warmth > 0.:
        v.star(x, y, r*.523, C, a*attack, spin, 1.16)


def install():
    old = portlight.world
    if getattr(old, '_glint233', False):
        return

    @wraps(old)
    def world(v, t, lens, i):
        f = t * 60.
        if not 8045.16 < f < 8104.94:
            return old(v, t, lens, i)
        page = v
        if f < 8061.2:
            # Replace the one stationary core drawn by the older world.
            # Keep its two spill pools, the night sky and the lit bevels.
            pos = lens.aim()
            page = copy(v)

            def star(x, y, rad, c, *args, **kw):
                if rad == 68. and c == C and abs(complex(x, y) - pos) < .01:
                    return
                return v.star(x, y, rad, c, *args, **kw)

            page.star = star
        old(page, t, lens, i)
        _light(v, lens)

    world._glint233 = True
    portlight.world = world
