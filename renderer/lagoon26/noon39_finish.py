"""Match the hand-viewfinder camera through the last few frames of the zoom.

Install after the Glasswink01 stack. Keep the original mask footprint,
background circle, pose clock and eye/palm artwork. Let the inner part of
the feather become opaque before handing off to the unmasked portrait.
"""

from functools import wraps

import skia as sk
from paper import S


class _PortraitScale:
    """Change only the anchored transform that draws the girl."""

    def __init__(self, paper, x, y, scale):
        self.paper, self.anchor, self.scale = paper, (x, y), scale

    def __getattr__(self, name):
        return getattr(self.paper, name)

    def at(self, *args, **kwargs):
        if self.scale is not None and len(args) == 3 and args[:2] == self.anchor and not kwargs:
            return self.paper.at(*self.anchor, self.scale)
        return self.paper.at(*args, **kwargs)


def _scale(f, t, d):
    # Glasswink and the following pose use the same eye as pivot but end
    # their camera travel 18 ms apart. Join the two scale curves with
    # zero first and second derivatives on the interpolation weight.
    a = f.eased(t, d.zoomend - .17, 52.482, .46, .412)
    b = f.eased(t, d.zoomend - .17, 52.464, .46, .412)
    u = (t - 52.192) / (52.454 - 52.192)
    w = u*u*u*(10. + u*(6.*u - 15.))
    return 1. + d.glide*2.67*(1. - (a + (b-a)*w))


def install():
    import viewline as f
    if getattr(f, '_noon39_finish', False):
        return
    old, original = f.planes, f.brush

    @wraps(old)
    def planes(v, t, d, x, y, w):
        if 52.192 < t < 52.463:
            factor = _scale(f, t, d) if t < 52.454 else None
            v = _PortraitScale(v, x, y, factor)
        return old(v, t, d, x, y, w)

    @wraps(original)
    def brush(v, x, y, r, w, inward=False):
        if not isinstance(v, _PortraitScale) or inward or w < 300. or v.t <= 52.275:
            return original(v, x, y, r, w, inward)

        # Keep the footprint of the outer feather. The interior at 19/29 of
        # the distance to the original shoulder is 255 - 19 by interpolation.
        # It can close gently before the scarf tip fully enters the window.
        core = round(255. - 19.*(1. - S(v.t, 52.275, 52.440)))
        shoulder = round(226. + 29.*S(v.t, 52.339, 52.455))
        a, b = max(.02, r), max(.48, r+w)
        stops = [0., *[(a + k*(b-a))/b for k in (.198, .5, .802)], 1.]
        stops.insert(1, 19./29. * stops[1])
        colors = [(k << 24) | 0xffffff for k in (255, core, shoulder, 127, 29, 0)]
        paint = sk.Paint(AntiAlias=True, BlendMode=sk.BlendMode.kDstIn)
        paint.setShader(sk.GradientShader.MakeRadial((x, y), b, colors, stops))
        v.c.drawPaint(paint)

    f.planes, f.brush = planes, brush
    f._noon39_finish = True
