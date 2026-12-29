"""The view through her fingers, just after the second wink.

Install after DaySight01 (including shore33_look).  The actress, camera,
hands, type, glints and harbour use the original clock.  Only exposure
changes.  All coordinates refer to the existing 1920-unit artwork.
"""
from functools import wraps
from types import SimpleNamespace

import numpy as np

from paper import R, S, WH, lerp, sk
import summer
import throughhands as view
from shore33_look import _Sun


def _window(t, a, b, c, d):
    return S(t, a, b) * (1. - S(t, c, d))


def _fold(t):
    # Start at the fluttering hem. Ease off above the elbow so her gaze
    # lingers while the near wrists come into focus.
    return (t + .081 * _window(t, 54.384, 54.539, 54.735, 54.964)
              + .020 * _window(t, 54.424, 54.555, 54.557, 54.700))


def _radial(x, y, r, edge, inside):
    hi = r + edge
    if hi < .05:
        return sk.Shaders.Color(0x00ffffff if inside else WH)
    lo = r - edge
    positions = np.linspace(max(0., lo), hi, 17)
    a = [S(step, lo, hi) for step in positions]
    if inside:
        a = [1. - c for c in a]
    return sk.GradientShader.MakeRadial(
        (x, y), hi, [round(255*c) << 24 | 0xffffff for c in a],
        (positions/hi).tolist())


def _light(t):
    p = _fold(t)
    z = S(p, 54.684, 54.812)
    edge = _radial(lerp(948., 911., z), lerp(479., 434., z),
                   view.roll(p-.002)+35., 191., False)
    combine = sk.Shaders.Blend
    # Avoid a straight horizon across the smile. The last point to clear
    # is on the eye side of the disc, ahead of the existing sea glint.
    if t < 54.741:
        a = 1. - S(t, 54.681, 54.741)
        cheek = combine(sk.BlendMode.kDstIn, _radial(951., 477., 81., 119., True),
                        sk.Shaders.Color(round(255*a) << 24 | 0xffffff))
        edge = combine(sk.BlendMode.kDstOut, edge, cheek)
    # Let the water reach the thumb while the top of the opening still
    # reads as warm paper against the blue surround.
    h = lerp(950., -472., S(t, 54.595, 54.968))
    lift = sk.GradientShader.MakeLinear(
        [(0., h-466.), (0., h+466.)],
        [0x7affffff, 0xbfffffff, 0xeaffffff, 0xffffffff], [0., .38, .675, 1.])
    return combine(sk.BlendMode.kDstIn, edge, lift)


class _Red:
    """Use the existing glint-to-sun ink. Keep its timing local to this one dot."""
    def __init__(self, paper, tint):
        self.paper, self.tint = paper, tint

    def __getattr__(self, name):
        return getattr(self.paper, name)

    def dot(self, x, y, r, c, a=1., *args, **kwargs):
        if not args and not kwargs and c == R and 944. < x < 946. and 460. < y < 464. and 102. < r < 104.:
            ink = _Sun(SimpleNamespace(c=self.paper.c, t=self.tint))
            return ink.dot(x, y, r, c, S(self.tint, 54.771, 54.977))
        return self.paper.dot(x, y, r, c, a, *args, **kwargs)


def install():
    iris0, coast0 = view.iris, view.coast
    if getattr(iris0, '_shore50', False):
        return

    @wraps(iris0)
    def iris(v, t, hands=False):
        p = _fold(t) if 54.384 < t < 54.964 else t
        result = iris0(v, p, hands)
        # The original portrait and new hands already reside in separate
        # layers. Lift the last of the face two frames before the sun can
        # show through the eye. The fingers must keep their own exposure.
        if not hands and 54.646 < t < 54.92:
            a = round(255*(1.-S(t, 54.646, 54.718)))
            v.c.drawPaint(sk.Paint(Color=(a << 24) | 0xffffff, BlendMode=sk.BlendMode.kDstIn))
        return result

    @wraps(coast0)
    def coast(v, t, u, p, x, y, r, rim, pan):
        if not 54.494 < t < 54.998:
            return coast0(v, t, u, p, x, y, r, rim, pan)
        level = round(255*S(t, 54.494, 54.870))
        if not level:
            return
        tint = (t + .113 * _window(t, 54.490, 54.702, 54.749, 54.965)
                  - .032 * _window(t, 54.629, 54.697, 54.727, 54.794))
        v.c.saveLayerAlpha(None, level)
        try:
            summer.vista(_Red(v, tint), u, p, x, y, r, rim, pan)
            matte = sk.Paint(AntiAlias=True, BlendMode=sk.BlendMode.kDstIn)
            matte.setShader(_light(t))
            v.c.drawPaint(matte)
        finally:
            v.c.restore()

    iris._shore50 = True
    view.iris, view.coast = iris, coast
