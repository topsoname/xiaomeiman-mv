"""Keep the smiling eye clear of the upright forefinger.

Append to Gaze72_02, Packet55_23, Irisward01 and SaltAir54_01.
The hand, gaze, lashes and eyelid timing still come from the original rig.
"""
from dataclasses import replace
from functools import wraps

import motion_eyes as eyes
from paper import S


def _smile(eye, close):
    # Move only the outer corner and tangent of the closed drawing. The
    # existing open-to-closed interpolation then carries both lids and the
    # full lash fan together. Leave an open eye completely unchanged.
    k = S(close, .012, .156)
    if k <= 0.:
        return eye
    x, y, a, b, *rest = eye.closed
    end = (x + 7.8 * k, y - 2.2 * k, a + 3.75 * k, b - .8 * k, *rest)
    return replace(eye, closed=end)


def install():
    old = eyes.ink_pupil
    if getattr(old, '_smilelash404', False):
        return

    @wraps(old)
    def paint(c, n, t, eye, side, close, cleared, ribbon, fringe):
        if n == 'frame' and side == 0:
            f = t * 60.
            # Keep away from the later photo and the sea handoff.
            if 3100.20 < f < 3145.20 or 3214. < f < 3234.:
                eye = _smile(eye, close)
        return old(c, n, t, eye, side, close, cleared, ribbon, fringe)

    paint._smilelash404 = True
    eyes.ink_pupil = paint
