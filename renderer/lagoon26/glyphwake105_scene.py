"""Two small reversed Song horizontals on the night wall and at the pier.

Append after the window or pier recipe. The original letter spacing,
entrance, colour and opacity are evaluated by the existing singer.
"""
from copy import copy
from functools import lru_cache, wraps

from paper import glyph, sk
import soundings
import voyage
import windowkey


# Font, em, optical body thickness, centre line and height to the terminal.
# Units are the same 1920-design units as the two neighbouring characters.
_WALL = ('m700', 117, 6.08, 5.51, 12.38)
_PIER = ('m650', 90, 5.21, 5.17, 9.28)


@lru_cache(maxsize=2)
def _outline(grade):
    style, size, body, centre, tip = grade
    source, cx, _, _ = glyph('一', style)
    scale = size / 256.
    bounds = source.computeTightBounds()

    def point(p):
        # Both originals have a .032-em thin body. Preserve the x
        # coordinates and all handles. Fit the right terminal as one
        # continuous curve to keep the turn clean on a large display.
        x = (p.x() - cx) * scale
        d = bounds.bottom() - p.y()
        if x > .27 * size:
            rise = (body + tip) * d / bounds.height()
        else:
            rise = body * min(1., d / (.032 * 256.))
        return x, centre + .5 * body - rise

    path = sk.Path()
    for cmd, pts in source:
        if cmd == sk.Path.kMove_Verb:
            path.moveTo(*point(pts[0]))
        elif cmd == sk.Path.kLine_Verb:
            path.lineTo(*point(pts[1]))
        elif cmd == sk.Path.kQuad_Verb:
            path.quadTo(*point(pts[1]), *point(pts[2]))
        elif cmd == sk.Path.kCubic_Verb:
            path.cubicTo(*point(pts[1]), *point(pts[2]), *point(pts[3]))
        elif cmd == sk.Path.kClose_Verb:
            path.close()
    return path


def _paper(v, grade):
    lo, hi = (133.96, 135.92) if grade == _WALL else (165.08, 166.16)
    if not lo < v.t < hi:
        return v
    page = copy(v)

    def char(ch, x, y, sz, c, style='m900', a=1., *args, **kw):
        if ch == '一' and (style, sz) == grade[:2]:
            if a > .001:
                with v.at(x, y):
                    v.path(_outline(grade), c, 0., a)
            return
        return v.char(ch, x, y, sz, c, style, a, *args, **kw)

    page.char = char
    return page


def _bind(old, grade, method):
    if method:
        @wraps(old)
        def words(self, v):
            return old(self, _paper(v, grade))
    else:
        @wraps(old)
        def words(v):
            return old(_paper(v, grade))
    words._glyphwake105 = True
    return words


def install(enabled=True):
    # Two owners draw the pier line on either side of the camera move.
    # Patch their local lettering calls only. Leave Paper itself untouched.
    for owner, key, grade in ((windowkey, 'text', _WALL),
                              (voyage, 'answer', _PIER),
                              (soundings.Channel, 'words', _PIER)):
        old = getattr(owner, key)
        if getattr(old, '_glyphwake105', False):
            if not enabled:
                setattr(owner, key, old.__wrapped__)
        elif enabled:
            setattr(owner, key, _bind(old, grade, owner is soundings.Channel))
