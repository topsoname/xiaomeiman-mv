"""A small shift over the leading paw as the star drops toward the sea.

Use after each existing LightSail06–09 stack, including the directed
gaze whenever present. Nothing is painted over a finished picture.
"""
from dataclasses import dataclass, replace
from functools import wraps

from acting_curves import C
from skiff import SHEET
import deckhand as deck
from hankie import tails
from peepstage import kerchief
from shore19_scene import Passenger

# The free edge gets the breeze slightly after the cloth at the knot.
# The upper stream remains in its original channel below the cheek.
_ROOT = C(9545.,0.,9557.,.38,9574.,1.,9584.,.873,9596.,.581,9610.,0.)
_TIP = C(9547.,0.,9561.,.378,9578.,1.,9589.,.856,9599.,.59,9613.,0.)

# The existing eyes and ears lead. The neck follows before the shoulder,
# then the near paw takes the weight and the other steadies the paper.
_REACH = C(9574.8,0.,9584.,.383,9592.,.914,9597.,1.,9605.,.744,9616.,.42,9629.,.088,9640.,0.)
_SHIFT = C(9577.1,0.,9587.,.372,9595.,.904,9600.,1.,9607.,.824,9616.,.484,9629.,.159,9642.,0.)
_SINK = C(9580.,0.,9588.,.336,9597.,1.,9607.,.1,9617.,-.486,9639.,0.)
_ROCK = C(9576.64,0.,9585.,.574,9594.,1.,9601.,.723,9614.,0.,9622.,-.161,9635.,0.)
_PRESS = C(9582.,0.,9593.,.628,9599.,1.,9611.,.659,9629.,0.)
_DRAW = C(9574.9,0.,9584.,.287,9594.,.866,9599.,.993,9604.,1.,9613.,.657,9624.,.282,9632.,.106,9644.,0.)


@dataclass(frozen=True)
class _Passenger(Passenger):
    clock: float = 0.

    def kerchief(self):
        fabric = kerchief(self.pose, self.breeze, self.slip, self.angle, self.short)
        return replace(fabric, lag=fabric.lag - .96 * _ROOT(self.clock),
                       tip=fabric.tip - .89 * _TIP(self.clock))

    def ribbons(self, v):
        with v.at(self.center.real, self.center.imag, self.size):
            tails(v, self.kerchief())


def install():
    position, mitten, sailor = deck.position, deck.mitten, deck.sailor
    if getattr(position, '_harborwing95_lilt', False):
        return

    @wraps(position)
    def brace(h):
        t = 60. * (h.u + SHEET)
        if not 9576.64 < t < 9642.:
            return position(h)
        z, k, a, act = position(h)
        # Local to the rolling skiff, not a second motion of the camera.
        shift = complex(-10.34 * _SHIFT(t), 4.8 * _SINK(t))
        return z + h.z * deck.unit(h.boat[3]) * shift, k, a - 2.03 * _ROCK(t), act

    @wraps(mitten)
    def support(h, i):
        t = 60. * (h.u + SHEET)
        pressure = _PRESS(t - (2.85 if i else 0.))
        if pressure <= 0.:
            return mitten(h, i)
        z, a, firm, lift = mitten(h, i)
        # Pin both contact points. The existing wrist and toe curves
        # already know how to spread under the increased load.
        return z, a, firm + .418 * pressure * (.236 if i else 1.), lift

    @wraps(sailor)
    def lean(u, act):
        c = sailor(u, act)
        t = 60. * (u + SHEET)
        if not 9545. < t < 9644.:
            return c
        # Reach in the character's coordinates. Foreshorten the near
        # whiskers over the turn to preserve the gap at the eyelet.
        reach = complex(-3.23 * _REACH(t) / .703, 1.61 * _SINK(t + 1.82))
        return _Passenger(pose=c.pose, center=c.center + reach, size=c.size,
                          breeze=c.breeze, slip=c.slip, angle=c.angle,
                          short=c.short, pen=c.pen, glow=c.glow,
                          draw=c.draw + .199 * _DRAW(t), clock=t)

    brace._harborwing95_lilt = True
    deck.position, deck.mitten, deck.sailor = brace, support, lean
