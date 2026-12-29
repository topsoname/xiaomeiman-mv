"""#415. Weight of the white paw landing on print 07.

Append to SilverFan90_06 and _07 after negative375_pass. Keep the
pressure, toes, ink, shoulder light, optics and take-off on the original
contact clock. The paper underneath follows a little later.
"""
from cmath import exp
from functools import wraps
from math import radians

import d_roll as roll
import imprint as mark
import negative375_pass as fan
from paper import S

# Local frame zero is 5850 in the existing slowed contact clock.
_ZERO = 5850. - 60.*mark.ROOT
_DRAG = complex(-9.7*.682, -16.*.317)
_TWIST = -.52*.563


def _ease(t, start, end, bias):
    if t <= start:
        return 0.
    if t >= end:
        return 1.
    u = (t-start)/(end-start)
    # Monotone, a slightly earlier impulse and a longer coast to rest.
    return u*u*(3.-2.*u+bias*(1.-u)**2)


def _catch(t, side=0):
    if not side:
        return _ease(t, .30, 9.48, .96), _ease(t-.47, .30, 9.48, .96*.65)
    u = t-(1.11 if side < 0 else 1.86)
    return _ease(u, .30, 10.10, .96*.42), _ease(u-.602, .30, 10.10, .96*.42*.65)


def install():
    previous = roll.paper_load
    if getattr(previous, '_booklight415', False):
        return
    draw = fan.paint
    original = mark.Foot

    @wraps(previous)
    def load(u, amount=1.):
        slip = previous(u, amount)
        t = 60.*u-_ZERO
        if not .30 < t < 9.95:
            return slip
        shift, roll_in = _catch(t)
        return -9.7*shift*amount, -16.*shift*amount, slip[2], -.52*roll_in*amount

    @wraps(draw)
    def paint(v, t, i, pose, base, d):
        f = 60.*mark.contact(t-mark.ROOT)-_ZERO
        if not .30 < f < 12.562:
            return draw(v, t, i, pose, base, d)
        # Bring the relative movement back into the already turned sheet.
        # Its reflection and image edges travel in the same local frame.
        p, a = _catch(f)
        q, b = _catch(f, i)
        if p == q and a == b:
            return draw(v, t, i, pose, base, d)
        shift = _DRAG*(q-p)*exp(-1j*radians(_TWIST*a))
        with v.at(shift.real, shift.imag, 1., _TWIST*(b-a)):
            return draw(v, t, i, pose, base, d)

    class Bearing(original):
        def contours(self):
            path, toes = super().contours()
            if self.bear <= 0.:
                return path, toes
            # Keep the spreading toes. The wrist follows without swelling
            # as much as the pad. Move each far end with its own handle,
            # giving zero additional slope at both ends of each cubic.
            n = (self.u+mark.ROOT)*60.-5850.
            follow = S(n, 4.16, 10.25)
            left = (56.-14.*follow)*self.bear
            right = (11.-7.*follow)*self.bear
            p = list(path)
            p[0] = (p[0][0]+left, p[0][1])
            p[1] = (p[1][0]+left, *p[1][1:])
            end = p[10]
            p[10] = (*end[:2], end[2]+right, end[3], end[4]+right, end[5])
            return p, toes

    load._booklight415 = True
    roll.paper_load = load
    fan.paint = paint
    mark.Foot = Bearing
