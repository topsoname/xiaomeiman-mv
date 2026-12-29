"""Open the existing gold on the nearest crest over a short range of slopes.

Append after shore22_scene on SailDusk01.  Keep the projected wave, the
independent star glints, the horizon, and all foreground drawing intact.
"""
from copy import copy
from functools import wraps

from paper import S, op, sk
import shore22_scene as water

FIRST, LAST = 12528., 12564.
LIMIT = 238.


def _exposure(q, depth):
    # Use the wind already travelling through the ripple.  On this swell
    # the light reaches the viewer's left just before the right.
    t = q.t - .135 - (193. - depth) * .00063
    middle = water.WIND(t)
    weights = []
    for x in water.KNOTS:
        drift = 1.98 * (water.WIND(t - .00067 * x) - middle)
        lead = min(.45, max(-.45, drift))
        weights.append(S(LIMIT - depth + lead - .073, -1.02, 1.02))
    return weights


def _sample_depth(depth):
    # The original painter stops at 238. Extend its terminal material
    # sample with a continuous first derivative for the faint pre-roll.
    # Screen points are still taken from the unmodified projected path.
    width = .55
    if depth <= LIMIT - width:
        return depth
    delta = max(0., LIMIT + width - depth)
    return min(LIMIT - .000001, LIMIT - delta * delta / (4. * width))


def install():
    original = water.tracer
    if getattr(original, '_shore76_near', False):
        return
    if not getattr(water.bay, '_shore22', False):
        raise RuntimeError('shore76_scene needs shore22_scene installed first')

    @wraps(original)
    def tracer(v, q, path, d, k):
        if not (FIRST < 60. * q.t < LAST and LIMIT - 2. < d < LIMIT + 2.):
            return original(v, q, path, d, k)
        weights = _exposure(q, d)
        if max(weights) < .0001:
            return
        if min(weights) > .9999:
            return original(v, q, path, d, k)

        # Both colours of the same thin crest pass through this one mask.
        canvas = copy(v)
        axis = [(float(q.sx + x), .0) for x in (water.KNOTS[0], water.KNOTS[-1])]

        def strip(shape, pigment, sw=0., a=1.):
            ink = sk.Paint(AntiAlias=True)
            ink.setShader(sk.GradientShader.MakeLinear(
                axis, [op(pigment, a * weight) for weight in weights]))
            v.c.drawPath(shape, ink)

        canvas.path = strip
        return original(canvas, q, path, _sample_depth(d), k)

    tracer._shore76_near = True
    water.tracer = tracer
