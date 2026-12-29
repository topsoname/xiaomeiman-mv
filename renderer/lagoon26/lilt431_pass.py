"""A small arc toward the audience between the bottle and the shutter.

Append after the complete V69 stack on [7956, 8010). Work in the original
camera's units and take all five shutter samples independently. No new art.
"""
from functools import wraps
from math import hypot, pi, sin

import starwell as well
import windowkey as key
from paper import S, event, lerp

_BEGIN = 7956.15
_LIFT = key.FREE * 60.
_PEAK = 7978.85
_SETTLE = 7995.32


def _radius(f):
    """Match well.exhale before the handover and key.paint on the way down."""
    t = f / 60.
    small = 1.052 * (21.4 + 9.3 * event(t - key.PUSH, -.128, .31))
    base = lerp(small, 36.7, S(t, 132.791, 133.164))
    k = S(f, _BEGIN, 7960.)
    want = 31.85 + (59.4 - 31.85) * S(f, 7957.8, _PEAK)
    want -= (59.4 - 36.7) * S(f, _PEAK, _SETTLE)
    scale = 1. + k * (want / base - 1.)
    return scale, scale * base


def _heart(v, x, y, r, color, a, angle, f):
    # One evolving contour avoids little corners poking through a white disk.
    q = S(f, 7964.5, 7986.5)
    u, b = .193 * (1. - q), .51 * q
    rx, ry = u + b, u + b * 1.16
    cx, cy = u * .55228475 + b * .12, u * .55228475 + b * .12 * 1.16
    dx, dy = u + b * .24, u + b * .24 * 1.16
    with v.at(x, y, r, angle):
        v.curve([(0., -ry), (cx, -dy, dx, -cy, rx, 0.), (dx, cy, cx, dy, 0., ry),
                 (-cx, dy, -dx, cy, -rx, 0.), (-dx, -cy, -cx, -dy, 0., -ry), ()],
                color, 0, a)


def _stroke(v, f, pts, color, w, a, r):
    # Taper the existing pair of strokes. Leave the turning point just
    # detached so the diagonal star tip never reads like a fifth arm.
    k = S(f, _LIFT, 7972.) * (1. - S(f, 7987., _SETTLE))
    if k < .001:
        return v.poly(pts, color, w, a)
    endx, endy = pts[-1]
    lengths = [0.]
    for (x, y), (tx, ty) in zip(pts, pts[1:]):
        lengths.append(lengths[-1] + hypot(tx - x, ty - y))
    if lengths[-1] <= .001:
        return v.poly(pts, color, w, a)
    left, right = [], []
    gain = 1.97 if color == key.P else 1.73
    for i, (x, y) in enumerate(pts):
        x0, y0 = pts[max(0, i - 1)]
        x1, y1 = pts[min(len(pts) - 1, i + 1)]
        u = lengths[i] / lengths[-1]
        width = 1. - k + k * (.014 + gain * (1. - (1. - u)**2))
        width *= S(hypot(endx - x, endy - y), r * 1.113 * k, r * 1.608 * k + 1.)
        d = .5 * w * width / max(.001, hypot(x1 - x0, y1 - y0))
        sx, sy = -(y1 - y0) * d, (x1 - x0) * d
        left.append((x + sx, y + sy))
        right.append((x - sx, y - sy))
    v.poly(left + right[::-1], color, 0., a, True)


class _Field:
    """Let the flying spark briefly outshine the stationary dot behind it."""
    def __init__(self, v, center):
        self.v, self.center, self.f = v, center, v.t * 60.
        self.scale, self.radius = _radius(self.f)

    def __getattr__(self, name):
        return getattr(self.v, name)

    def dot(self, x, y, r, c, a=1., sw=0):
        d = abs(self.center - complex(x, y)) - self.radius
        return self.v.dot(x, y, r, c, a * S(d, .5, 27.), sw)


class _Star(_Field):
    def __init__(self, v, center, in_jar=False):
        super().__init__(v, center)
        self.jar = in_jar
        self.reveal = not in_jar and self.f < 7989.84
        self.outer = 0.

    def _near(self, x, y):
        return abs(complex(x, y) - self.center) < .01

    def at(self, *args, **kw):
        if self.jar and len(args) == 5 and self._near(*args[:2]):
            x, y, sx, theta, sy = args
            return self.v.at(x, y, sx * self.scale, theta, sy * self.scale)
        return self.v.at(*args, **kw)

    def star(self, x, y, r, c, a=1., angle=0., thin=.95):
        if self._near(x, y):
            r *= self.scale
            if self.reveal and c == key.P:
                self.outer = r
            if self.reveal and c == key.C and self.outer:
                return _heart(self.v, x, y, self.outer, c, a, angle, self.f)
        return self.v.star(x, y, r, c, a, angle, thin)

    def dot(self, x, y, r, c, a=1., sw=0):
        if self._near(x, y):
            if self.reveal and self.outer:
                return
            r *= self.scale
        elif self.jar and self._near(x + 5., y - 19.):
            # This six-frame echo would hang off the larger lower point.
            return
        return self.v.dot(x, y, r, c, a, sw)

    def poly(self, pts, c, sw=0., a=1., close=False):
        if not self.jar and (len(pts), sw) in ((34, 2.96), (16, 2.15)):
            return _stroke(self.v, self.f, pts, c, sw, a, self.radius)
        return self.v.poly(pts, c, sw, a, close)


def install():
    flight, sky, emit, paint = key.flight, key.stars, well.exhale, key.paint
    if getattr(paint, '_lilt431', False):
        return

    @wraps(flight)
    def rise(t, mode=1):
        f = t * 60.
        if mode == 1 and _LIFT < f < _SETTLE:
            q = pi * (f - _LIFT) / (_SETTLE - _LIFT)
            t += 1.57 * sin(2. * q) * sin(q)**2 / 60.
        return flight(t, mode)

    @wraps(sky)
    def night(v, *args, **kw):
        if _BEGIN < v.t * 60. < 7969.:
            v = _Field(v, rise(v.t))
        return sky(v, *args, **kw)

    @wraps(emit)
    def release(v, q):
        if _BEGIN < q.t * 60. < _LIFT and q.push is not None:
            c = (rise(q.t) - complex(q.x, q.y)) / q.z
            v = _Star(v, c, True)
        return emit(v, q)

    @wraps(paint)
    def catch(v, t):
        if key.FREE <= t < _SETTLE / 60.:
            v = _Star(v, rise(t))
        return paint(v, t)

    catch._lilt431 = True
    key.flight, key.stars, well.exhale, key.paint = rise, night, release, catch
