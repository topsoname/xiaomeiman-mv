"""Follow the cat's last gust into the hand, in BlueTuft01 and Nougat01.

Append after shore54_scene or floss39 respectively. The original actors
call the shared path until u=.28. From there the grip owns the cloud.
No changes to the text clock, hand articulation, sugar or album.
"""
from contextvars import ContextVar
from functools import wraps

import gesture
import sugargrip
import weather
import wx_candy
import wx_rain
from paper import S, lerp


def _pulse(n, a, b, c):
    return S(n, a, b) * (1. - S(n, b, c))


def _track(t):
    # Keep the view's centre on a broad arc. The cloud dips and tilts
    # about it, but the circular sky opening does not inherit the bob.
    p = S(60. * t, 2129., 2172.)
    x, y = weather.grip_pose(t - 35.92)[2:4]
    return (lerp(560., x, p),
            lerp(342., y, p) - 97. * (4. * p * (1. - p)))


def install():
    path = weather.path
    if getattr(path, '_wake202', False):
        return
    sky, drop, strokes = wx_rain.sky, wx_rain.drop, wx_rain.lines
    cotton, pose = gesture.cotton, sugargrip.pose
    clock = ContextVar('wake202_reach', default=None)

    @wraps(path)
    def flight(t):
        n = 60. * t
        q = path(t)
        if not 2124. < n < 2172.:
            return q
        q = q.copy()
        x, y = _track(t)
        w = S(n, 2124., 2129.)
        q[0] = lerp(q[0], x, w)
        q[1] = lerp(q[1], y, w)
        q[1] += (15. * _pulse(n, 2126., 2133., 2141.)
                 - 8. * _pulse(n, 2141., 2148., 2156.))
        q[3] += 3.2 * (-_pulse(n, 2127., 2140., 2151.)
                       + .706 * _pulse(n, 2151., 2159., 2171.))
        q[3] -= 4.1 * _pulse(n, 2151., 2159.8, 2171.)
        # A shallow recession under the gust, then back to the fingertips.
        z = 1. - .164 * _pulse(n, 2128., 2146., 2167.)
        q[2] *= z
        q[4] *= z
        return q

    @wraps(drop)
    def follow(t):
        # Hold the cat's upward look for the start of the lift.
        return drop(t) - 61. * _pulse(60. * t, 2129., 2143., 2159.)

    @wraps(strokes)
    def wind(v, t):
        n = 60. * t
        if not 2128. < n < 2158.:
            return strokes(v, t)
        x, y = flight(t)[:2]
        p = S(n, 2128., 2144.)
        d = _pulse(n, 2128., 2145.5, 2158.)
        dx = p * (x - 560.) * .94
        dy = p * (y - 304. - .136 * follow(t))
        # Carry only the existing last swirls behind the departing cloud.
        with v.at(dx + 480., dy + 285.):
            v.c.scale(1. + .43 * d, 1. + .06 * d)
            v.c.translate(-480., -285.)
            strokes(v, t - .133 * S(n, 2128., 2156.))

    @wraps(sky)
    def opening(v, t):
        if not 35.575 < t < 36.047:
            return sky(v, t)
        wx_rain.down(v, t)
        q = S(t, 35.575, 36.047)
        a, b = _track(t)
        x = lerp(522., a, .74)
        y = lerp(291. + 210. * S(t, 35.617, 35.918), b, .74)
        r = 1648. * q
        wx_candy.window(v, t, x, y, r)
        if q < 1.:
            v.dot(x, y, max(0., r - 13.), wx_rain.C,
                  .835 * (1. - S(q, .36, .984)), 3.41)

    @wraps(cotton)
    def reach(v, u, *args, **kw):
        # The hand uses its own nonlinear clock. Scope screen time to
        # just this draw so other uses of its pose stay untouched.
        n = 60. * v.t
        if not 2155.1 < n < 2174.4:
            return cotton(v, u, *args, **kw)
        token = clock.set(n)
        try:
            return cotton(v, u, *args, **kw)
        finally:
            clock.reset(token)

    @wraps(pose)
    def encounter(t):
        hand = pose(t)
        n = clock.get()
        if n is not None:
            x, y = hand.origin
            hand.origin = (x - 64. * (1. - S(n, 2155., 2173.)),
                           y + 246. * (1. - S(n, 2155., 2174.4)))
        return hand

    flight._wake202 = True
    weather.path = flight
    wx_rain.sky, wx_rain.drop, wx_rain.lines = opening, follow, wind
    gesture.cotton, sugargrip.pose = reach, encounter
