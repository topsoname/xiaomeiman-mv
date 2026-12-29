"""Let her open eye settle into the hand finder before the sea comes through.

V44 LightCut54_01 and SunDial68_01, after the existing eyelid and iris passes.
Coordinates below are local to the original cel, not the output resolution.
"""
from dataclasses import replace
from functools import wraps

import acting_eyes as eyes
from paper import S


def _frame_focus(art, f):
    # One small look, arriving just ahead of the second thumb glint. The
    # release starts only once the iris matte has covered the eye.
    look = S(f, 3244.18, 3249.84) * (1. - S(f, 3270.84, 3278.6))
    light = S(f, 3244.18, 3252.444) * (1. - S(f, 3268.64, 3277.32))
    x, y, rx, ry, angle = art.pupil
    dx, dy = 8.73 * look, 1.36 * look
    spots = []
    for j, (u, v, w, h, slope) in enumerate(art.spots):
        # The catchlights lag the iris. Keep the upper glint round under
        # the lash, and the lower arc clear of the smiling cheek.
        sx, sy = u + .832 * dx, v + .91 * dy
        if j == 0:
            sx += .11 * light
            sy += 5.98 * light
        elif j == 2:
            sx, sy = u + .908 * dx, v - 1.02 * light
        spots.append((sx, sy, w, h, slope))
    return replace(art, pupil=(x + dx, y + dy, rx, ry, angle), spots=tuple(spots))


def install():
    previous = eyes.aperture
    if getattr(previous, '_lookglass191', False):
        return

    @wraps(previous)
    def aperture(c, n, t, side, E, model, q, lower, close):
        f = 60. * t
        if n == 'frame' and side == 0 and 3244.18 < f < 3278.6:
            model = _frame_focus(model, f)
        return previous(c, n, t, side, E, model, q, lower, close)

    aperture._lookglass191 = True
    eyes.aperture = aperture
