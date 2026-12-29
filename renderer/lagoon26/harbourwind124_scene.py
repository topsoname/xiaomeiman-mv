"""V35 study 3. Follow the moving waterline as the port becomes the title.

Append after Packet55_04 and Packet55_05. The visible crest is still the
original clipped path. Only the two daylight washes and their own soft rim
are registered to it. The 21 white reflection marks keep their old motion.
"""
from copy import copy
from functools import lru_cache
from paper import S, sk
import throughtrain as light
import windward as port


@lru_cache(1)
def _rim():
    # The same two projected cubic arcs as the live water mask. Their x
    # coordinates do not change as the initially level horizon rolls up.
    return tuple(complex(p.x(), p.y()) for p in port.tide(1.).getPoints(7))


def _height(x, progress):
    pts = _rim()
    a, b, c, d = pts[:4] if x <= pts[3].real else pts[3:]
    f = -a + 3.*b - 3.*c + d
    g = 3.*a - 6.*b + 3.*c
    h = 3.*(b - a)
    t = (x - a.real) / (d.real - a.real)
    for _ in range(3):
        z = ((f*t + g)*t + h)*t + a
        t -= (z.real - x) / ((3.*f.real*t + 2.*g.real)*t + h.real)
    peak = (((f*t + g)*t + h)*t + a).imag
    return 470. + (peak - 470.) * progress


class _Bleed:
    """Extend just the existing sky or water rectangle, not the colour ramp."""

    def __init__(self, canvas, edge, sky):
        self.canvas, self.edge, self.sky = canvas, edge, sky

    def __getattr__(self, name):
        return getattr(self.canvas, name)

    def drawRect(self, rect, paint):
        if self.edge is not None and rect.left() < 0. and rect.right() > 1920.:
            t, b = rect.top(), rect.bottom()
            if self.sky:
                b = max(b, self.edge)
            else:
                t = min(t, self.edge)
            self.edge = None
            rect = sk.Rect.MakeLTRB(rect.left(), t, rect.right(), b)
        return self.canvas.drawRect(rect, paint)


def install():
    sky, water = light.sky, light.water
    if getattr(sky, '_harbourwind124', False):
        return

    def upper(v, x, y, r, h, k, window):
        if window or k < .002 or not 6.722 < v.t < 7.277:
            return sky(v, x, y, r, h, k, window)
        p = S(v.t, 6.722, 7.754)
        q = copy(v)
        # The crest ranges from y=902 to y=1014.69 at full extension.
        q.c = _Bleed(v.c, 472. + 545.*p, True)
        return sky(q, x, y, r, _height(x, p), k, window)

    def lower(v, x, h, k, u, window):
        if window or k < .002 or not 6.722 < v.t < 7.277:
            return water(v, x, h, k, u, window)
        p = S(v.t, 6.722, 7.754)
        edge = 470. + 426.*p
        q = copy(v)
        q.c = _Bleed(v.c, edge, False)

        def clip(left, top, width, height, *args):
            # Retire the old flat inset over four frames. The surrounding
            # tide path still clips all light at the true silhouette.
            top = min(top, edge + .56 * (1. - S(v.t, 6.722, 6.79)))
            return v.clip(left, top, width, height, *args)

        q.clip = clip
        return water(q, x, _height(x, p), k, u, window)

    upper._harbourwind124 = True
    light.sky, light.water = upper, lower
