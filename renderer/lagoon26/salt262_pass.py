"""Two planted hind prints rise into the two existing daylight thought dots.

Append to Outshine65_03 and Parchment01 only. All measurements are in the
original 1920 design plane and continuous 60 Hz frame coordinates.
"""
from functools import wraps
from math import cos, sin, tan, pi, radians

from paper import C, S, arrive, event, lerp, mix, polygon, sk
import hn_heat as shore
import sandthought as sea


# Locked contact points from marram36.stance(), indices 3 and 4.
# Preserve them over the stock boundary even after the walker is unloaded.
_TREAD = (886.9577184, 970.4777184)
_PAD = ((-7.9, -2.95), (-8.64, -5.41, -6.53, -7.11, -4.1, -6.42),
        (-2.5, -6.13, -.18, -5.58, .8, -3.6), (1.6, -1.93, .579, -1.07, .95, .22),
        (2.4, 4.5, -.21, 4.33, -2.9, 5.74), (-6.2, 7.45, -8.59, 5.11, -8., 2.95),
        (-9.46, 1.55, -9.27, -1.55, -7.9, -2.95))
_TOES = ((1.17, -7.16, 5.31, 3.77, 34.), (6.12, -2.93, 6.032, 4.54, 9.),
         (5.64, 2.43, 5.79, 4.33, -8.), (.64, 6.71, 4.86, 3.71, -35.))


def _circle():
    # The six cubic segments of the heel become the curved edge of the dot.
    k = 4. / 3. * tan(pi / 12.)

    def point(i, t=0.):
        a = radians(210. + 60. * i)
        return (10. * (cos(a) - t * sin(a)), 10. * (sin(a) + t * cos(a)))

    return [point(0)] + [point(j, k) + point(j + 1, -k) + point(j + 1) for j in range(6)]


_RIM = _circle()


def _position(f, h, n):
    start = 4713. + 3.12 * n
    side = 1. if n == 0 else -1.
    step = 3 + n

    # Keep the retreating beach's velocity through release, then lift with
    # the disc. The two feet cross the shoreline at slightly different times.
    d = min(6., max(.0, f - start - 1.))
    drift = min(f, start + 1.) + d * (1. - d / 12.)
    floor = 1027. + 348. * S(drift / 60., 78.601, 79.235)
    floor += .338 + side * 1.48 + .179 * sin(step * 3.117 + .275)

    # Destination, radius and bob exactly match sandthought.dots(v, 0, h).
    tx = h.z.real + h.x * (.357 + .19 * n)
    ty = h.z.imag + h.y * (1.058 + .132 * n) + 3. * sin(4.2 * f / 60. + .55 * n)
    x = lerp(_TREAD[n], tx, S(f, start + 4.48, 4750.8 + 2.83 * n))
    y = lerp(floor, ty, S(f, start + 5.18 - 2.8 * n, 4762.93 - .56 * n))
    if n:
        y += 8. * event(f, 4721., 29.)
    else:
        y += -15.5 * event(f, 4717., 25.) + 14. * event(f, 4730., 23.)

    turn = (5. + 5.7 * sin(4.12 * step)) * side
    turn -= (119. - 2.77 * side) * S(f, start + 1.2, start + 19.6)
    flat = S(f, start + 1.23, start + 16.18)
    close = S(f, 4741.41 - 1.21 * n, 4750.73 - 2.37 * n)
    radius = lerp(10.78, 29.86 - 2.83 * n, flat)
    radius = lerp(radius, 18.4 - 8.22 * n, S(f, 4739.66 - .73 * n, 4756.43 - 1.42 * n))
    ink = mix(0xffce873d, h.hue, S(f, start, start + 19.))
    alpha = .51 * S(f, start, start + 3.92) + .49 * S(f, start + 1.9, start + 11.)
    return x, y, radius, turn, side * lerp(.63, 1., flat), close, alpha, 1. + .137 * flat, ink


def _paint(v, pose, color):
    x, y, r, turn, scale, close, alpha, spread, _ = pose
    if alpha < .001:
        return
    if close >= 1.:
        v.dot(x, y, r, color, alpha)
        return
    with v.at(x, y, r / 10., turn, scale * r / 10.):
        curve = [tuple(lerp(a, b, close) for a, b in zip(row, arc))
                 for row, arc in zip(_PAD, _RIM)]
        v.curve([*curve, ()], color, .0, alpha)
        # The four toes close into the heel before the edge crosses the sun.
        if close < .88:
            reach = spread * (1. - .73 * close)
            for dx, dy, w, z, tilt in _TOES:
                with v.at(dx * reach, dy * reach, 1. - .46 * close, tilt):
                    v.oval(.0, .0, w, z, color, alpha)


def _sun(v, h):
    # Use the same moving ellipse and first waterline as hn_heat.shine.
    # Only the two moving shapes change ink where they cross this boundary.
    t = v.t
    q = S(t, 78.527, 79.284)
    x, y = lerp(960., h.z.real, q), lerp(911., h.z.imag, q)
    r = 932. * arrive(t - shore.noon.DAY, -.56, .88)
    w, k = lerp(r, h.x, q), lerp(r, h.y, q)
    disc = sk.Path()
    disc.addOval(sk.Rect.MakeLTRB(x - w, y - k, x + w, y + k))
    disc.transform(sk.Matrix.RotateDeg(h.angle * q, (x, y)))
    he = 795. + 348. * S(t, 78.601, 79.235)
    edge = polygon([(-32., -200.), (1966., -200.)] + [
        (u, shore.waterline(t - shore.noon.DAY, u, he, 14., 1052., 99.))
        for u in reversed(range(-32, 1961, 14))])
    return sk.Op(disc, edge, sk.PathOp.kIntersect_PathOp)


def install():
    previous = sea.dots
    if getattr(previous, '_salt262', False):
        return

    if getattr(shore, '_marram36', False):
        import marram36 as tracks
        original = tracks.mark

        @wraps(original)
        def mark(v, t, h, q, sun, pigment):
            f = t * 60.
            if not q.front and q.j in (3, 4) and 4713. < f < 4740.:
                start = 4713. + 3.12 * (q.j - 3)
                amount = 1. - S(f, start, start + 3.92)
                if amount < .001:
                    return
                if amount < 1.:
                    pigment = pigment.copy(relief=pigment.relief * amount,
                                           pigment=pigment.pigment * amount,
                                           grains=pigment.grains * amount)
            return original(v, t, h, q, sun, pigment)

        tracks.mark = mark

    @wraps(previous)
    def dots(v, j, h):
        f = v.t * 60.
        if j or not 4713. < f < 4768.:
            return previous(v, j, h)
        pair = [_position(f, h, n) for n in (0, 1)]
        for pose in pair:
            _paint(v, pose, pose[-1])
        if 4727. < f < 4758.:
            with v.at():
                v.clipshape(_sun(v, h))
                for pose in pair:
                    _paint(v, pose, C)

    dots._salt262 = True
    sea.dots = dots
