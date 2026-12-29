"""Follow the embroidered corner from the linen to the small sail.

Optional final layer for V39 Moonlinen48_02, Moonlinen48_03, Shipyard63_01
and Shipyard63_02. The old print, seams and glint are painted by canvasail.
Only the progression of the existing print changes, before the glint flies.
"""
from functools import wraps
from math import atan2, degrees

import canvasail
from paper import S, lerp
from skiff import SHEET


def install(enabled=True):
    old = canvasail.dye
    if getattr(old, '_tidefold155', False):
        if not enabled:
            canvasail.dye = old.__wrapped__
        return
    if not enabled:
        return

    @wraps(old)
    def dye(a, mode=1):
        original = old(a, mode)
        n = (a.u + SHEET) * 60.
        if mode != 1 or not 9464. < n < 9518.88 or a.lock <= .091:
            return original

        # Keep the petals distinct through the deepest foreshortening.
        # The corner still shrinks with the cloth, in the cloth's own space.
        radius = 34. * lerp(a.scale, 1., .393 * S(a.lock, .091, .628))

        # Take in a little thread as the hem is seated. The main opening
        # follows the diagonal, with the original wind-driven overshoot.
        take = .215 * S(a.lock, .445, .959) + .785 * S(n, 9494.7, 9516.88)
        release = S(n, 9511., 9518.88)
        take = lerp(take, original[4], release)
        radius = lerp(lerp(radius, 37. * a.boat[2], take), original[2], release)

        # Keep the flower, its fine thread and the two original flecks
        # together on the projected panel as the sail catches the wind.
        f, k = .92 - .06 * take, .623 - .135 * take
        x, y = a.map(f, k)
        dx, dy = a.map(f + .016, k) - a.map(f - .016, k)
        return x, y, radius, degrees(atan2(dy, dx)), take

    dye._tidefold155 = True
    canvasail.dye = dye
