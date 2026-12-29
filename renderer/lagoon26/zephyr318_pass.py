"""A puff catches the cheek-side scallop before lifting the candy.

Append after pearl283_pass on Ganache83_02 and Ganache83_03 only.
All deformation is applied to the drawing paths and their shared folds.
The handle retains its original hinge and returns to the old path before
the cut to Floss77_01. No additional cels, marks or time remapping.
"""
from functools import wraps
from math import exp

import numpy as np

import cottoncloud as cotton
import shore18_scene as air
import sugarloft as loft
from paper import S


def _pulse(f, start, peak, end):
    return S(f, start, peak) * S(f, end, peak)


def _tuft(f, base):
    press = _pulse(f, 2324.51, 2330.33, 2339.72)
    rise = 20.0 * S(f, 2328., 2337.)
    counter = _pulse(f, 2327.2, 2335.14, 2340.69) * (.82 * 2.97 + .185 * 16.05)

    def bow(x, y):
        u, v = base(x, y)
        free = S(y, 578., 455.)
        if not free:
            return u, v

        # Roll the indentation toward the crown. The tip of the paper
        # stick never slides sideways through the underside of the tuft.
        z = (y - 493. + rise) / 87.
        contact = press * S(x, 1093., 930.) * exp(-z*z)
        delay = 3.36 * S(x, 902., 1216.)
        swell = _pulse(f, 2326.42 + delay, 2333.02 + delay, 2340.69)
        crown = S(y, 441., 298.)
        # Keep the far shoulder round and clear of the first glyph.
        rear = S(x, 1080., 1217.) * S(y, 341., 438.)
        push = 16.05 * swell * S(y, 547., 276.)
        push *= S(y, 528., 334.) * (1. - .578 * rear)
        u -= rear * counter
        u += free * (5.45 * contact + push - 1.22 * swell)
        v -= free * (8.9 * swell * (.46 + .54 * crown) - .48 * 5.45 * contact * z + .12 * push)
        return u, v

    return bow


def _breath(f):
    # Extend the two existing amber brushstrokes through the opening.
    # Let the shorter stroke follow the first and taper off near the sugar.
    h = np.linspace(0., 1., 38) ** 1.23
    for low in (0, 1):
        g = f - 1.62 * low
        a = S(g, 2322.92, 2328.54) * S(g, 2336.55, 2330.21)
        reach = S(g, 2323.78, 2330.49)
        fade = S(g, 2330.42, 2336.36)
        a *= 1. - .39 * fade
        if a < .013:
            continue
        x0 = 925.11 + 5.71 * reach + 19.84 * fade + 3.38 * low
        x1 = 932.45 + 33.56 * reach - 5.93 * fade - low * (1.04 + 4.28 * reach)
        if x1 < x0 + 1.:
            continue
        x0 += 2.1 * reach * (1. - fade) * low
        x1 -= 2.13 * reach * (1. - fade) * low
        if low:
            y = 472.9 + .81*reach + (2.4 + 3.55*reach)*h + 2.21*reach*h*(1.-h)*4.
        else:
            y = 465.03 - 1.59*reach - (3.68 + 10.97*reach)*h + 3.27*reach*h*(1.-h)*4.
        y -= fade * (2.05 - .5 * low)
        x = x0 + h * (x1 - x0)
        yield x + 1j*y, (3.82 - .48*low) * a**.51, 0xffd86b3c, a**.58 * (1. - .34*fade)


def install():
    if getattr(air.wave, '_zephyr318', False):
        return
    wave, lines = air.wave, air.lines
    angle, ascent = cotton.ANGLE, loft.ascent

    @wraps(wave)
    def bend(t):
        f = t * 60.
        prior = wave(t)
        return _tuft(f, prior) if 2324.51 < f < 2340.69 else prior

    @wraps(lines)
    def two(t):
        f = t * 60.
        return _breath(f) if 2322.3 < f < 2338.5 else lines(t)

    @wraps(angle)
    def pivot(t):
        f = t * 60.
        old = angle(t)
        if not 2316.92 < f < 2344.71:
            return old
        hold = -2.84 * _pulse(f, 2316.92, 2323.85, 2331.91)
        yield_to_air = .82 * _pulse(f, 2325.81, 2334.99, 2344.71)
        return old + (hold + yield_to_air)

    @wraps(ascent)
    def glide(t):
        f = t * 60.
        up, down = ascent(t)
        if 2331.43 < f < 2344.76:
            up += 11.74 * _pulse(f, 2331.43, 2339.61, 2344.76) * (.171 - 1j)
        return up, down

    bend._zephyr318 = True
    air.wave, air.lines = bend, two
    cotton.ANGLE, loft.ascent = pivot, glide
