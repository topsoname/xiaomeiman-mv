"""Let the existing dawn aureole continue out of frame on the upward tilt."""
from functools import wraps
import skia as sk
import sunroad


class _Canvas:
    """Keep the old brush, CTM, clip, blending and lower edge exactly."""
    def __init__(self, c, limit):
        self._c = c
        self._limit = limit

    def __getattr__(self, key):
        return getattr(self._c, key)

    def drawRect(self, box, paint):
        if box.left() == -1024. and box.top() == -12. and box.width() == 4085.:
            box = sk.Rect.MakeLTRB(box.left(), self._limit, box.right(), box.bottom())
        self._c.drawRect(box, paint)


class _Air:
    def __init__(self, v, q):
        self._v = v
        # Full support of the original radial brush, plus one soft-edge pixel.
        self.c = _Canvas(v.c, min(-12., q.sy-2.64*q.r-1.))

    def __getattr__(self, key):
        return getattr(self._v, key)


def install():
    old = sunroad.air
    if getattr(old, '_shore67', False):
        return

    @wraps(old)
    def air(v, q):
        if 1365. < 60.*q.t < 1430.:
            v = _Air(v, q)
        return old(v, q)

    air._shore67 = True
    sunroad.air = air
