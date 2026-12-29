"""Open the sailor's near wrist into its shoulder as the paw clears the rail.

Install last on the shore19_scene sailing stacks, [9480, 9660).
No changes to registration, paw pressure, toe curves, or the other foreleg.
"""
from functools import wraps

import deckhand
from paper import S, lerp
from skiff import SHEET
import shore19_scene


def _reach(h, pose):
    # Project the shoulder in the mirrored wrist axes. Using the current
    # torso and wrist poses carries the curve through the roll and landing.
    base, scale, turn, _ = deckhand.position(h)
    x, y, width, roll, height = pose
    shoulder = base + scale * deckhand.unit(turn) * complex(-75., 65.)
    arm = (shoulder - complex(x, y)) / deckhand.unit(roll)
    dx = -arm.real / width * 28.5 / max(64., -arm.imag / height)
    return min(9., max(-9., dx))


def install():
    held = shore19_scene.held
    if getattr(held, '_nightjib198', False):
        return

    @wraps(held)
    def wrist(h, side):
        info = held(h, side)
        if side >= 0:
            return info
        f = (h.u + SHEET) * 60.
        k = S(f, 9481.38, 9507.22) * (1. - S(f, 9611.32, 9653.26))
        if not k:
            return info
        pose, path, y, load, lift, glow = info
        aim = _reach(h, pose)

        def ease(old, target):
            return tuple(lerp(a, b, k) for a, b in zip(old, target))

        # Only the two open ends above the paw change. Keep the lower
        # curves and the point of contact in the original paw coordinates.
        p = list(path)
        p[0] = ease(path[0], (-16.65 + aim*.33, -24.71 + 4.15*lift - 1.23*load))
        p[1] = ease(path[1][:4], (-25.52 + aim*.33, -21.26, -31.64, -14.54)) + path[1][4:]
        p[-1] = ease(path[-1], (31.59, -10.99, 23.86 + aim*.47, -20.95,
                                22.36 + aim, -32.89 + 6.2*lift))
        return pose, p, y, load, lift, glow

    wrist._nightjib198 = True
    shore19_scene.held = wrist
