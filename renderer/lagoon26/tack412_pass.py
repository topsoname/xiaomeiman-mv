"""One pressure from the filling sheet, with a kitten bracing on the rail.

Append after bowwash371_pass on Sounding90_02 and _03 at 60 fps.
All added motion is finished before the embroidered star breaks free.
"""
from dataclasses import replace
from functools import wraps
from math import atan2, degrees, pi, radians, sin

import numpy as np

import deckhand
import skiff
from canvasail import spin


def _pulse(n, start, end):
    if not start < n < end:
        return 0.
    return sin(pi * (n - start) / (end - start)) ** 2.28


def _trim(h, n):
    # Let the skiff rock about the waterline under the forward fold.
    # Preserve that point's old position in the wave, in all three axes.
    fulcrum = np.array([-91., 72., 0.])
    fixed = fulcrum @ h.drift.T
    h.roll += radians(2.26 * _pulse(n, 9510.23, 9532.72))
    h.heel -= radians(1.14 * _pulse(n, 9512.65, 9532.74))
    h.drift = spin(2, h.roll) @ spin(0, h.heel)
    h.R = h.lens @ h.drift
    h._tack412_offset = fixed @ h.drift - fulcrum

    # Refit the luff to the very same two points used by Skiff.__init__.
    a = h.at(16., -511., 0.)
    b = h.at(16., -103., 0.)
    mast = (b - a) / 408.
    base = b - 16. * mast / 1j + 103. * mast
    h.seat = h.pole = base
    h.boat = (base.real, base.imag, abs(mast),
              degrees(atan2(-mast.real, mast.imag)), h.u)


def _shifted(project):
    # Apply one local translation before projection or reflection.
    # The lens, sea samples, water mask and sky keep their original motion.
    @wraps(project)
    def points(h, p):
        offset = getattr(h, '_tack412_offset', None)
        return project(h, p if offset is None else np.asarray(p) + offset)
    return points


def install():
    hull = skiff.Skiff
    build = hull.__init__
    if getattr(build, '_tack412', False):
        return
    position, mitten, sailor = deckhand.position, deckhand.mitten, deckhand.sailor

    @wraps(build)
    def boat(self, u, m=0):
        build(self, u, m)
        n = 60. * (u + skiff.SHEET)
        if not m and 9510.23 < n < 9532.74:
            _trim(self, n)

    @wraps(position)
    def shoulders(h):
        pos, scale, tilt, act = position(h)
        if hasattr(h, '_tack412_offset'):
            n = 60. * (h.u + skiff.SHEET)
            # Counter the list first, then give at the shoulder.
            tilt -= 1.27 * _pulse(n, 9511.88, 9530.12)
            give = 3.82 * _pulse(n, 9514.78, 9532.73)
            pos += 1j * give * h.z * deckhand.unit(h.boat[3])
        return pos, scale, tilt, act

    @wraps(mitten)
    def grip(h, i):
        pos, angle, load, lift = mitten(h, i)
        if hasattr(h, '_tack412_offset'):
            n = 60. * (h.u + skiff.SHEET)
            # Transfer pressure without sliding either anchor along the rail.
            load += (.57 * _pulse(n, 9513.68, 9532.27) if i else
                     .24 * _pulse(n, 9510.95, 9521.23))
        return pos, angle, load, lift

    @wraps(sailor)
    def ribbons(u, act):
        cat = sailor(u, act)
        n = 60. * (u + skiff.SHEET)
        if not 9510.81 < n < 9531.18:
            return cat
        # The low end trails the knot. Let the upper end catch the wind
        # three frames later, keeping the tips clear of the yellow sail.
        low = _pulse(n, 9510.81, 9528.58)
        high = _pulse(n, 9514.18, 9531.18)
        return replace(cat, breeze=cat.breeze - .40 * high,
                       slip=cat.slip + .865 * low,
                       short=cat.short * (1. - .029 * low - .008 * high))

    boat._tack412 = True
    hull.project, hull.reflect = _shifted(hull.project), _shifted(hull.reflect)
    hull.__init__ = boat
    deckhand.position, deckhand.mitten, deckhand.sailor = shoulders, grip, ribbons
