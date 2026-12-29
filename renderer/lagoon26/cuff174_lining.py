"""Cloth inside the turn. Append after shoreline173_contacts.

Shade the existing two underside rows, never the piping, silhouette or arm.
The darker inner seam shares the ink of the other poses. A small diffuse
bounce reaches the lower lip on the side looking back toward the sky.
"""
from functools import wraps
import numpy as np
import blouse
from pivot import Dance
from stagebody import lerp3, smooth

def _lining(arm, points):
    # Distance from the moving upper-arm axis controls how open this
    # part of the turned-under cloth is. Positive world y is down.
    radial = points - arm.root
    axis = arm.A[:, 1]
    radial -= (radial @ axis)[..., None] * axis
    clearance = smooth(np.linalg.norm(radial, axis=-1), 31., 62.)
    sky = smooth(radial[..., 1] + .31 * radial[..., 0], -47., 57.)
    light = clearance * smooth(sky, .15, .86)
    return lerp3(blouse.rgb(0xff263756), blouse.rgb(0xff5c7698), light)


class _Sleeves:
    def __init__(self, world):
        self.world, self.s = world, world.s

    def fabric(self, points, color, group, pen):
        if group in (45, 46) and np.isscalar(color) and color == 0xff99afcf:
            color = _lining(self.s.arms[group - 45], points)
        return self.world.fabric(points, color, group, pen)


def install():
    previous = blouse.sleeves
    if getattr(previous, '_cuff174', False):
        return

    @wraps(previous)
    def sleeves(world):
        if isinstance(world.s, Dance) and 10805. < (world.s.t + 179.52) * 60. < 10878.:
            world = _Sleeves(world)
        return previous(world)

    sleeves._cuff174 = True
    blouse.sleeves = sleeves
