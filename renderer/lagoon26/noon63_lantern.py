"""Catch the light with the sailor's eyes, then tilt towards its paper shade.

Append to StarWeight01, RiceGlow01 and RiceGlow02 after their existing casts.
The original wink and shoulder, deck fastenings and the light itself are untouched.
"""
from dataclasses import replace
from functools import wraps

from acting_curves import C
import deckhand
from skiff import SHEET


# Time is the same continuous 60 Hz clock used for the projected boat, including
# sub-exposures. The head turns in the local space of the tilting hull.
_listen = C(9570.7, 0., 9579.6, 1., 9586, .68, 9595, .18,
            9608, .4, 9624, .275, 9656, 0.)
_look = C(9574, 0., 9580, .393, 9586, .916, 9595, .962, 9604, .974,
          9619, .965, 9625, .85, 9636, 0.)
_follow = C(9576, 0., 9587, 1., 9602, 1., 9618, .84, 9628, .72, 9653, 0.)
_watch = C(9574, 0., 9581, -.384, 9591, .463, 9596, .449,
           9607, -.466, 9625, -.548, 9636, 0.)
_bow = C(9573, 0., 9581, -1.15, 9594, 5.55, 9597, 5.44,
         9613, -8.7, 9625, -8.46, 9643, 0.)
_turn = C(9574, 0., 9580, .297, 9596, .997, 9608, .981, 9624, .79, 9643, 0.)
_cant = C(9574, 0., 9594, 1.49, 9617, -1.53, 9655, 0.)
_smile = C(9578, 0., 9596, -.14, 9604, -.126, 9619, .046, 9632, .067, 9647, 0.)


def _notice(c, n):
    p = c.pose
    ear = _listen(n)
    # A tiny offset on the lids continues the direction of the earlier wink.
    # The gaze changes first. The muzzle follows the rising shade as it opens.
    q = replace(p,
                near=p.near - 3.44 * ear, far=p.far + 1.91 * _listen(n - 1.62),
                left=_look(n + .43), right=_look(n - .39),
                target=p.target + complex(-.472 * _follow(n), _watch(n)),
                yaw=p.yaw - 12.43 * _turn(n), pitch=p.pitch + _bow(n),
                roll=p.roll + .912 * _cant(n), wind=p.wind + .104 * ear,
                mouth=p.mouth + _smile(n))
    return replace(c, pose=q)


def install():
    base = deckhand.sailor
    if getattr(base, '_noon63_lantern', False):
        return

    @wraps(base)
    def aboard(u, act):
        c = base(u, act)
        n = (u + SHEET) * 60.
        if not 9570.7 < n < 9657.62:
            return c
        return _notice(c, n)

    aboard._noon63_lantern = True
    deckhand.sailor = aboard
