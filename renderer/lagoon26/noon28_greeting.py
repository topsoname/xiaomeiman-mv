"""One little nose lift, leading the girl's blink.

Append after shore14_scene in Nest01 and Nest02. The righting movement
finishes before the kitten's second open-eyed hold. No change to the
ear keys, lids, girl's profile, wrist or the evening / moon match.
"""
from cmath import exp
from math import radians, cos, sin

import cv2
import numpy as np

from acting_curves import C, S

# The muzzle starts up a little before the rest of the head. During the
# hold the nose can yield, then the ear rights itself before the chin drops.
RISE = C(124.38, 0., 124.583, -.117, 124.67, -.055, 124.903, .73,
         125.067, 1., 125.37, .838, 125.665, .79, 125.82, .677,
         125.97, .392, 126.14, .109, 126.258, 0.)
TURN = C(124.498, 0., 124.639, -.065, 124.873, .523, 125.113, 1.,
         125.395, .924, 125.626, .824, 125.824, .494,
         125.991, .192, 126.201, 0.)

# In the same coordinates as acting_cat.patch. This is the forward edge
# of the dark button on the kitten, measured from the collar joint.
NOSE = complex(531.5 - 334., 476. - 623.)

def pose(t, q):
    base = radians(-1.31) * q
    turn = base - radians(2.38) * TURN(t)
    rise = 7.95 * RISE(t)
    press = (S(.614, .993, q) * S(125.994, 125.779, t)) ** 1.42
    # Advance only to the line of contact. Once this line is reached the
    # extra forward reach is taken up by the neck, not the girl's face.
    arc = complex(-.667 * rise - 3.66 * press, -rise)
    point = (NOSE + complex(20., -1.39) * q) * exp(1j * base)
    pull = (point + arc) * exp(-1j * turn) - NOSE
    return turn, pull

def install():
    import acting_cat as cat
    import motion_eyes as eyes

    previous = eyes.lean_in
    if getattr(previous, '_noon28', False):
        return

    def nuzzle(out, t):
        if not 124.38 < t < 126.258:
            return previous(out, t)
        q = cat.LEAN(t)
        angle, pull = pose(t, q)
        # Work on the existing isolated kitten cel, not on the final image.
        # The authored influence goes to zero above the stationary collar.
        sl, mask, x, y, arm_x, arm_y, weight = cat.patch()
        area = out[sl]
        occupied = cat.cat_mask(area, mask)
        head = cv2.bitwise_and(area, area, mask=occupied)
        area[occupied > 0] = 0
        c = cos(angle) - 1.
        s = sin(angle)
        u = x + c * arm_x + s * arm_y - pull.real * weight
        v = y - s * arm_x + c * arm_y - pull.imag * weight
        # Below the jaw, hand over to the original neck arc a little earlier.
        # This keeps every part of the scarf on its existing marks.
        rows = slice(562 - sl[0].start, 627 - sl[0].start)
        b = radians(-1.31) * q
        c0, s0 = cos(b) - 1., sin(b)
        ax, ay, w = arm_x[rows], arm_y[rows], weight[rows]
        u0 = x[rows] + c0 * ax + s0 * ay - 20. * q * w
        v0 = y[rows] - s0 * ax + c0 * ay + 1.39 * q * w
        k = np.clip((y[rows, :1] + sl[0].start - 562.) / 48., 0., 1.)
        k = 1. - k*k*(3. - 2.*k)
        u[rows] = u0 + k * (u[rows] - u0)
        v[rows] = v0 + k * (v[rows] - v0)
        ink = cv2.remap(head, u, v, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
        bg = area.astype(np.uint16) * (255 - ink[:, :, 3:]).astype(np.uint16)
        area[:] = np.minimum(255, ink.astype(np.uint16) + (bg + 127) // 255).astype(np.uint8)

    nuzzle._noon28 = True
    eyes.lean_in = nuzzle
