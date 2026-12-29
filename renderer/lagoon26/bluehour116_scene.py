"""Pass focus from the wall lettering to the open sky.

TideInk54_02, after glyphwake105_scene.  Only the exit of the single
skylight caption changes.  Its original page still draws all the glyphs.
"""
from functools import wraps

import portlight
from paper import Paper, S, sat, sk


class _Wall(Paper):
    def __init__(self, page, f):
        super().__init__(page.c, page.t, page.k)
        # The near leaf accelerates past the wall. Leave room for the
        # last bright downstroke without squeezing the face of the type.
        self.travel = -225. * sat((f - 8130.) / 22.) ** 2.685
        self.first = 1. - S(f, 8132.30, 8147.60)
        self.second = 1. - S(f, 8134., 8148.90)
        self.last = 1. - S(f, 8137.85, 8151.40)

    def sing(self, key, x, y, size, ink, style, gap, start, *args, **kw):
        # The small white lines yield before the two gold characters.
        level = self.first if start == 0 else self.second if start == 2 else self.last
        if level > .001:
            kw['a'] = level * kw.get('a', 1.)
            with self.at(self.travel * (.56 if start < 5 else 1.)):
                super().sing(key, x, y, size, ink, style, gap, start, *args, **kw)

    def star(self, x, y, r, ink, a, *args):
        # The glint beside the last word is on the same plane as the word.
        with self.at(self.travel):
            super().star(x, y, r, ink, a * self.first, *args)


def _lettering(v, f):
    if f >= 8151.4:
        return
    # Only soften the dissolving strokes. The hinges, wood and night
    # beyond them keep the depth of field of the existing lens.
    radius = 2.4 * S(f, 8137.7, 8151.)
    focus = None
    if radius > .17:
        focus = sk.Paint()
        focus.setImageFilter(sk.ImageFilters.Blur(radius, radius, sk.TileMode.kDecal))
    v.c.saveLayer(sk.Rect.MakeLTRB(5., 134., 702., 937.), focus)
    try:
        portlight.key.text(_Wall(v, f))
    finally:
        v.c.restore()


def install(enabled=True):
    old = portlight.enter
    if getattr(old, '_bluehour116', False):
        if not enabled:
            portlight.enter = old.__wrapped__
        return
    if not enabled:
        return

    @wraps(old)
    def enter(v, i=2):
        t = v.t
        f = 60. * t
        if not 8130. < f < 8154.:
            return old(v, i)
        portlight.outside(v, t)
        portlight.room(v, t, i)
        _lettering(v, f)

    enter._bluehour116 = True
    portlight.enter = enter
