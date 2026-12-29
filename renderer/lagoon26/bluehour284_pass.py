"""Ease the last three bends of the free sailor ribbon with the same breeze.

Append after the V56/57 PalmAir75_03 and _04 stacks. Only the loose ribbon
is touched. Angle envelopes travel down its length, independently of the
horizon and the resolution of the rendered image.
"""
from functools import wraps

import numpy as np

import longing
from halyard53 import ease, hem


def _bend(frame, centre):
    s = np.linspace(0., 1., len(centre))
    u = frame - 11. * s
    # One pressure wave, rising through the second breath and tapering
    # before the cut. Keep the old wind and its phase in each segment.
    gather = ease(u, 12606., 12652.)
    release = 1. - ease(u, 12800., 12838.)
    floor = .56 + .22 * ease(u, 12641., 12812.)
    swell = floor + (1. - floor) * np.exp(-((u - 12727.) / 45.) ** 2)

    # Blend the measured fold toward a soft arch. Keep the knot fixed
    # and let the last few centimetres still turn in the original gust.
    edges = np.diff(centre[:, 0] + 1j * centre[:, 1])
    tangent = np.r_[edges[0], edges[1:] + edges[:-1], edges[-1]]
    rest = np.deg2rad(44. - 70. * s + 8. * ease(s, .50, .85))
    fabric = ease(s, .08, .26) * (1. - .70 * ease(s, .80, 1.))
    return .40 * gather * release * swell * fabric * (rest - np.angle(tangent))


def install():
    previous = longing.flowing
    if getattr(previous, '_bluehour284', False):
        return

    @wraps(previous)
    def flowing(body):
        cloth = previous(body)
        frame = 60. * body.g.t
        if not 12606. < frame < 12849.:
            return cloth
        angle = _bend(frame, cloth[2])
        if not np.any(angle):
            return cloth
        # The production camera projects the same 3D centre and paired
        # cloth edges used by #53. The blouse shadow follows the result.
        result = hem(cloth, longing.camera.__self__.z, angle)
        if hasattr(body, '_shore10_cloth'):
            body._shore10_shape = result
        return result

    flowing._bluehour284 = True
    longing.flowing = flowing
