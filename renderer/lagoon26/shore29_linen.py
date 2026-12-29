"""Eight fixed grips, four free cotton edges. Append after noon9_scene.
A shallow lift and the turn of each clip borrow the existing wind.
All printed coordinates, the lower panels and camera are untouched.
"""
from functools import wraps
from math import degrees, atan2, sqrt
import numpy as np

from paper import S, lerp, WH, op
import hn_linen as linen
import noon9_linen as light

CENTER = np.array([960., 540.])
EYE = np.array([960., 540., -2070.])


def _gate(t):
    return S(t, 75., 75.048) * (1. - S(t, 76.866, 76.987))


def _stitch(edge, shift, tangent):
    """Share the slack between the clips. The short ends curl inwards."""
    lengths = np.linalg.norm(np.diff(edge, axis=1), axis=-1)
    along = .5 * (tangent[:, 1:] + tangent[:, :-1])
    for _ in range(3):
        seg = np.diff(edge + shift, axis=1)
        sizes = np.linalg.norm(seg, axis=-1)
        missing = lengths - sizes
        missing[:, 2:10] -= missing[:, 2:10].mean(axis=1, keepdims=True)
        step = missing * sizes / np.sum(seg[..., :2] * along, axis=-1)
        u = np.cumsum(np.pad(step, ((0, 0), (1, 0))), axis=1)
        u[:, :10] -= u[:, 2, None].copy()
        u[:, 10:] -= u[:, 10, None].copy()
        shift[..., :2] += u[..., None] * tangent
    return shift


def _turn(world, result):
    """Spend the spare height in a short roll towards the far side.
    The plane of the arc contains the camera ray. This preserves the
    smooth contour when a gust sends the visible edge past the sun.
    """
    pieces = np.linalg.norm(np.diff(world[:, :5], axis=1), axis=-1, keepdims=True)
    length = pieces.sum(axis=1)
    at = np.cumsum(pieces, axis=1)[:, :-1] / length[:, None]
    start, stop = result[:, 0], result[:, 4]
    chord = np.linalg.norm(stop - start, axis=-1, keepdims=True)
    axis = (stop - start) / chord
    mid = .5 * (start + stop)
    ray = mid - EYE
    back = ray - axis * np.sum(axis * ray, axis=-1, keepdims=True)
    back /= np.linalg.norm(back, axis=-1, keepdims=True)

    # sin(half_angle)/half_angle = chord / original length.
    ratio = (chord / length).clip(.35, .9999999)
    angle = np.sqrt(6. * (1. - ratio))
    for _ in range(3):
        angle -= (np.sin(angle) - ratio * angle) / (np.cos(angle) - ratio)
    radius = (length / (2. * angle))[:, None]
    phi = (2. * at - 1.) * angle[:, None]
    rise = radius * (np.cos(phi) - np.cos(angle[:, None]))
    arc = mid[:, None] + axis[:, None] * radius * np.sin(phi) + back[:, None] * rise
    # Fade the roll at each grip. No changes directly beneath the pin.
    k = (np.linalg.norm(start - world[:, 0], axis=-1, keepdims=True) / 6.).clip(0., 1.)
    result[:, 1:4] += (k * k * (3. - 2. * k))[:, None] * (arc - result[:, 1:4])


