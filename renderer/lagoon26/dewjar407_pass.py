"""Floret85_01, after floret297_pass. The collected light becomes the water radical."""
from copy import copy
from functools import wraps
from math import pi, sin

from paper import C, S, event, lerp
import droplets as drops


# Three landing points inside the water strokes of the current 256-unit
# m900 outline, relative to the very same optical center as Paper.char.
_WATER = ((-70.5, -89., 15.5, -45.),
          (-91.5, -31.2, 14.7, -48.),
          (-83.7, 97.8, 16.8, 7.))


def _pearls(v, n, unit):
    # The two high drops lean into the ink. The low drop turns up the stem.
    # Their last positions scale and roll with the live letter, not the circle.
    if n <= 6408.:
        return
    alpha = .961 * S(n, 6408., 6408.42) * (1. - S(n, 6415.55, 6416.67))
    tip = lerp(.1, .96, S(n, 6407.17, 6410.33))
    a = .55228475
    w, t, h = a * (1. - tip), -1. - .3 * tip, -1. - .8 * tip
    for i, (x, y, rad, ang) in enumerate(_WATER):
        lag = .24 * i
        grow = S(n, 6406.66 + lag, 6409.98 + lag)
        if grow <= 0.:
            continue
        q = S(n, 6406.72 + lag, 6413.68 + .16 * i)
        arc = sin(pi * q)
        xx = x * unit * q + (4., -10., 11.)[i] * arc
        yy = y * unit * q + (-10., .5, 4.)[i] * arc + 2.2 * event(n, 6406.22, 4.26)
        r = lerp(5.45, rad * unit, S(n, 6411.78, 6414.6)) * grow
        with v.at(xx, yy, r, ang * (.49 + .51 * q)):
            v.curve([(0., h), (w, t, 1., -a, 1., 0.), (1., a, a, 1., 0., 1.),
                     (-a, 1., -1., a, -1., 0.), (-1., -a, -w, t, 0., h), ()],
                    C, 0., alpha)


def _carry(v, n):
    page = copy(v)

    def star(x, y, rad, c, a=1., r=0., thin=.95):
        if c == C:
            rad = lerp(rad, 16.8, S(n, 6402.1, 6406.72)) * (1. - S(n, 6407.63, 6408.96))
            y += 2.2 * event(n, 6406.22, 4.26)
        return v.star(x, y, rad, c, a, r, thin)

    def char(ch, x, y, sz, c, style, a):
        _pearls(v, n, sz / 256.)
        return v.char(ch, x, y, sz, c, style, a)

    page.star, page.char = star, char
    return page


def _fall(n):
    # Pivot near the low point. Keep the original bead area during each
    # exposure and end the squeeze before the first ink of the letter.
    dy = (-23.5 * event(n, 6398.35, 13.)
          + 8.15 * S(n, 6407.84, 6410.95) * (1. - S(n, 6410.95, 6413.39)))
    press = S(n, 6409.39, 6411.57) * (1. - S(n, 6411.57, 6413.39))
    sy = 1. + .098 * event(n, 6403.2, 7.38) - .176 * press
    return 1. / sy, sy, dy


def install():
    scene = drops.bubble.__self__
    old = scene.bead
    if getattr(old, '_dewjar407', False):
        return

    @wraps(old)
    def bead(v, n):
        if not 6398.35 < n < 6416.67:
            return old(v, n)
        page = _carry(v, n) if n > 6402.1 else v
        if n >= 6413.39:
            return old(page, n)
        sx, sy, dy = _fall(n)
        with v.at(1472. * (1. - sx), 650. * (1. - sy) + dy, sx, 0., sy):
            return old(page, n)

    bead._dewjar407 = True
    scene.bead = bead
