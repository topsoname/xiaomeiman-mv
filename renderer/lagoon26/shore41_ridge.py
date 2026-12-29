"""Let both beacons clear the distant hill without moving the tower.
Apply last to the carriage-window reels. The coast stays fixed in world
coordinates, including its reflection in the iris at the end of the shot.
"""
from functools import wraps
import coastline as bay
from paper import J, sk, mix, shape


# Same low peninsula, looking a little farther down its bay.
_BANK = [
    (-19., 434., 56., 441., 106., 431.),
    (147., 422., 167., 424., 191., 439.),
    (231., 464., 257., 472., 316., 475.),
    (394., 479., 447., 476., 505., 489.),
]


class _Coast:
    def __init__(self, view):
        self.view = view

    def __getattr__(self, name):
        return getattr(self.view, name)

    def curve(self, ops, color, *args, **kw):
        if (len(ops) != 12 or color != J or args or kw
                or ops[0] != (-200, 516) or ops[4] != (505, 489)):
            return self.view.curve(ops, color, *args, **kw)

        # Warm the air only between the hill and the rear of the tower.
        # End in the original blue at the foot of the headland.
        air = mix(J, 0xFFFFE2C4, .085)
        paint = sk.Paint(AntiAlias=True)
        paint.setShader(sk.GradientShader.MakeLinear(
            [(0., 0.), (616., 0.)], [J, air, air, J], [0., .39, .677, 1.]))
        self.view.c.drawPath(shape(*(ops[:2] + _BANK + ops[5:])), paint)


def install():
    old = bay.island
    if getattr(old, '_shore41', False):
        return

    # Frame 2805 is still looking at the unaltered central headland.
    # Start behind the carriage mask before the left coast comes into view.
    @wraps(old)
    def island(v, q):
        return old(_Coast(v) if 2804.5 < v.t * 60. < 3000. else v, q)

    island._shore41 = True
    bay.island = island
