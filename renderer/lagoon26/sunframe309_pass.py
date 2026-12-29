"""Let the two hands find the sun before the glint.

Append to Cove77_01, Cove77_02 and Cove77_03 after backsight242_pass.
Only the reverse shot changes. Keep the existing rig, fingers, focus,
aperture, water and the release into the lighthouse on their own clocks.
"""
from functools import wraps
from math import cos, radians, sin

import numpy as np
from paper import S, sk
import backsight242_pass as rig


def _settle(f, j):
    # The left hand sets the upper edge, then the right finds the corner.
    # Anchor the lower thumb below both reflections when the water lights up.
    a = S(f, 3269.35 + 3.55*j, 3286.66 + 3.81*j)
    d = 1. - a
    p = a * (1. - S(f, 3294.8, 3304.26))
    if j:
        return 63*d - 9*p, 38*d + 6.1*p + 19*a*d, 3.3*d + 1.09*p
    return -19*d + 12*p, -28*d + 11*p - 12*a*d, -3.78*d - 1.21*p


def install():
    original = rig.back
    if getattr(original, '_sunframe309', False):
        return

    @wraps(original)
    def draw(v, j, pose, ops, sea, light, k):
        f = v.t * 60.
        world = rig.projection.get()
        if world is None or not 3269. < f < 3304.26:
            return original(v, j, pose, ops, sea, light, k)

        x, y, angle = _settle(f, j)
        theta = radians(angle)
        c, s = cos(theta), sin(theta)
        ox, oy = (1178., 582.) if j else (703., 299.)
        # Move the hand in shot space. Convert back to the actual projected
        # drawing space so the circular aperture and the album crop stay put.
        move = np.array([[c, -s, ox*(1.-c) + oy*s + x],
                         [s,  c, oy*(1.-c) - ox*s + y],
                         [0., 0., 1.]])
        rel = np.linalg.inv(world) @ rig.matrix(v)
        with v.at():
            v.c.concat(sk.Matrix.MakeAll(*(np.linalg.inv(rel) @ move @ rel).ravel()))
            return original(v, j, pose, ops, sea, light, k)

    draw._sunframe309 = True
    rig.back = draw
