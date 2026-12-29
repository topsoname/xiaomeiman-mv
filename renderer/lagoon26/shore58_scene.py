"""StarClasp01. Follow one falling leaf from the edge of the photo to the bark.

Use saltwind's pose age for both actors. Move neither the exposure time nor
the finished negative. Install last, after the paw, collar and paper layers.
"""
from cmath import phase
from copy import copy
from dataclasses import replace
from math import degrees

import breezy as pup
import saltwind as wind
import shibainu as dog
from indicate import turn
from paper import S, lerp


def _hold(n, a, b, c, d):
    return S(n, a, b) * (1. - S(n, c, d))


def _arc(n, a, b, c):
    return _hold(n, a, b, b, c)


def _brace(n):
    return _hold(n, 3690., 3716., 3732., 3748.)


def _blade(n, original):
    # The same stem passes close to the far ear, swings towards the cheek
    # and is lifted by the bark. The width and bank are the original ones.
    z, w, angle, bank = original
    ear = _arc(n, 3651., 3684., 3703.)
    sail = _arc(n, 3667., 3700., 3725.)
    low = _hold(n, 3704., 3731., 3733.2, 3747.8)
    fall = _hold(n, 3703.21, 3732.9, 3735.2, 3748.2)
    bend = _hold(n, 3696.43, 3728.61, 3732.1, 3746.72)
    gust = _arc(n, 3731., 3741., 3749.)
    delta = complex(-8. * ear + 7.1 * sail, 8.43 * sail)
    delta += .84 * complex(-15.71 * low, 16.26 * low) - 2.47j * gust
    delta += complex(-2.74 * fall, 7.83 * fall - 7.27 * low)
    delta -= 5.17 * _brace(n)
    twist = -7.16 * ear + 5.72 * sail + .84 * (-4.17 * low + 1.53 * gust)
    twist += 1.41 * bend - 1.33 * low
    return z + delta, w, angle + twist, bank


def _pose(n, g):
    # Tip the head after reopening. The nearer ear settles a few frames
    # behind the other, and a shift back over the rail frees the pendant.
    find = _arc(n, 3655., 3668., 3685.3)
    tip = _hold(n, 3662.6, 3695.3, 3697.1, 3727.25)
    follow = _hold(n, 3691., 3710.9, 3715.4, 3737.)
    seek = _arc(n, 3714., 3730., 3748.)
    breathe = _arc(n, 3720., 3734., 3748.)
    dx = g.dx + 4.69 * tip + 5.47 * follow - 3.21 * find + 4.97 * seek - 3.31 * breathe
    dy = g.dy - 5.33 * tip - 4. * find + 3.09 * breathe - 3.08 * seek
    near = g.near + 1.96 * _arc(n, 3676.4, 3695.6, 3715.75)
    near -= 2.82 * _arc(n, 3688., 3710., 3731.3)
    near += .55 * _arc(n, 3721., 3733.7, 3748.)
    rear = g.rear - 5.17 * _hold(n, 3661.45, 3683.8, 3685.3, 3707.35)
    rear += 1.91 * follow - .25 * seek
    return replace(g,
        dx=dx - 7.22 * _brace(n), dy=dy - 2.6 * _brace(n),
        roll=g.roll + 4.64 * tip - 1.31 * find - .79 * seek + .26 * breathe,
        yaw=g.yaw + 1.54 * tip + .79 * follow + 1.25 * seek,
        pitch=g.pitch + 1.22 * find + 1.36 * tip - .96 * seek + .89 * breathe,
        near=near, rear=rear, brow=g.brow + .52 * find + .27 * tip + .26 * seek)


class _Watch(dog.Peep):
    def __init__(self, g, style, n, blade):
        super().__init__(g, style)
        # Locate the stem on the plane of the eyes, before the paper is
        # rotated. The pose and the target can now follow independent arcs.
        z, w, angle, bank = blade
        stem = z + turn(angle) * complex(-.43, .042 * bank) * w
        origin = 0j
        tilt = 0.
        for x, y, offset, h in ((345., 452., -18.8, .943), (521.2, 376.1, -16.1, .914)):
            tangent = self.bow(x + 10., y) - self.bow(x - 10., y)
            a = degrees(phase(tangent)) + offset
            origin += self.bow(x, y) + turn(a) * complex(0., abs(tangent) / 20. * h * -29.)
            tilt += a
        ray = (stem - .5 * origin) * turn(-.5 * tilt)
        goal = complex(15.1 * ray.real, 12.6 * ray.imag) / abs(ray)
        focus = _hold(n, 3631., 3641., 3734., 3748.)
        # Acquire, follow, then return gently to the original held print.
        stop = _hold(n, 3642., 3653., 3663., 3680.)
        check = _hold(n, 3660., 3673., 3675., 3694.)
        side = _hold(n, 3684., 3702., 3708., 3726.)
        lift = _arc(n, 3716., 3733., 3746.4)
        lag = complex(-4.26 * stop - 1.13 * check + 1.61 * side - .98 * lift,
                      -1.13 * stop - 1.21 * check + .73 * side + 1.73 * lift)
        eye = lerp(g.eye, goal, focus) + lag * .72
        self.g = replace(g, eye=eye)
        self.light = 1.22 * focus * S(g.lid, .168, .893) * S(eye.real, 2., 11.)

    def look(self, v, s):
        # Let the same catchlight roll in from the upper lid on the glance.
        # Keep the original aperture, glint count and far-lid correction.
        a = self.light
        if not a:
            return super().look(v, s)
        proxy = copy(v)
        def glint(x, y, w, h, col, *args, **kw):
            if col == self.style.gleam and x == .249:
                x -= .132 * a
                y += .144 * a
                w *= 1. - .087 * a
                h *= 1. - .117 * a
            return v.oval(x, y, w, h, col, *args, **kw)
        proxy.oval = glint
        return super().look(proxy, s)


def install():
    gate = wind.Gate
    if getattr(gate, '_shore58', False):
        return
    previous = wind.spot

    def spot(u):
        n = 60. * (u + pup.T0)
        original = previous(u)
        return _blade(n, original) if 3651. < n < 3749. else original

    class Following(gate):
        _shore58 = True

        def __init__(self, u, style=dog.DAY):
            super().__init__(u, style)
            n = 60. * (u + pup.T0)
            if style is not dog.DAY or not 3631. < n < 3748.:
                return
            self.pup = _Watch(_pose(n, self.g), style, n, spot(u))
            self.g = q = self.pup.g
            # The original neck and chest use bound projections. Keep their
            # shoulder attachment and rebuild just the changed bone and pin.
            self.map = pup.Bone(pup.POLL,
                                pup.Rxyz(-1.6 + .27 * q.pitch, .39 * q.yaw, .238 * (q.roll - 2.71)),
                                pup.POLL + pup.vec(.827 * q.dx, .877 * q.dy, 5. * q.breath))
            self.tag = self.neck(409., 683.)

    wind.spot = spot
    wind.Gate = Following
