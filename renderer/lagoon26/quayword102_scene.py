"""An optical cut of the one horizontal stroke between the two looks.

Append to SparkLook01 and FingerView01. Both shots share the same type
performance. The existing singer supplies opacity, colour and timing.
"""
from copy import copy
from functools import lru_cache, wraps

import b_street
import finderpose
from coastline import drift
from paper import S, glyph, sk


@lru_cache(maxsize=16)
def _ink(lift):
    # Use the original Song outline. Keep the width, slanted entry,
    # terminal and quadratic handles. Thicken only the hairline where
    # mobile resampling leaves its ink divided between two display rows.
    source, cx, _, _ = glyph('一', 'm900')
    scale = 133. / 256.
    bounds = source.computeTightBounds()
    stem = 4.256
    peak = bounds.height() * scale - stem

    def point(p):
        rise = (bounds.bottom() - p.y()) * scale
        shaft = min(1., max(0., rise / stem))
        head = max(0., rise - stem) / peak
        x = (p.x() - cx) * scale
        y = 4.75 + 7.24 * (.5 - shaft) - 15.31 * lift * head
        if x > 36.:
            # Move the outer contour as a unit. Otherwise the grading
            # of the thin shaft rounds off the Song terminal at UHD.
            y = 4.75 + 7.24 * .5 - (7.24 + 15.31 * lift) * rise / (peak + stem)
        return x, y

    path = sk.Path()
    for verb, pts in source:
        if verb == sk.Path.kMove_Verb:
            path.moveTo(*point(pts[0]))
        elif verb == sk.Path.kLine_Verb:
            path.lineTo(*point(pts[1]))
        elif verb == sk.Path.kQuad_Verb:
            path.quadTo(*point(pts[1]), *point(pts[2]))
        elif verb == sk.Path.kCubic_Verb:
            path.cubicTo(*point(pts[1]), *point(pts[2]), *point(pts[3]))
        elif verb == sk.Path.kClose_Verb:
            path.close()
    return path


def _write(v, color, a):
    # Same phase as finderpose.second. Start the stroke at the side
    # nearest her fingers. The original full-size position is unchanged
    # horizontally when the second gesture lands.
    phase = drift((v.t - 53.702) / .258, .28, .426)
    width = .52 + .48 * phase
    origin = -(1. / width - 1.) * 63.24 * .78
    lift = 1. - .32 * (1. - S(phase, .311, .997))
    with v.at(origin, 0.):
        v.path(_ink(lift), color, 0., a)


@lru_cache(maxsize=2)
def _bind(old):
    @wraps(old)
    def second(v, a=1.):
        if not 53.698 < v.t < 54.964:
            return old(v, a)
        local = copy(v)

        def char(ch, x, y, sz, c, style='m900', a=1., *args, **kw):
            if ch == '一' and sz == 133 and style == 'm900':
                return _write(v, c, a)
            return v.char(ch, x, y, sz, c, style, a, *args, **kw)

        local.char = char
        return old(local, a)

    second._quayword102 = True
    return second


def install(enabled=True):
    # The full figure calls the imported name. The aperture uses the
    # module reference. Do not intercept the general typography engine.
    for owner in (b_street, finderpose):
        previous = owner.second
        if getattr(previous, '_quayword102', False):
            if not enabled:
                owner.second = previous.__wrapped__
        elif enabled:
            owner.second = _bind(previous)
