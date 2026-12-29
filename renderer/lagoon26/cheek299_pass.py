"""Answer the kitten's nuzzle with one soft blink.

Append to Freesia05, after the existing eye reflections and cheek contacts.
The original closed pose, its two time marks and the later portrait stay put.
"""
from dataclasses import replace
from functools import wraps

import skia as sk

import acting_eyes as ink
import motion_eyes as eyes
from acting_curves import S


_BEGIN, _REST = 7506.91, 7518.60
_OPEN, _END = 7536.30, 7554.34


def _inside(f):
    return _BEGIN < f < _REST or _OPEN < f < _END


def _under_lid(q, model, t, close):
    # The portrait is in profile. Project the closing arc
    # along the tilt of the iris, keeping its upper edge inside the lash.
    x, y, _, ry, _ = model.pupil
    dx, dy = ink.gaze('touch', t, .50)
    x += dx + .38*close
    y += dy - .081*ry*close
    line = ink.cubic(q, .632)[1]
    depth = 44.1*S(.858, .016, close) + 1.66 + 18.*S(.251, .065, close)
    rx = 12.8 + 50.*(1. - S(.051, .416, close))**1.73
    ry = 5.8 + .651*depth
    cy = line - ry + depth - 1.85
    cx = x + .519*(cy - y)
    opening = sk.Path()
    opening.addOval(sk.Rect.MakeLTRB(-rx, -ry, rx, ry))
    opening.transform(sk.Matrix.MakeAll(1., .515, cx, 0., 1., cy, 0., 0., 1.))
    return opening


def install():
    paint, aperture = eyes.ink_pupil, ink.aperture
    if getattr(paint, '_cheek299', False):
        return

    @wraps(aperture)
    def lower_lid(c, name, t, side, eye, model, q, lower, close):
        if name != 'touch' or side or not _inside(60.*t) or close < .065:
            return aperture(c, name, t, side, eye, model, q, lower, close)
        if close > .851:
            return
        # Leave the large catchlight under the normal eyelid matte. Let the
        # two lower reflections recede before the rising cheek reaches them.
        gain = (1., 1., S(.436, .272, close), S(.361, .236, close))
        spots = tuple((x, y, w*k, h*k, angle)
                      for (x, y, w, h, angle), k in zip(model.spots, gain))
        iris = replace(model, spots=spots)
        # Only the fine lower line tucks into the cheek. The upper ink and
        # lashes are still drawn by the original profile painter.
        lid = replace(eye, width=eye.width*(1. - S(.247, .45, close)))
        c.save()
        try:
            c.clipPath(_under_lid(q, model, t, close), True)
            return aperture(c, name, t, side, lid, iris, q, lower, close)
        finally:
            c.restore()

    @wraps(paint)
    def answer(c, name, t, eye, side, close, cleared, ribbon, fringe):
        f = 60.*t
        if name == 'touch' and not side and _inside(f):
            close = S(_BEGIN, _REST, f)*S(_END, _OPEN, f)
        return paint(c, name, t, eye, side, close, cleared, ribbon, fringe)

    answer._cheek299 = True
    ink.aperture = lower_lid
    eyes.ink_pupil = answer
