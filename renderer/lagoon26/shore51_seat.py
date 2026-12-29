"""After the finger frame, give the lighthouse a moment before the two viewers.

Optional independent layer for the beginning of PortGlass01. Only an
incoming opacity changes. Flight, hair, skirt, water and lyrics retain
their full original clocks on both sides of the camera transition.
"""
from functools import wraps
import morningbay
import summer
from paper import S
from reflection import density


def _expose(v, clock, old, new, draw, *args):
    # Both old opacity envelopes are already applied in the scene.
    # Multiply by the ratio during entry, avoiding any second clock.
    if clock <= old[0] or clock >= new[1]:
        return draw(v, *args)
    opacity = S(clock, *new)
    if opacity <= .001:
        return
    with density(v, min(1., opacity/max(S(clock, *old), .0001))):
        return draw(v, *args)


def install():
    pair0, air0 = summer.pair, morningbay.air
    if getattr(pair0, '_shore51', False):
        return

    @wraps(pair0)
    def pair(v, u, p):
        return _expose(v, v.t, (55.284, 55.515), (55.341, 55.587), pair0, u, p)

    @wraps(air0)
    def air(v, u):
        if not 55.300 < v.t < 55.690:
            return air0(v, u)
        return _expose(v, u, (.270, .533), (.397, .648), air0, u)

    pair._shore51 = True
    summer.pair, morningbay.air = pair, air
