"""A return to the same profile as the earlier nuzzle.

Append to SaltyKiss06 and the final photo reel. The three intervals are
in the actor's time, at 60 fps. Only the moving parts of the blink use
the earlier profile's eyelid matte. Keep the original closed poses.
"""
from dataclasses import replace
from functools import wraps

import acting_eyes as ink
import motion_eyes as eyes
from acting_curves import S
from cheek299_pass import _under_lid


_TOUCH, _CLOSED = 11731.56, 11743.62
_LIFT, _MEET = 11773.20, 11789.23
_TURN, _REST = 11830.76, 11843.28


def _moving(f):
    return _TOUCH < f < _CLOSED or _LIFT < f < _MEET or _TURN < f < _REST


def _amount(f):
    if f < _CLOSED:
        return S(_TOUCH, _CLOSED, f)
    if f < _MEET:
        # Start the lift with the original release of the nose touch.
        # Slow the travel as the tilted pupil clears the lower eyelid.
        u = (f - _LIFT) / (_MEET - _LIFT)
        phase = u + u * (1. - u) * (.29 + .65 * (1. - 2. * u))
        return S(1., 0., phase)
    return S(_TURN, _REST, f)


def install():
    paint, aperture = eyes.ink_pupil, ink.aperture
    if getattr(paint, '_glance303', False):
        return

    @wraps(aperture)
    def lower_lid(c, name, t, side, eye, model, q, lower, close):
        if name != 'touch' or side or not _moving(60. * t) or close < .065:
            return aperture(c, name, t, side, eye, model, q, lower, close)
        if close > .851:
            return
        # The same tilted arc, two receding low glints and taper as in
        # cheek299. The upper lashes keep the original line and pivot.
        gain = (1., 1., S(.436, .272, close), S(.361, .236, close))
        spots = tuple((x, y, w*k, h*k, angle)
                      for (x, y, w, h, angle), k in zip(model.spots, gain))
        iris = replace(model, spots=spots)
        lid = replace(eye, width=eye.width*(1. - S(.247, .45, close)))
        c.save()
        try:
            c.clipPath(_under_lid(q, model, t, close), True)
            return aperture(c, name, t, side, lid, iris, q, lower, close)
        finally:
            c.restore()

    @wraps(paint)
    def profile(c, name, t, eye, side, close, cleared, ribbon, fringe):
        f = 60. * t
        if name == 'touch' and not side and _moving(f):
            close = _amount(f)
        return paint(c, name, t, eye, side, close, cleared, ribbon, fringe)

    profile._glance303 = True
    ink.aperture = lower_lid
    eyes.ink_pupil = profile
