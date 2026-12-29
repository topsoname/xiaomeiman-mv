"""Look at the clasp, then meet her own eyes. Append after isle6_scene.

Pupil and catchlights use the original clip art coordinates. The upper lid
follows by one frame. No new glints, timing shifts outside the look, or
changes to the paint and animation of the hand, hair or pin.
"""
from dataclasses import replace
from functools import wraps

import acting_eyes as eyes
import motion_eyes as face


def rise(x, a, b):
    u = min(1., max(0., (x-a)/(b-a)))
    return u*u*(3.-2.*u)


def glance(model, side, f):
    # Hold the original finger tracking. Remove just the old return to the
    # middle, then lead the next blink with the same glance a little later.
    opening = rise(f, 6821., 6827.)
    back = rise(f, 6897.3, 6906.53)
    watching = opening*(1.-back)
    shift = rise(f, 6877.2, 6885.6)-back
    x, y, rx, ry, angle = model.pupil
    px, py = ((9.61, 4.09), (5.72, 4.28))[side]
    dx = -px*watching - 11.*shift*rx/36.
    dy = -py*watching - 8.*shift*rx/36.

    # The highlights travel less than the irises. Keep the existing pearl
    # below the hair tip and the blue sky reflection inside the dark rim.
    light = rise(f, 6875.94, 6889.26)-rise(f, 6895.59, 6907.13)
    shine = opening*(1.-rise(f, 6900., 6914.07))
    dots = []
    for i, (u, v, *r) in enumerate(model.spots):
        u += .885*dx
        v += .91*dy
        if i == 0:
            u += (2.17, 3.63)[side]*watching+(2.38, 3.10)[side]*light
            v += (5.63, 4.39)[side]*watching+(6.76, 7.61)[side]*light
            if side:
                v += 3.85*shine
        elif i == 1 and side:
            v += 4.72*watching
        elif i == 2:
            u -= (3.28, 0.)[side]*watching
            v += (-1.71, 1.35)[side]*watching
        dots.append((u, v, *r))
    return replace(model, pupil=(x+dx, y+dy, rx, ry, angle), spots=tuple(dots))


def install():
    old = eyes.aperture
    paint = face.ink_pupil
    if getattr(old, '_magnolia104', False):
        return

    @wraps(old)
    def gaze(c, n, t, side, E, model, q, lower, close):
        f = 60.*t
        if n == 'clip' and 6821. < f < 6914.07:
            model = glance(model, side, f)
        return old(c, n, t, side, E, model, q, lower, close)

    @wraps(paint)
    def lids(c, n, t, eye, side, close, cleared, ribbon, fringe):
        f = 60.*t
        if n == 'clip' and 6821. < f < 6907.95:
            lift = 1.03*rise(f, 6821., 6827.)*(1.-rise(f, 6898.18, 6907.95))
            curve = ((0.,0.,-3.95,-2.94,-5.56,-6.70,0.,0.),
                     (0.,0.,-5.39,-2.21,-6.63,-6.59,0.,0.))[side]
            eye = replace(eye, opened=tuple(x+lift*v for x,v in zip(eye.opened,curve)))
        return paint(c, n, t, eye, side, close, cleared, ribbon, fringe)

    gaze._magnolia104 = True
    eyes.aperture = gaze
    face.ink_pupil = lids
