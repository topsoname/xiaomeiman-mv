"""Let the last running stitch catch her eye, just before the kitten takes over.

Append to Sprig60_03 and EdgeRose66_01 after the fitting and fabric passes.
The first look at her hem, both hands, the neck joint and the smile are kept.
"""
from dataclasses import replace
from functools import wraps

import acting_eyes
import fitting
import motion_eyes
from paper import S
from stagebody import Rxyz


_SEE = 7172.12
_TURN = _SEE + 3.32
_END = 7225.


def _beats(f):
    # The flower rises along the far edge of the frame. Relax the eye aim
    # slightly as the head catches up. The return is under the closed wipe.
    look = S(f, _SEE, _SEE + 7.19)
    rise = S(f, 7192.25, 7213.9)
    u = min(1., max(0., (f - _TURN)/(7198.31 - _TURN)))
    turn = u*u*u*(10. + u*(-15. + 6.*u))
    hold = S(f, _END, 7216.)
    return look, rise, turn, hold


def _iris(model, side, f):
    look, rise, turn, hold = _beats(f)
    amount = look*(1. - .194*turn)*hold
    x, y, rx, ry, angle = model.pupil
    dx = amount*.842*(3.82, 4.28)[side]
    dy = amount*.842*((4.38, 4.08)[side] - 1.13*rise)
    spots = []
    for j, (u, v, *rest) in enumerate(model.spots):
        sx, sy = u + .886*dx, v + .91*dy
        if j == 2:
            # Keep the lower crescent clear of the sloping lash line.
            sx = u + .46*dx
            sy = v - (1.61, 1.17)[side]*amount
        elif j == 3:
            sx, sy = u + .834*dx, v + .24*dy
        elif j == 1:
            sy = v + .71*dy
        spots.append((sx, sy, *rest))
    return replace(model, pupil=(x + dx, y + dy, rx, ry, angle), spots=tuple(spots))


def _lid(eye, side, f):
    _, rise, turn, hold = _beats(f)
    k = 2.53*S(f, _SEE + 1.16, _SEE + 7.19 + 2.01)*(1. - .14*turn - .14*rise)*hold
    a, b, c, d = ((-.12, .76, .06, .94), (-.11, .93, .04, .72))[side]
    shift = (0., 0., a*k, b*k, c*k, d*k, 0., 0.)
    return replace(eye, opened=tuple(p + q for p, q in zip(eye.opened, shift)))


def install():
    iris, lid, place = acting_eyes.aperture, motion_eyes.ink_pupil, fitting.Top.place
    if getattr(place, '_dayturn194', False):
        return

    @wraps(iris)
    def watch(c, n, t, side, E, model, q, lower, close):
        f = t*60.
        if n == 'fitting' and _SEE < f < _END:
            model = _iris(model, side, f)
        return iris(c, n, t, side, E, model, q, lower, close)

    @wraps(lid)
    def follow(c, n, t, eye, side, close, cleared, ribbon, fringe):
        f = t*60.
        if n == 'fitting' and _SEE < f < _END:
            eye = _lid(eye, side, f)
        return lid(c, n, t, eye, side, close, cleared, ribbon, fringe)

    @wraps(place)
    def tilt(self, t):
        posed = place(self, t)
        f = (t + 116.917)*60.
        if _TURN < f < _END:
            _, rise, turn, hold = _beats(f)
            k = turn*hold
            old = fitting.pose(t)[2]
            new = old.joint(fitting.NECK, Rxyz((-5.05 + 2.18*rise)*k,
                                               4.21*k, 7.97*(1. - .135*rise)*k))
            # Add the joint delta to the animated skull. Keep the original
            # curl motion and ease out the influence before the sailor collar.
            side = fitting.smooth(abs(self.x - 483.), 50., 153.)
            weight = fitting.smooth(self.y, 329., 261. - 39.*side)
            posed += (new(self.skull) - old(self.skull))*weight[:, None]
        return posed

    tilt._dayturn194 = True
    acting_eyes.aperture, motion_eyes.ink_pupil, fitting.Top.place = watch, follow, tilt
    if fitting.materials.cache_info().currsize:
        fitting.materials()[1].faceset.time = None
