"""#342 E. A quiet answering curl on the day pier, f3465 through f3513.

Append after beachplay119_moor and handhold207_scene on Pledge72_03.
The day pose already paints three resting fingers, the kitten's moving
tail, then the near finger. Keep that order and the original palm shadow.
"""
from functools import wraps
from math import cos, radians, sin

import beachplay119_moor as play
from paper import S


def _turn(deg):
    r = radians(deg)
    return complex(cos(r), sin(r))


def _motion(n):
    # The dark tuft first pushes the finger up. As it emerges, the pad
    # follows it across the palm. The wrist and the knuckle base stay put.
    def lift(lag):
        return S(n-lag, 3464.5, 3471.) * (1. - S(n-lag, 3472., 3484.))

    def close(lag):
        return S(n-lag, 3473., 3488.) * (1. - S(n-lag, 3490., 3510.))

    # Offset the last joint and allow a small amount of foreshortening.
    a = -3.15*lift(0.) - 2.10*close(0.)
    b = -1.85*lift(1.4) + 19.4*close(1.7)
    c = -3.85*lift(2.3) + 25.7*close(3.8)
    return a, b, c, .052*close(0.), .063*close(1.8), close(1.8)


def _bend(layer, stroke, pose):
    # Shared joint centres on the authored 1024-wide line and fill.
    a, b, c, base_depth, tip_depth, press = pose
    base = 677. + 944.60j
    joint = .5*(complex(*stroke[2][4:]) + complex(*stroke[5][4:]))
    tip = .5*(complex(*stroke[3][4:]) + complex(*stroke[4][4:]))
    distal = joint + (.564 - .074j)*(tip-joint)
    bent = base + (joint-base)*_turn(a)*(1. - base_depth)
    reach = 1. - tip_depth
    contact = bent + reach*((distal-joint)*_turn(b) + (tip-distal)*_turn(c))

    # Carry the handles along the joint arcs. Root knots and the ends
    # winding into the heel of the hand stay exactly on the original cel.
    hinge = _turn(.56*b + .44*a)
    roll = _turn(c)
    def knuckle(pt):
        return bent + (pt-joint)*hinge

    arc = [[complex(x, y) for x, y in zip(group[::2], group[1::2])] for group in layer]
    back, top_in, top = arc[2]
    top_out, to_pad, end = arc[3]
    lead, trail, last = arc[4]
    from_pad, low_in, low = arc[5]
    low_out, heel, root = arc[6]

    # Keep a round pad as the last joint turns. The same tiny increase
    # in radius on both contours preserves the ink weight at contact.
    mid = .5*(last+end)
    radius = .5*(end-last)
    centre = contact + (mid-tip)*roll
    gain = 1. + .66*press/abs(radius)
    radial = radius*roll
    upper, lower = centre + radial*gain, centre - radial*gain
    rounder = 1.31*gain*(1j*radial)
    def edge(handle):
        return handle*roll*(1. - .53*press) + rounder*(.53*press)

    arc[2] = [back, knuckle(top + (1.-base_depth)*(top_in-top)), knuckle(top)]
    arc[3] = [knuckle(top + reach*(top_out-top)), upper - reach*edge(end-to_pad), upper]
    arc[4] = [upper + edge(lead-end), lower + edge(trail-last), lower]
    arc[5] = [lower - reach*edge(last-from_pad), knuckle(low + reach*(low_in-low)), knuckle(low)]
    arc[6] = [knuckle(low + (1.-base_depth)*(low_out-low)), heel, root]
    return [tuple(v for p in group for v in (p.real, p.imag)) for group in arc]


class _Finger:
    def __init__(self, view, n):
        self.view = view
        self.pose = _motion(n)
        self.stroke = None

    def curve(self, pts, colour, *args, **kwargs):
        if colour == play.cat.INK:
            self.stroke = pts
        if self.stroke is not None and colour in (play.cat.INK, play.cat.FUR):
            pts = _bend(pts, self.stroke, self.pose)
        return self.view.curve(pts, colour, *args, **kwargs)


def install():
    draw = play.little
    if getattr(draw, '_contact342', False):
        return

    @wraps(draw)
    def little(v, n):
        if 3464.5 < n < 3513.8:
            return draw(_Finger(v, n), n)
        return draw(v, n)

    little._contact342 = True
    play.little = little
