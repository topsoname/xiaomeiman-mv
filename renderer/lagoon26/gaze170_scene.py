"""Follow the two lifted hem corners. Append after sprig123_clasp."""
from dataclasses import replace
from functools import wraps
import acting_eyes as art
from acting_curves import S
import motion_eyes as face
import fitting


# Rest-cel offsets for the near and far iris, registered to the raised pinch
# through fitting.Top. The hold turns gently as the head catches up.
_RIGHT = (((4.97, 4.65), (5.36, 4.41)),
          ((3.07, 4.86), (3.69, 4.79)))


def _pupil(model, t, side):
    f = t*60.
    look = S(7064.41, 7070.89, f)
    follow = S(7070.65, 7101.42, f)
    leave = S(7107.19, 7102.2, f)
    left, right = _RIGHT[side]
    x, y, rx, ry, angle = model.pupil
    prior = art.gaze('fitting', t, max(rx, .49*ry)/36)
    dx, dy = (look*(a+(b-a)*follow-p)*leave
              for a, b, p in zip(left, right, prior))

    # Let the upper reflections lead. Keep the lower crescent inside the
    # slanted aperture as the eye moves across, until the original blink.
    dots = []
    for j, (u, v, *rest) in enumerate(model.spots):
        u += .885*dx
        v += .91*dy
        if j == 2:
            u -= look*leave*(1.15, .68)[side]
            v -= look*leave*(1.77, 1.88)[side]
        if j == 1:
            v -= look*leave*.57
        dots.append((u, v, *rest))
    return replace(model, pupil=(x+dx, y+dy, rx, ry, angle), spots=tuple(dots))


def _lid(eye, f, side):
    turn = S(7065.38, 7071.86, f)
    amount = 7.35*S(7030.95, 7041.2, f)*S(7108.55, 7103.5, f)
    amount *= .34+.66*turn
    # Carry both cubic handles with the gaze. Neither canthus moves.
    if side:
        shift = (0., 0., -.12*amount, .72*amount, -.1*amount, .94*amount, 0., 0.)
    else:
        shift = (0., 0., -.12*amount, .71*amount, .04*amount, .99*amount, 0., 0.)
    return replace(eye, opened=tuple(x+d*(1.-.11*turn)
                                      for x, d in zip(eye.opened, shift)))


def install():
    old, draw = art.aperture, face.ink_pupil
    if getattr(old, '_gaze170', False):
        return

    @wraps(old)
    def glance(c, n, t, side, E, model, q, lower, close):
        if n == 'fitting' and 7064.41 < 60.*t < 7107.19:
            model = _pupil(model, t, side)
        return old(c, n, t, side, E, model, q, lower, close)

    @wraps(draw)
    def lids(c, n, t, eye, side, close, cleared, ribbon, fringe):
        if n == 'fitting' and 7031. < 60.*t < 7108.55:
            eye = _lid(eye, 60.*t, side)
        return draw(c, n, t, eye, side, close, cleared, ribbon, fringe)

    glance._gaze170 = True
    art.aperture, face.ink_pupil = glance, lids
    if fitting.materials.cache_info().currsize:
        fitting.materials()[1].faceset.time = None
