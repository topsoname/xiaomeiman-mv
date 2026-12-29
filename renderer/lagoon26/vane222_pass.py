"""Follow the rising star with eyes, then chin. SkylarkKiss01 after marrow43."""
from functools import wraps
from math import cos, radians, sin

import numpy as np
import motion
import motion_eyes
from paper import S


def _gate(f, a, b, c, d):
    return S(f, a, b) * S(f, d, c)


def _turn(t):
    # Let the turn settle before the blue iris covers her face.
    return _gate(60. * t, 8847.31, 8864.27, 8876.51, 8884.33)


def _watch(t):
    f = 60. * t
    # The first movement is up and left, following the launch. As the star
    # passes above the wrist and shoulder, the iris comes back toward centre.
    lead = _gate(f, 8845.51, 8857.02, 8874.28, 8886.33)
    axis = _gate(f, 8848.87, 8866.13, 8876.33, 8886.87)
    return 1.107 * (2.19 * axis - .58 * lead), 1.107 * (-1.67 * lead - .33 * axis)


def _nape(rig):
    field = rig.patch((328, 0, 1044, 408), 4)
    x, y = field.x, field.y
    ease = motion._ease
    # Keep the jaw and temple on the same arc. Fall away over the exposed
    # neck, above the sailor collar, and leave the reaching sleeve alone.
    seam = np.interp(x,
                     [344, 409, 455, 481, 509, 529, 575, 619, 658, 712, 739, 801, 902, 936],
                     [279, 315, 321, 321, 327, 329, 322, 307, 312, 317, 305, 290, 279, 268])
    veil = seam - 24. - 59. * ease(463., 586., x) - 32. * ease(570., 746., x)
    head = ease(seam, veil, y) * ease(364., 388., x) * ease(982., 936., x)
    head *= 1. - ease(209., 238., y) * ease(420., 407., x)

    # The existing wind still leads the tips. Carry the flower with the
    # temple and delay just the free strands by up to three frames.
    curl = ease(655., 902., x)
    carry = 1. - .742 * curl
    weight = 1. - .917 * ease(643., 830., x)
    field.edge_y = np.copy(field.edge)
    a, b = x - 541., y - 242.
    angle = radians(6.32)
    for j, part in enumerate((1. - curl, curl)):
        mask = head * part
        field.pose(lambda t, j=j: sin(angle * _turn(t - .051 * j)),
                   (-b + 10.6) * mask * carry, (a - 7.6) * mask * weight)
        field.pose(lambda t, j=j: 1. - cos(angle * _turn(t - .051 * j)),
                   a * mask * carry, b * mask * weight)

    # Anchor the clear guard row so the top edge never repeats a strand.
    evaluate = field.evaluate

    def sample(t, work):
        points = evaluate(t, work)
        points[0] = field.base[0]
        return points

    field.evaluate = sample


def install():
    perform = motion.perform
    look = motion_eyes.directed_look
    if getattr(perform, '_vane222', False):
        return

    @wraps(perform)
    def bind(r, n):
        perform(r, n)
        if n == 'swim':
            _nape(r)

    @wraps(look)
    def focus(n, t, strength=1.):
        x, y = look(n, t, strength)
        if n == 'swim' and 8845.51 < t * 60. < 8886.33:
            dx, dy = _watch(t)
            return x + dx, y + dy
        return x, y

    bind._vane222 = True
    motion.perform = bind
    motion_eyes.directed_look = focus
    motion._rig.cache_clear()
