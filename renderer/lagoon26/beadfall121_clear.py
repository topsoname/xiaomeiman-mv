"""V35. Optional matte for the three seals' existing warm glints.

The seeded sky uses constant x and drifting y. Let its crowded points
finish their current pulse before the printed rims arrive, keeping all
other positions, phases and the handoff into BlueBloom intact.
"""
from copy import copy
from paper import R, S
import e_days


# Paper-space x of each point in the original seed-6 layout.
_RETIRE = {
    1708: (6408., 6421.),       # The flower on the blue seal
    1675: (6408.4, 6419.56),    # The blue hairline
    1666: (6423., 6436.),
    301:  (6434., 6449.),       # The navy seal's dark lower star
    407:  (6440., 6450.),       # Don't re-emerge through the receding seals
    934:  (6433., 6444.),
}


def _weight(x, n):
    key = round(x)
    if key == 359:              # The only glint cut by the top of the frame
        return 0.
    if key == 272:              # Brief pass close to the left shoulder
        return 1. - S(n, 6414., 6423.) * (1. - S(n, 6436.4, 6445.))
    window = _RETIRE.get(key)
    return 1. - S(n, *window) if window else 1.


def install():
    master = e_days.glints
    if getattr(master, '_beadfall121_clear', False):
        return

    def glints(v, x, y, w, h, count=15, col=R, seed=0, m=1):
        n = v.t * 60.
        if (6379.5 < n < 6478. and (x, y, w, h, count, col, seed, m) ==
                (960, 522, 1802, 979, 17, R, 6, 1.58)):
            q = copy(v)

            def star(cx, cy, radius, *args, **kwargs):
                return v.star(cx, cy, radius * _weight(cx, n), *args, **kwargs)

            q.star = star
            return master(q, x, y, w, h, count, col, seed, m)
        return master(v, x, y, w, h, count, col, seed, m)

    glints._beadfall121_clear = True
    e_days.glints = glints