def _release(nodes, world, amount):
    tangent = np.gradient(world[:, 0, :, :2], axis=1)
    tangent /= np.linalg.norm(tangent, axis=-1, keepdims=True)
    down = np.stack([-tangent[..., 1], tangent[..., 0]], axis=-1)
    wind = np.tanh((nodes[:, 4, :, 0] - nodes[:, 0, :, 0]) / 33.)
    away = np.tanh((world[:, 4, :, 2] - world[:, 0, :, 2] - 24.) / 19.)
    # The original grid has thirteen columns. Pins 2 and 10 cannot slide.
    side = np.linspace(-1.5, 1.5, nodes.shape[2])[None, :]
    span = np.maximum(0., 1. - side**2)
    flap = (np.abs(side) - 1.).clip(0.) * 2.
    drape = 10.8 * span * (1. - .771 * (.41 * away + .29 * side * wind))
    corners = 15.6 * flap**1.38 * (1. - .771 * (.26 * away - .41 * np.sign(side) * wind))
    shift = np.empty_like(world[:, 0])
    shift[..., :2] = (amount * (drape + corners))[..., None] * down
    shift[..., 2] = 4.1 * (.55 + .65 * away) * amount * (span + flap)
    shift = _stitch(world[:, 0], shift, tangent)
    result = world.copy()
    falloff = np.array([1., .834, .392, .118])
    result[:, :4] += falloff[None, :, None, None] * shift[:, None]
    _turn(world, result)
    out = nodes.copy()
    out[:, :4] = (result[:, :4, :, :2] - CENTER) * 2070. / (2070. + result[:, :4, :, 2, None]) + CENTER
    return out, result


def _rope_u(x):
    return (sqrt(1922.**2 + 4. * 226. * (x + 100.)) - 1922.) / 452.


def _transmit(v, n, s, r, k):
    """Sun through a folded seam. A narrower strip turns into the light."""
    def strip(row):
        low = linen.row(n, row)
        corner = np.stack([n[0, -1], low[-1]])
        return linen.cloth.contour([n[0, 0], n[0], corner, low[::-1]], True)
    v.c.drawPath(strip(.526), light.radial(s, r, [-22., 44., 104.], [
        op(0xffde5d1a, .049 * k), op(0xffed7228, .049 * k),
        op(0xfff08445, .03479 * k), op(0xff7bafd0, .0)]))
    w = .613 * k
    v.c.drawPath(strip(.134), light.radial(s, r, [-87., -24., 19., 75., 126.], [
        op(WH, w), op(WH, w), op(WH, .75 * w), op(WH, .31 * w), op(WH, .09 * w), op(WH, .0)]))


def install():
    gust, peg = linen.gust, linen.peg_frame
    roll, seam = light.rolled, linen.seam
    if getattr(gust, '_shore29_linen', False):
        return

    @wraps(gust)
    def breeze(t):
        n, world = gust(t)
        k = _gate(t)
        return _release(n, world, k) if k else (n, world)

    @wraps(peg)
    def grip(n, i, s, r):
        z, a, heat = peg(n, i, s, r)
        # Use the tangent of the actual rope, independent of the new
        # termination angle on the overhang. Contact shadow shares this.
        u = _rope_u(n[0, 6, 0])
        separation = n[0, 6, 1] - (120. + 774. * u - 816. * u**2)
        if separation <= .02:
            return z, a, heat
        u = _rope_u(z.real)
        tangent = degrees(atan2(774. - 1632. * u, 1922. + 452. * u))
        dx, dy = .68 * n[3, i] + .32 * n[6, i] - n[0, i]
        turn = tangent + (4.5 if i == 2 else -4.5) - .231 * degrees(atan2(dx, dy))
        return z, lerp(a, turn, S(separation, .02, 5.5)), heat

    @wraps(roll)
    def thickness(v, n, xyz, s, r, k):
        roll(v, n, xyz, s, r, k)
        if _gate(v.t):
            _transmit(v, n, s, r, k * _gate(v.t))

    @wraps(seam)
    def stitch(v, n, j, w, c, a):
        if j != .528 or not _gate(v.t):
            return seam(v, n, j, w, c, a)
        line = linen.row(n, j)
        path = linen.cloth.contour([line[0], line])
        s, r = light.sun(v.t)
        v.c.drawPath(path, light.radial(s, r, [-67., -18., 18., 117.], [
            op(0xffd86324, .315), op(0xffe67e22, .388), op(0xffed9541, .373),
            op(0xffd4b280, .335), op(c, a)], w))

    breeze._shore29_linen = True
    linen.gust, linen.peg_frame = breeze, grip
    light.rolled, linen.seam = thickness, stitch
