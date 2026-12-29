"""Optical sizing of the three small glyphs on the day sun only.
Append after the active Footwork64_10, _11, _12 stacks. No shared path is edited.
"""
from copy import copy
from functools import lru_cache, wraps
import paper as p
import sunthrough
import sandthought


_ROW = p.Q['warm'][0][:3]
_SHAPES = ((105, 76), (122, 78), (137, 95))
# Additional full stroke width in the 1080 layout at this row's 108 px em.
_INK = (1.94, 2.22, 1.68)


@lru_cache(maxsize=3)
def _glyph(i):
    src, cx, cy, _ = p.glyph(_ROW[i], 'm700')
    if src is None:
        return None
    verbs = src.getVerbs()
    if (src.countPoints(), len(verbs)) != _SHAPES[i]:
        return None
    points = src.getPoints(src.countPoints())
    dy = [0.] * len(points)
    if i == 0:
        # Keep the narrow shoulder half strength. Preserve both verticals.
        dy[67:71] = [-.50, -.50, .50, .50]
        for j in (71, 75):
            dy[j:j+4] = [-1., -1., 1., 1.]
        dy[79:85] = [-1., -.42, -1., -1., -.32, -.10]
        dy[97:99] = [1., 1.]
    elif i == 1:
        # Taper the gain through the original triangular terminal.
        dy[19:33] = [-1., -1., -.24, -.24, -.22, -.20, -.21,
                     -.12, -.04, .13, .47, .84, 1., 1.]
    else:
        # Keep clear air inside the two small counters and beside the hook.
        dy[8:14] = [-1., -.39, -1., -1., 1., 1.]
        dy[30:33] = [-1., -.41, -.05]
        dy[73:77] = [-1., -1., -.45, -.10]
        dy[89] = -1.
        for j in (109, 129, 133):
            dy[j:j+4] = [-1., 1., 1., -1.]
    gain = .5 * _INK[i] * 256. / 108.
    path = p.sk.Path()
    path.setFillType(src.getFillType())
    commands = ((path.moveTo, 1), (path.lineTo, 1), (path.quadTo, 2),
                (None, 0), (path.cubicTo, 3), (path.close, 0))
    start = 0
    for v in verbs:
        command, count = commands[int(v)]
        if command is None or start + count > len(points):
            return None
        xy = []
        for j in range(start, start + count):
            xy.extend((points[j].x(), points[j].y() + dy[j] * gain))
        command(*xy)
        start += count
    return (path, cx, cy) if start == len(points) else None


def _lettering(v):
    # Both takes use Paper.sing for the animated row. Keep its timing,
    # transforms and fade, and restrict the substitution to that exact call.
    take = copy(v)
    row = copy(v)

    def char(ch, x, y, sz, c, style='m900', a=1, r=0, sw=0, sx=1, sy=1, slant=0):
        art = _glyph(_ROW.index(ch)) if ch in _ROW and style == 'm700' else None
        if art is None or sw or slant:
            return v.char(ch, x, y, sz, c, style, a, r, sw, sx, sy, slant)
        if a <= .001 or sz < 1:
            return
        path, cx, cy = art
        with v.at(x, y, sz * sx / 256., r, sz * sy / 256.):
            v.c.translate(-cx, -cy)
            v.path(path, c, 0, a)

    def sing(key, *args, **kwargs):
        if key == 'warm' and args[:8] == (960., 340., 108., p.C, 'm700', 1.21, 0, 3):
            return row.sing(key, *args, **kwargs)
        return v.sing(key, *args, **kwargs)

    row.char = char
    take.sing = sing
    return take


def _attach(module, name):
    prior = getattr(module, name)
    if getattr(prior, '_daylight145', False):
        return

    @wraps(prior)
    def exposed(v, *args, **kwargs):
        if 4604.28 < v.t * 60. < 4740.18:
            v = _lettering(v)
        return prior(v, *args, **kwargs)

    exposed._daylight145 = True
    setattr(module, name, exposed)


def install():
    _attach(sunthrough, 'printwarm')
    _attach(sandthought, 'sunshine')
