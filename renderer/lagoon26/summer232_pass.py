"""An anchored demi-rise before the later full turn.

Use after the original fitting-room layers. Her heel follows the two existing
hem lifts. The toe rocks along the drawn outsole. The support foot is locked.
"""
from functools import wraps
from math import radians, sin, cos

import numpy as np
import fitting
import stagebody as body
import spool
import sole89_lift as ink

IN, OUT = 7034.52, 7137.74
HIP = body.local(533., 730., -17.)
KNEE = body.local(560., 1042., 29.)
ANKLE = body.local(601., 1394., -24.)


def _ease(f, a, b):
    u = min(1., max(0., (f-a)/(b-a)))
    return u*u*u*(10. + u*(-15. + 6.*u))


def _weight(f):
    return _ease(f, IN, 7063.7)*_ease(f, OUT, 7098.62)


def _lift(f):
    return _ease(f, 7051.96, 7090.83)*_ease(f, 7135.08, 7101.42)


def _dress(z, t, f):
    w, lift = _weight(f), _lift(f)
    origin = fitting.pose(t)[0](fitting.WAIST)
    shift = body.vec(-22.6, 3.4, 1.2)*w
    # Carry the skull, collar, two hands and their contact patches together.
    # A small opposing roll in the lower folds follows the hips.
    turn = body.Rxyz(-.23*lift, 4.05*lift, -1.15*lift)
    posed = (z-origin) @ turn.T + origin + shift
    after = _ease(f, 7064., 7096.)*_ease(f, OUT, 7107.4)
    low = .92*body.smooth(z[:, 1], 540., 1040.)
    knee = .92*after*body.smooth(z[:, 1], 776., 1140.)
    knee *= np.exp(-.5*((z[:, 0]-541.)/121.)**2)
    posed[:, 0] += low*(3.5*w - 4.*after)
    posed[:, 1] += low*w*.018*(z[:, 0]-483.) - 17.*knee
    posed[:, 2] += 29.*knee
    return posed


# Fit to the bottom edge of the right loafer. Travel by arc length, so that
# the tangent changes without sliding across the floor or crushing the toe.
_U = np.linspace(0., 32., 129)
_G, _H, _I = .0057644838, -.000169782928, .00000718117243
_RATE = _U*(2.*_G + _U*(3.*_H + _U*4.*_I))
_STEP = np.hypot(_RATE, 1.)
_LENGTH = np.r_[0., np.cumsum(.125*(_STEP[:-1]+_STEP[1:]))]
_AXIS = np.arange(515., 760.)
_FLEX = 1. - .282*body.smooth(_AXIS, 614., 703.)


def _shoe(x, y, amount):
    a = radians(26.8)*amount
    ball = a*(1. - .282)
    u = np.interp(np.tan(ball), _RATE, _U)
    xp = 692. + u
    yp = 1514.946 - u*u*(_G + u*(_H + u*_I))
    floor = 692. + np.interp(u, _U, _LENGTH)
    # Use the sole as a short flexible beam. The toe turns less than the
    # heel. Its neutral line is inside the shoe, not at the ground plane.
    angle = a*_FLEX
    cs, sn = np.cos(angle), np.sin(angle)

    def integral(q):
        total = np.r_[0., np.cumsum(.5*(q[:-1]+q[1:]))]
        return np.interp(x, _AXIS, total) - np.interp(xp, _AXIS, total)

    mid = 1463.
    X = floor + integral(cs) - (y-mid)*np.interp(x, _AXIS, sn) - (mid-yp)*sin(ball)
    Y = 1514.946 + integral(sn) + (y-mid)*np.interp(x, _AXIS, cs) + (mid-yp)*cos(ball)
    depth = -(x-xp)*sin(a)*.24 + (yp-y)*(1.-cos(a))*.53
    return body.local(X, Y, -24.+depth) - body.local(x, y, -24.)


def _shin(t, amount, shift):
    # Solve against both poses. Only the change between those two shin
    # rotations belongs here, as the first weight shift is already animated.
    hip = fitting.pose(t)[0](HIP)
    lifted = hip + shift
    ankle = ANKLE + _shoe(601., 1394., amount)
    pole = body.align(ANKLE-HIP, ankle-lifted) @ (KNEE-HIP)
    pole[0] += 10.3*amount
    first = body.bend(HIP, KNEE, ANKLE, hip, ANKLE)[1]
    second = body.bend(HIP, KNEE, ANKLE, lifted, ankle, pole)[1]
    return body.Bone(ANKLE, second.r @ first.r.T, ankle)


def _legs(mesh, z, t, f):
    x, y = mesh.x, mesh.y
    amount = _lift(f)
    travel = body.vec(-22.6, 3.4, 1.2)*_weight(f)
    left = (mesh.weight[:, None]*travel)*(.2, .52, .28)
    # Follow the actual air gap. A vertical cut catches the projecting
    # buckle on the planted foot when the other shoe rolls forward.
    split = np.interp(y, [1024., 1130., 1198., 1320.], [453., 457., 470., 506.])
    right = body.smooth(x-split, -17., 17.)
    shin = _shin(t, amount, travel)
    ankle = shin(ANKLE)
    sock = body.smooth(y, 1337., 1451.)
    posed = body.lerp3(shin(z), z + _shoe(x, y, amount), sock)
    # Restore the radius lost to linear blending across the ankle.
    turn = abs(np.arctan2(shin.r[1, 0], shin.r[0, 0])) + radians(26.8)*amount
    gain = 1./np.sqrt(1. - 2.*sock*(1.-sock)*(1.-cos(turn)))
    delta = (posed-ankle)*gain[:, None] + ankle - z
    return z + body.lerp3(left, delta, right)


def _press(v, amount):
    # Use the same wash and both original silhouettes. Let the heel lose
    # contact before the dark part of the footprint rolls to the toe.
    level = 1. - 1./(1. + 5.4*amount)
    stops = tuple((u, a*(1.-level*1.12*body.smooth(u, .85, .31))) for u, a in ink.RIGHT)
    narrow = .365*_ease(amount, 0., 1.)
    v.c.saveLayer(ink.sk.Rect.MakeLTRB(805., 982., 1132., 1034.), None)
    try:
        v.curve(ink.GROUND, ink.N, 0., .06)
        ink.tint(v, ink.FRONT, 869.4, 931.82, ink.LEFT)
        with v.at(1096.68*narrow, 0., 1.-narrow, 0., 1.):
            ink.tint(v, ink.SIDE, 990.25, 1096.68, stops)
    finally:
        v.c.restore()


def install():
    upper, lower, shade = fitting.Top.place, fitting.Lower.place, spool.shade
    if getattr(lower, '_summer232', False):
        return

    @wraps(upper)
    def hem(self, t):
        z = upper(self, t)
        f = (t + 116.917)*60.
        return _dress(z, t, f) if IN < f < OUT else z

    @wraps(lower)
    def legs(self, t):
        z = lower(self, t)
        f = (t + 116.917)*60.
        return _legs(self, z, t, f) if IN < f < OUT else z

    @wraps(shade)
    def ground(v):
        f = v.t*60.
        amount = _lift(f) if IN < f < OUT else 0.
        return _press(v, amount) if amount else shade(v)

    legs._summer232 = True
    fitting.Top.place, fitting.Lower.place, spool.shade = hem, legs, ground
