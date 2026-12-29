"""A recessed, tapered thumb crease for the reaching hand in the night scene.

The thumb turns towards the lens. Its outside contour is still part of the
original five-finger union. Only the interior pen mark is foreshortened so
a sliver of the supporting ring and little fingers survives at screen size.
"""
from functools import wraps

import numpy as np

import handstar as hand
from paper import S, pm, shape, sk


_U = np.linspace(0., 1., 18, endpoint=False)
_T = _U[:, None]
_BEZ = np.hstack(((1. - _T) ** 3, 3. * (1. - _T) ** 2 * _T,
                  3. * (1. - _T) * _T ** 2, _T ** 3))


def _sample(points):
    points = np.asarray(points)
    spans = np.stack([points[j:j + 4] for j in range(0, len(points) - 1, 3)])
    q = np.vstack([(_BEZ @ spans).reshape(-1, 2), points[-1]])
    lengths = np.r_[0., np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]
    return q, lengths / lengths[-1]


def _turn(p):
    # Work in wrist coordinates. The upper edge rides the projected joint,
    # the pad rolls inwards rather than drifting across the last two digits.
    joint, tip = hand.project(p.bones.T)[2:]
    lift = .4 + .837 * (210.64 - tip[1])

    def pad(x, y, weight=1.):
        return tip + (x, y + weight * lift)

    path = [
        joint + (17.76, 5.679),
        joint + (10.21, 5.459), joint + (5.83, 4.337), pad(11.91, 6.10, .45),
        pad(6.916, 3.484, .692), pad(2.314, .558, .943), pad(2.628, -2.01),
        pad(2.919, -5.757), pad(6.26, -5.787, .955), pad(9.948, -4.715, .885),
        pad(13.258, -3.59, .762), joint + (.98, -8.28), joint + (7.3, -6.93),
        joint + (12.44, -5.85), joint + (19.44, -6.22), joint + (25.21, -5.41),
    ]
    pos, u = _sample(path)
    axes = np.array([hand.spin((1., 0.), p.c), hand.spin((0., 1.), p.c)])
    pos = (pos - hand.W) @ axes + p.wrist
    # Less weight towards the light. Let both ends die out in the palm.
    pressure = 1. + .0854 * np.exp(-((u - .31) / .172) ** 2)
    pressure -= .069 * np.exp(-((u - .75) / .14) ** 2)
    fade = np.minimum(1., np.minimum(u / .201, (1. - u) / .237))
    return pos, u, 1.145 * pressure * fade ** .781


def _enter(p, ops, u):
    # The arm is just becoming visible at the first cut. Follow the old ink
    # by arc length for six frames so only one seam ever crosses the palm.
    x, y = np.array(ops[3][:2]), np.array(ops[3][-2:])
    a = x + hand.spin((8., 1.), p.c)
    b, c, d = np.array(ops[8][-2:]), np.array(ops[9][:2]), np.array(ops[10][-2:]) - (5., .5)
    lead = [a, (a + 2. * x) / 3., (y + 2. * x) / 3., y]
    tail = [(b + 2. * c) / 3., (d + 2. * c) / 3., d]
    mid = np.asarray(ops[4:9]).reshape(-1, 2)
    pos, k = _sample([*lead, *mid, *tail])

    def taper(t):
        return t * (1.58 - .58 * t)

    widths = np.r_[1.65 * taper(_U), np.full(5 * len(_U), 1.74),
                   1.6 * taper(1. - _U), 0.]
    prev = np.column_stack([np.interp(u, k, q) for q in pos.T])
    return prev, np.interp(u, k, widths)


def _stroke(v, p, ops, f):
    pos, u, radii = _turn(p)
    if f < 8721.55:
        prev, widths = _enter(p, ops, u)
        weight = S(f, 8715.55, 8721.55)
        pos = prev + (pos - prev) * weight
        radii = widths + (radii - widths) * weight
    dx, dy = np.gradient(pos, axis=0).T
    edge = np.column_stack((dy, -dx)) * (radii / np.maximum(1.e-9, np.hypot(dx, dy)))[:, None]
    v.poly([*(pos + edge), *(pos - edge)[::-1]], 0xff1d3154, close=True)


class _Palm:
    """Pass through all of handstar's original paths except three thumb strokes."""

    def __init__(self, v, p, frame):
        self.v, self.p, self.frame = v, p, frame
        self.form = None
        self.remaining = 0

    def path(self, outline, color, sw=0, a=1):
        if color == hand.TONE:
            self.form = outline
        self.v.path(outline, color, sw, a)

    def curve(self, ops, color, sw=0, a=1):
        if self.remaining and color == hand.INK:
            # These paths add antialias coverage at the tips of two
            # negative spaces. Retain that coverage behind the opaque hand
            # so the light shader sees the same matte as before.
            ink = sk.Paint(pm(color, a, sw))
            ink.setBlendMode(sk.BlendMode.kDstOver)
            self.v.c.drawPath(shape(*ops), ink)
            self.remaining -= 1
            return
        self.v.curve(ops, color, sw, a)
        if color == hand.TONE and ops[-1] == ():
            with self.v.at():
                self.v.clipshape(self.form)
                _stroke(self.v, self.p, ops, self.frame)
            # The old thumb outline and its two tapered ends.
            self.remaining = 3


def install():
    draw = hand.linework
    if getattr(draw, '_starhand275', False):
        return

    @wraps(draw)
    def linework(v, p):
        frame = v.t * 60.
        if 8715.55 < frame < 8881.5:
            v = _Palm(v, p, frame)
        return draw(v, p)

    linework._starhand275 = True
    hand.linework = linework
