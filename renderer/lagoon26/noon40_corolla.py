"""Keep a single point of interest as the whale's amber star opens.

Install after seaedge30. All three functions are local to this breath.
The two existing droplet highlights lead and follow, and the petal
silhouette replaces the contracting star before it shrinks to a pin.
No change to the spout, 3-D hinges, the camera or the path to the hand.
"""
from dataclasses import replace
from functools import wraps


def install():
    import foamveil30 as air
    from paper import S

    if getattr(air, '_noon40_corolla', False):
        return
    bead, carry, flower = air.bead, air.carry, air.rendering

    @wraps(bead)
    def droplets(v, t, i, m, c, F, r):
        if i in (2, 8) and 167.49 < v.t < 167.814:
            # The left fleck crests before the flower opens. Its partner
            # on the right regains the light while the flower floats up.
            offset, reduction = (.024, .4203) if i == 2 else (-.044, .5137)
            fade = S(t, 1.350, 1.432) * (1. - S(t, 1.484+offset, 1.650+offset))
            c = replace(c, stars=c.stars*(1. - reduction*fade))
        return bead(v, t, i, m, c, F, r)

    @wraps(carry)
    def seed(v, t, F, r, c):
        if 167.49 < v.t < 167.631:
            bridge = S(t, 1.350, 1.417) * (1. - S(t, 1.417, 1.491))
            c = replace(c, seed=c.seed*(1. + .154*bridge))
        return carry(v, t, F, r, c)

    @wraps(flower)
    def open_bud(v, t, c, p, r, h):
        if 167.49 < v.t < 167.795:
            # Local forward motion only. Match the original radius and
            # velocity again before the liquid curls have disappeared.
            r += 4.85*S(t, 1.350, 1.422)*(1. - S(t, 1.422, 1.655))
        return flower(v, t, c, p, r, h)

    air.bead, air.carry, air.rendering = droplets, seed, open_bud
    air._noon40_corolla = True
