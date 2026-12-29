"""Pass the existing five strokes from the moving tip to the printed page.

Place last on Inkwell01, BroadJump63_01 and BroadJump63_02. Only the
unrolling line layer is intercepted. All foreground art and the waterline
stay with their original painters and timing.
"""
from functools import wraps
from math import cos, radians, sin

import numpy as np
import pickup
import score6_scene as stage
from paper import S, lerp, op, pm, polygon, sk


class _Rules:
    """Read the host's curves, opacity and inks before the page is exposed."""

    def __init__(self):
        self.rows = []

    def poly(self, points, color, width=0., opacity=1.):
        # The narrow waterline is supplied by wake.lip, as in stage.open_sheet.
        if width in (4., 8.):
            self.rows.append((np.asarray(points), color, width, opacity))


def _reserve(canvas, tip):
    # Keep the small counter clear as the tip passes across the lines.
    # This clips the background only, in the tip's rotating local axes.
    a = radians(tip.rise)
    c, s = tip.scale*cos(a), tip.scale*sin(a)
    rim = ((26., -51.), (54., -48.), (52., -10.1), (35., -11.8), (25., -13.))
    blank = polygon([(tip.x+c*x-s*y, tip.y+s*x+c*y) for x, y in rim])
    blank.close()
    canvas.clipPath(blank, sk.ClipOp.kDifference, True)


def _stroke(v, points, color, width, opacity, left, ease, end, taper):
    if end <= left or opacity < .0018:
        return
    # Ease lengths are in page units so opening a longer path never
    # stretches a fine tip into an oversized blur.
    span = end - left
    a = min(ease / span, .48)
    b = min(taper / span, .48)
    levels = (0., .26, .923, 1., 1., .42, 0.)
    locations = [0., .35*a, .82*a, a, 1.-b, 1.-.5*b, 1.]
    paint = sk.Paint(pm(color, 1., width))
    paint.setShader(sk.GradientShader.MakeLinear(
        [(left, 0.), (end, 0.)], [op(color, opacity*k) for k in levels], locations))
    v.c.drawPath(polygon(points), paint)


def _lay(v, m, tip, rows):
    t = m.t * 60.
    # Match the host's final sampling grid even while the edge travels.
    x = np.arange(-7., 1944., 12.)
    xb, center = rows[2][0].T
    drawn = np.interp(x, xb, center)
    gap = np.interp(x, xb, .5*(rows[4][0][:, 1] - center))
    ahead = x - tip.x
    rest = np.array([m.center(z) for z in x])
    spacing = pickup.SPACE
    # Keep the moving bend close to the tip. Distant ink already rests
    # on the next page so the five thin strokes don't sweep it twice.
    hand = S(t, 6075.22, 6080.91)
    spread = S(t, 6088.5, 6098.14)
    release = S(t, 6090.35, 6098.45)
    pull = (tip.y - m.center(tip.x) - 1.42*spacing*spread) * (1. - release)
    length = np.where(ahead < 0., 248., 321.)
    arc = rest + np.exp(-(ahead/length)**2) * pull
    u = np.clip(abs(ahead) / np.where(ahead < 0., 264., 320.), 0., 1.)
    open_out = u*u*(3.-2.*u) * S(t, 6074.46, 6089.82)
    space = spacing * (spread + (1.-spread)*open_out)
    y = drawn + (arc-drawn)*hand
    half = gap + (space-gap)*hand
    end = xb[-1] + 68.*S(t, 6083.4, 6086.05)
    taper = lerp(109., 12., S(t, 6082.9, 6085.65))

    # One leading red stroke, then each darker line follows it from
    # beneath the drawing. There is no common vertical cut on the left.
    for i, (_, color, width, opacity) in enumerate(rows):
        lag = 4 - i
        flow = S(t, 6090.73 + .56*lag, 6098.17 + .39*lag)
        nose = -11. if i == 4 else tip.scale*(38. + 4.7*(3-i))
        left = lerp(tip.x + nose, -172., flow)
        ease = lerp(16. if i == 4 else 63., 157., flow)
        points = list(zip(x, y + (i-2)*half))
        clear = t > (6098.7 if i == 4 else 6087.9)
        if clear:
            v.c.save()
        try:
            if clear:
                _reserve(v.c, tip)
            _stroke(v, points, color, width, opacity, left, ease, end, taper)
        finally:
            if clear:
                v.c.restore()


def install():
    original = pickup.unspool
    if getattr(original, '_silkline306', False):
        return

    @wraps(original)
    def unroll(v, m, tip):
        if not (6075.15 < 60.*m.t < 6101.34 and isinstance(m, stage.Stage)):
            return original(v, m, tip)
        rules = _Rules()
        stage.unroll(rules, m, tip)
        if len(rules.rows) != 5:
            return original(v, m, tip)
        _lay(v, m, tip, rules.rows)
        stage.wake.lip(v, m)

    unroll._silkline306 = True
    pickup.unspool = unroll
