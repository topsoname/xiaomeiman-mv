"""A fleeting warm return from the bay while the girl's gaze rises.

Append after the existing V58 Mariner72_03 and Squint70_01 stacks.
The native eyelid clip, iris drawing, three catchlights and blink remain
in their original order. Only the pigment beneath two glints changes.
"""
from contextvars import ContextVar
from functools import wraps

import baylight
from paper import Paper, S, sk
from relay import pool


_frame = ContextVar('glimmer294_frame', default=None)


def _reflect(canvas, frame, x, y, rx, ry, tilt):
    # The bright path is widest while the camera reaches the balcony.
    # Let it settle as the gaze lifts, and recede before the cat enters.
    amount = S(frame, 1036., 1056.5) * (1. - S(frame, 1071., 1093.5))
    travel = S(frame, 1043., 1066.)
    model = baylight.MODELS['lean', 0]
    cx, cy = model.pupil[:2]

    def glint(i):
        # The corneal highlights travel a little less than the iris.
        sx, sy = model.spots[i][:2]
        return complex(sx + .81 * (x - cx) - x, sy + .86 * (y - cy) - y)

    high, low = glint(0), glint(1)
    centre = low + (high - low) * travel
    v = Paper(canvas, frame / 60., 1.)

    def warm(point, weight, size):
        if weight <= .001:
            return
        with v.at(point.real, point.imag, size):
            pool(v, -1., .7, 20., 19., 0xffffac38, .70 * weight)
            pool(v, -3., -.4, 15., 9., 0xffffd362, .78 * weight)
            pool(v, -2., .2, 12., 3., 0xfffff1bd, .69 * weight)

    with v.at(x, y, 1., tilt):
        # Keep a dark rim. This is the actual mirrored texture, upstream
        # of the skull transform and the perspective of the balcony.
        rim = sk.Path()
        rim.addOval(sk.Rect.MakeXYWH(1.7 - rx, 2. - ry, 2. * rx - 3.4, 2. * ry - 4.))
        v.clipshape(rim)
        with v.at(0., 0., 1., -tilt):
            pool(v, centre.real - .5, centre.imag + .9, 18., 16., 0xffffc25a, .53 * amount)
            warm(low, (1. - travel) * amount, .94)
            warm(high + 2.1j, travel * amount, 1.13)


def install():
    eye, oval = baylight.eye, baylight.oval
    if getattr(eye, '_glimmer294', False):
        return

    @wraps(eye)
    def lit(view, t):
        frame = 60. * t
        if not 1036. < frame < 1093.5:
            return eye(view, t)
        token = _frame.set(frame)
        try:
            return eye(view, t)
        finally:
            _frame.reset(token)

    @wraps(oval)
    def glass(canvas, x, y, rx, ry, angle, col):
        result = oval(canvas, x, y, rx, ry, angle, col)
        frame = _frame.get()
        if frame is not None and col == baylight.INK:
            _reflect(canvas, frame, x, y, rx, ry, angle)
        return result

    lit._glimmer294 = True
    baylight.eye = lit
    baylight.oval = glass
