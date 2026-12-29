"""Snapline01. Look to the raised forefinger before the answering smile.

Q take. The other hand comes into focus only after she has blinked back
to the horizon. No change to the wink, its timing, the hands or the sea.
"""
from dataclasses import replace
from functools import wraps


def install():
    import acting_eyes as eyes
    from acting_curves import Curve

    draw = eyes.aperture
    if getattr(draw, '_noon53', False):
        return

    # Film-frame numbers at 60 fps. The return is entirely under the closed lid.
    focus = Curve(3194., 0., 3199.3, 1., 3218.8, 1., 3224., 0.)
    cheek = Curve(3193.45, 0., 3199.47, .611, 3208., 1., 3213., .72, 3218., 0.)
    lift = Curve(3190., 0., 3194., .018, 3202., -.045, 3209., -.023,
                 3214.5, .009, 3219., 0.)
    former = eyes.SQUEEZE['frame']
    x0, y0 = eyes.gaze('frame', 3194. / 60.)

    def eyelids(t):
        k = former(t)
        f = 60. * t
        return k + lift(f) if 3190. < f < 3219. else k

    @wraps(draw)
    def finder(c, n, t, side, E, model, q, lower, close):
        f = 60. * t
        if n == 'frame' and side == 0 and 3193.45 < f < 3224.:
            # Stay inside the existing aperture to preserve lash overlap.
            a = focus(f)
            if a:
                x, y, rx, ry, angle = model.pupil
                strength = max(rx, .49 * ry) / 36.
                ox, oy = eyes.gaze(n, t)
                start = (x0, y0) if f < 3218.8 else (ox, oy)
                dx = (start[0] + (-12.6 - start[0]) * a - ox) * strength
                dy = (start[1] + (-6.6 - start[1]) * a - oy) * strength
                # Let the large sky reflection stay near the upper cornea.
                # Otherwise the moving upper lashes cut it flat at the accent.
                spots = tuple((sx + .885 * dx + (3.44 * a if j == 0 else 0.),
                               sy + .910 * dy + (6.05 * a if j == 0 else 0.), *rest)
                              for j, (sx, sy, *rest) in enumerate(model.spots))
                model = replace(model, pupil=(x + dx, y + dy, rx, ry, angle), spots=spots)
            # Her lower lid catches up, with the outside corners almost still.
            up = 3.14 * cheek(f)
            lower = tuple(v - h * up for v, h in zip(
                lower, (0., .42, 0., 1.41, 0., 1.20, 0., .29)))
        return draw(c, n, t, side, E, model, q, lower, close)

    finder._noon53 = True
    eyes.SQUEEZE['frame'] = eyelids
    eyes.aperture = finder
