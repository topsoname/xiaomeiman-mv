"""On the paper boat, let the kitten spot the star as it leaves the sail.

Install after the V50 shore19_scene + nightjib198_pass stacks at frames
[9510, 9594). The passenger's eyes, ears, skull and whisker reach use the
original projected head. Its blink, smile, paws and the boat are inherited.
"""
from dataclasses import replace
from functools import wraps

import deckhand
from acting_curves import C
from skiff import SHEET


# 60 Hz film frames. The glance leads the head by four frames. The
# embroidered point is still close to the flower at the album exposure.
_GLANCE = C(9511.9, 0., 9517.3, .962, 9521., 1., 9538., 1.,
            9549., .93, 9557.55, 0.)
_FLIGHT = C(9523., 0., 9533., .092, 9545., 1., 9551., .83,
            9563., .36, 9577., 0.)
_TURN = C(9515.65, 0., 9522.4, .424, 9530., .886, 9536., 1.,
          9546., .926, 9557., .597, 9564., .36, 9576.4, 0.)

# As the star clears the sail, let the wind lift the chin. The last
# part is felt with eyes shut. Release into the original lantern look.
_LIFT = C(9515.12, 0., 9520.3, 3.54, 9526., 8.29, 9529., 8.45,
          9535., 6.85, 9538., 6.65, 9544., 7.72, 9549., 9.,
          9558., 13.36, 9563., 11.6, 9571., 4.36, 9578., 0.)
_LEAN = C(9518.5, 0., 9531., .631, 9539., .437, 9546., .371,
          9555., .264, 9562., -.085, 9576.24, 0.)
_AIR = C(9520.7, 0., 9535., .504, 9543., .858, 9554., 1.,
         9563., .761, 9577.25, 0.)
_LISTEN = C(9517.5, 0., 9526.8, .895, 9535., .408, 9543., 1.05,
            9551., .445, 9559., -.187, 9572.5, 0.)

# Foreshorten the whiskers as they turn away from the camera near the
# mast. Restore their full projected length as the hull rocks back.
_REACH = C(9514., 0., 9521., .679, 9526., 1., 9531., .887,
           9537., .69, 9544., .564, 9549., .445, 9561., .216, 9575., 0.)


def _notice(c, n):
    p = c.pose
    turn, air = _TURN(n), _AIR(n)
    aim = complex(-.916 + .071 * turn, -.312 - .315 * _FLIGHT(n))
    pose = replace(p,
                   target=p.target + (aim - p.target) * (_GLANCE(n) * .983),
                   yaw=p.yaw - 20.9 * turn,
                   pitch=p.pitch - _LIFT(n),
                   roll=p.roll + 4.88 * _LEAN(n),
                   near=p.near - 7.25 * _LISTEN(n),
                   far=p.far + .43 * 7.25 * _LISTEN(n - 2.41),
                   wind=p.wind + .244 * air)
    return replace(c, pose=pose,
                   center=c.center + complex(-3.95 * turn, -5.21 * air),
                   draw=c.draw + .164 * _REACH(n))


def install():
    base = deckhand.sailor
    if getattr(base, '_murmur249', False):
        return

    @wraps(base)
    def sailor(u, act):
        c = base(u, act)
        n = (u + SHEET) * 60.
        return _notice(c, n) if 9511.9 < n < 9578. else c

    sailor._murmur249 = True
    deckhand.sailor = sailor
