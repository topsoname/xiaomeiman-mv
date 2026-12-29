"""Saltglass01. Hand the final wink to the sun inside the finger frame.
The open eye is just above the left edge of the disk. Let the lower
right pick up colour first, preserving the ink on the opposite side.
"""
from math import hypot
import numpy as np
from paper import R, S, lerp, op, sk
import throughhands as aperture


def _ease(t):
    x = np.clip(t, 0., 1.)
    return x*x*(3.-2.*x)


def _fade(v, t):
    # Recover the exact matte in throughhands.iris at the current shutter sample.
    s = aperture.roll(t)
    r = max(.01, s + 263.)
    u = np.linspace(0., 1., 25)

    def radial(xy, radius, a):
        alpha = [round(c*255) << 24 | 0xffffff for c in a]
        return sk.GradientShader.MakeRadial(xy, radius, alpha, u.tolist())

    base = radial((946., 414.), r, 1. - _ease((u*r - s + 263.)/526.))
    # Keep both the pupil and the eyelid. The cel itself never retimes.
    lift = .467 * S(t, 54.692, 54.773) * (1. - S(t, 54.762, 54.85))
    eye = radial((908., 401.), 120., lift*(1. - _ease((u-.14)/.86)))
    blend = sk.Shaders.Blend
    matte = blend(sk.BlendMode.kSrcOver, base, eye)

    # Clear the smile before it can print on the disk. Retain the original
    # fade at the hands and outside the aperture of the incoming sun.
    hold = 1. - _ease((u-.23)/.72)
    weight = [1. - S(t, lerp(54.752, 54.815, a), lerp(54.814, 54.871, a)) for a in hold]
    clear = radial((886., 396.), 137., weight)
    outer = radial((946., 445.), 128., _ease((u-.76)/.24))
    clear = blend(sk.BlendMode.kSrcOver, clear, outer)
    paint = sk.Paint(AntiAlias=True, BlendMode=sk.BlendMode.kDstIn)
    paint.setShader(blend(sk.BlendMode.kDstIn, matte, clear))
    v.c.drawPaint(paint)


class _Sun:
    """Change only the ink on the existing sun. Its geometry and water stay put."""
    def __init__(self, paper):
        self.paper = paper

    def __getattr__(self, name):
        return getattr(self.paper, name)

    def dot(self, x, y, r, c, a=1., *args, **kwargs):
        if args or kwargs or c != R or not (944.<x<946. and 460.<y<464. and 102.<r<104.):
            return self.paper.dot(x, y, r, c, a, *args, **kwargs)
        t = self.paper.t
        q = 1. - S(t, 54.813, 54.969)
        # The normal points to the original eye glint in screen space.
        unit = r / hypot(74., 56.)
        dx, dy = unit*74., unit*56.
        u = np.linspace(0., 1., 21)
        a1 = [lerp(a, S(t, 54.714 + .15*b, 54.893 + .11*b), q) for b in u-.5]
        paint = sk.Paint(AntiAlias=True)
        paint.setShader(sk.GradientShader.MakeLinear(
            [(x+dx, y+dy), (x-dx, y-dy)], [op(R, value) for value in a1], u.tolist()))
        self.paper.c.drawCircle(x, y, r, paint)


def install():
    iris0, coast0 = aperture.iris, aperture.coast
    if getattr(iris0, '_shore33', False):
        return

    def iris(v, t, hands=False):
        if hands or not 54.692 < t < 54.89:
            return iris0(v, t, hands)
        return _fade(v, t)

    def coast(v, t, *args, **kw):
        if 54.65 < t < 54.969:
            v = _Sun(v)
        return coast0(v, t, *args, **kw)

    iris._shore33 = True
    aperture.iris, aperture.coast = iris, coast
