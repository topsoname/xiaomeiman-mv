"""Let the upper lid take the carriage-window reflection in two steps.

A reversible post-layer for GoldRim02..05. Both round glints keep their
original colour and stay inside the existing eyelid clip and lash shadow.
The reflected bay, pupil, right star and right-hand glint are untouched.
"""
from functools import wraps

import eyelid
import rested
import viewline
from paper import S, lerp


def _closing(old):
    @wraps(old)
    def glint(v, t, night, x, y, light, scale):
        frame = v.t * 60.
        if night or not 3001.39 < frame < 3018.:
            return old(v, t, night, x, y, light, scale)

        # Undo the old lid translation locally, without re-evaluating
        # gaze or changing the way the iris and lid themselves are drawn.
        z = scale
        zy = z ** 1.21
        closed = (y + 88. * (1. - z)) / 270.
        pressure = S(closed, .069, .45)
        join = S(frame, 3001.39, 3005.81)
        spread = 1. - .184 * pressure
        size = 54.56 - 42. * pressure
        cx = lerp(x - 99. * z, -99. + 4.6 * pressure, join)
        cy = lerp(y - 88. * zy, -70. + 48. * pressure, join)
        rx = lerp(55. * z, size, join)
        ry = lerp(55. * zy, size * (1. - .045 * pressure), join)
        v.oval(cx, cy, 2. * rx, 2. * ry, light)

        # Keep a little clear ink between the small spot and the
        # pupil edge as it rolls under the top lash first.
        dx = lerp(70. * z, 69.5 * spread, join)
        dy = lerp(-48. * zy, -43.1 * spread, join)
        rx = lerp(18. * z, size * .327, join)
        ry = lerp(18. * zy, size * .327, join)
        v.oval(cx + dx, cy + dy, 2. * rx, 2. * ry, light)

    glint._eyeglass108 = True
    return glint


def _opening(old):
    @wraps(old)
    def glints(self):
        marks = old(self)
        frame = (self.t + viewline.EYE) * 60.
        if not 3044. < frame < 3086.04:
            return marks

        # After the rub, use the same curved surface as the sea.
        # The smaller spot clears the lifting lid after the larger one.
        pressure = S(self.d.c, .073, .434)
        x, y = self.point(-66., -155.)
        x -= .294 * self.x + 4.6 * pressure
        y += 54. * pressure
        size = 49. - 34.9 * pressure
        spread = 1. - .184 * pressure
        dots = ((x, y, size), (x + 70.516 * spread,
                               y - 50.813 * spread, size * 15.25 / 49.))
        join = S(frame, 3044., 3050.) * (1. - S(frame, 3081.73, 3086.04))
        pair = [tuple(lerp(a, b, join) for a, b in zip(m, dot))
                for m, dot in zip(marks, dots)]
        return pair + list(marks[2:])

    glints._eyeglass108 = True
    return glints


def install(enabled=True):
    for owner, key, bind in ((eyelid, 'glint', _closing),
                             (rested.Daylight, 'glints', _opening)):
        old = getattr(owner, key)
        if getattr(old, '_eyeglass108', False):
            if not enabled:
                setattr(owner, key, old.__wrapped__)
        elif enabled:
            setattr(owner, key, bind(old))
