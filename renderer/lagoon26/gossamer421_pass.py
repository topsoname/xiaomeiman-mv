"""Let the smile emerge between the two hands and keep one reflection.

Append to V68 Curlicue93_01 after smilelash404_pass. This changes the
existing portrait matte and the lower catchlight inside the live eye.
"""
from functools import wraps
from math import sqrt

import numpy as np

import coach214_pass as portrait
import noon71_viewfinder as finder
import viewline as eye
from paper import C, N, R, S, mix


def _arc(n, start, peak):
    return S(n, start, peak) * (1. - S(n, peak, 3114.8))


class _Sun:
    """Receive the original disc and the registered oval in iris space."""

    def __init__(self, v, sea, f, n):
        self.v = v
        self.sea = sea
        self.f = f
        self.n = n
        self.rim = None
        self.ink = False

    def __getattr__(self, key):
        return getattr(self.v, key)

    def poly(self, pts, c, sw=0., a=1., close=False):
        # Remove the red underpainting as the live rim takes its place.
        if not self.ink and c == R and close and len(pts) == 111:
            self.rim = pts
            c = mix(R, N, S(self.f, .12, .514))
        return self.v.poly(pts, c, sw, a, close)

    def dot(self, x, y, r, c, a=1., sw=0.):
        if r == 212.9 and c == N:
            self.ink = True
        return self.v.dot(x, y, r, c, a, sw)

    def oval(self, x, y, w, h, c, a=1., sw=0.):
        if not self.ink or c != C:
            return self.v.oval(x, y, w, h, c, a, sw)

        # Start at the real curved waterline. Both shapes begin at six
        # o'clock and follow the same winding through the incoming blink.
        rim = self.rim if self.rim is not None else self.sea.disc(*self.sea.sun())
        disc = np.array(rim)
        water = np.asarray(self.sea.contour(0., -362., 362., 169))
        cut = np.interp(disc[:, 0], water[:, 0], water[:, 1])
        disc[:, 1] = np.minimum(disc[:, 1], cut)

        f = self.f
        theta = np.linspace(0., 2. * np.pi, len(disc))
        # The old oval grows from zero. Recover its full dimensions, keeping
        # the portrait's own position, aspect ratio and live size adjustment.
        glint = np.column_stack((x + .5 * w / sqrt(f) * np.sin(theta),
                                 y + .5 * h / f * np.cos(theta)))
        turn = S(f, .13, .975)
        light = S(self.n, 3109.08, 3118.)
        gold = mix(R, 0xffffc77a, S(light, .068, .575))
        colour = mix(gold, C, S(light, .48, .962))
        cover = S(f, 0., .319) * (1. - .12 * turn * (1. - turn))
        return self.v.poly(disc + (glint - disc) * turn, colour, 0., cover, True)


def install():
    feather, reflect = portrait._feather, eye.reflections
    if getattr(feather, '_gossamer421', False):
        return

    @wraps(feather)
    def reveal(v, n, bx, by, w, target, soft):
        if 3100.5 < n < 3114.8:
            # Slide only the feathered opening toward the smiling eye, then
            # the cheek. The two hands, fringe and eyelids keep their marks.
            bx -= 126. * _arc(n, 3100.5, 3104.8)
            by += 95. * _arc(n, 3101.35, 3106.4)
        return feather(v, n, bx, by, w, target, soft)

    @wraps(reflect)
    def turn(v, t, g, y, c, d):
        n = t * 60.
        if 3109. < n < 3117.2 and isinstance(v, finder.Shine):
            f = S(t, *d.fade_sun)
            if .0001 < f < .99999:
                sea = eye.LowTide(t - eye.EYE, g, y, c)
                v = finder.Shine(_Sun(v.v, sea, f, n), n)
        return reflect(v, t, g, y, c, d)

    reveal._gossamer421 = True
    portrait._feather = reveal
    eye.reflections = turn
