"""Sunshower01. Reopen on the sun, follow the second thought, then settle.

Local pose and pupil changes only. The original blink, smile, body rail,
thought drawings, moving reflections, typography and cut all run on their
existing clocks. Append to hn_scene+ocular+postmarks.
"""
from cmath import phase
from copy import copy
from dataclasses import dataclass, replace
from functools import cached_property
from math import degrees, radians, sin

import harbour
import sandthought as sea
from indicate import xy
from paper import S, lerp, sat


def _hold(n, a, b, c, d):
    return S(n, a, b) * (1. - S(n, c, d))


def _arc(n, a, b, c):
    return _hold(n, a, b, b, c)


def _soft(n, a, b):
    u = sat((n - a) / (b - a))
    return u ** 3 * (10. + u * (6. * u - 15.))


class _Attentive(harbour.Head):
    """Use the same ink and aperture as the other white kitten shots."""
    def __init__(self, pose, amount, light):
        super().__init__(pose)
        self.amount = amount
        self.light = light

    def _aperture(self, v, s, k):
        # The existing larger catchlight travels close to the drawn upper
        # lid on the rightward glance. Keep it a little inside the iris.
        # Local proxy only; the lower glint and the eyelid masks are intact.
        target = self.q.target
        shift = self.light * (.141 + .859 * S(target.real, -.761, .881))
        shift *= S(k, .149, .933)
        if not shift:
            return harbour.iris(v, s, k, target, 1. - k)
        lens = copy(v)
        marked = False

        def oval(x, y, w, h, col, *args, **kw):
            nonlocal marked
            if col == harbour.GLOW and not marked:
                marked = True
                x -= s * 1.722 * shift
                y += 1.64 * shift
                w *= 1. - .019 * shift
                h *= 1. - .073 * shift
            return v.oval(x, y, w, h, col, *args, **kw)

        lens.oval = oval
        harbour.iris(lens, s, k, target, 1. - k)

    def eye(self, v, s, level):
        if self.amount <= .000001 and not self.light:
            return super().eye(v, s, level)
        # Same head projection as harbour.Head.eye. Open a little wider
        # about the existing eye centres as the moon becomes recognisable.
        q, e = self.q, self.facial
        center = e(80.7 * s, -9.7 + q.lift * 4.)
        slope = e(80.7 * s + 4., -9.7) - e(80.7 * s - 4., -9.7)
        ax = degrees(phase(slope)) + s * (1.8 + 4.37 * sin(radians(q.yaw)))
        w = 3.44 * (abs(slope) / 8.) * (1. + .324 * self.amount)
        h = 3.36 * (1. + .033 * q.lift) * (1. + self.amount)
        with v.at(*xy(center), w, ax, h):
            if level < .41:
                level *= S(level, .159, .41)
            self._aperture(v, s, level)
        for j in range(3):
            x = 110. * s + (j - 1) * 13.1
            y = 31. + 1.73 * s * (j - 1) + 1.1 * q.lift
            a, b = e(x - 3.4, y + 9.5), e(x + 3.47, y - 9.1)
            v.line(*xy(a), *xy(b), harbour.ACC, 5.17, q.blush)


@dataclass(frozen=True)
class _Bust(sea.Bust):
    amount: float = 0.
    light: float = 0.

    @cached_property
    def head(self):
        return _Attentive(self.pose, self.amount, self.light)


def _turn(t, shot):
    n = t * 60.
    if not 4790. < n < 4878.:
        return shot
    b = shot.bust
    q = b.pose
    # Start the turn in the near-silent beat of the original blink. The
    # same head dip checks the old target on reopening. No second glance.
    nod = _arc(n, 4790., 4801.51, 4815.)
    lean = _arc(n, 4791.3, 4802.9, 4811.2)
    lift = _hold(n, 4805.5, 4820., 4823., 4853.)
    rest = _hold(n, 4821., 4845., 4851., 4877.)
    lock = _hold(n, 4804., 4815.56, 4825., 4852.)
    focus = S(t - sea.T0SHOT, 1.438, 1.776)
    x = lerp(-.747, .939, S(n, 4803.18, 4814.57)) - .216 * focus + .032 * lock
    y = -.78 + .078 * nod - .21 * lift - .16 * focus
    aim = lerp(q.target, complex(x, y), _hold(n, 4787.5, 4796., 4863., 4878.))

    # Screen-right pinna anticipates the head and eases back into its fur.
    # The other ear follows the skull instead of mirroring the first.
    perk = _soft(n, 4795.06, 4810.61) * (1. - _soft(n, 4809.95, 4834.53))
    echo = _arc(n, 4803.5, 4823.3, 4846.9)
    near = q.near + .98 * (1.62 * echo - 2.24 * rest)
    far = q.far + .98 * (-7.92 * perk - 1.91 * echo + 1.51 * rest)
    lead = _arc(n, 4798., 4807.31, 4818.15)
    follow = _arc(n, 4806.5, 4818.21, 4844.6)
    yaw = q.yaw + .96 * (1.13 * lead - 1.49 * follow)
    yaw -= .95 * _arc(n, 4813., 4826., 4848.)
    roll = q.roll - .58 * lean + 4.29 * 1.16 * _hold(n, 4822., 4849., 4852.5, 4878.)
    pitch = q.pitch + .88 * (1.74 * nod - 1.41 * lift - 4.31 * rest)
    center = b.center + 1j * (9.76 * lift - 1.98 * rest)
    pose = replace(q, pitch=pitch, roll=roll, yaw=yaw, target=aim, near=near, far=far)
    wide = .127 * _hold(n, 4804., 4821., 4834., 4858.)
    light = .97 * _hold(n, 4795., 4799., 4871., 4878.)
    return shot._replace(bust=_Bust(pose, center, b.size, b.breeze, b.slip,
                                     b.angle, b.short, b.pen, wide, light))


def install():
    previous = sea.study
    if getattr(previous, '_shore57', False):
        return

    def study(t):
        return _turn(t, previous(t))

    study._shore57 = True
    sea.study = study
