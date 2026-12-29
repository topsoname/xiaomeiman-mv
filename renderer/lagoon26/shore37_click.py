"""A second, more distant press. Install after Porcelain01.

The two existing strokes start just beyond the index pad and point to the
same side as the opening portrait. The short stroke crosses a light strand,
so both strokes carry the thin blue keyline from the opening press.
"""
import fable26 as rig
import thimble26
from indicate import xy
from paper import N, P, S, pt

# Local offsets from the moving shutter, directions, travel and thickness.
_RAYS = ((9.42, -37.4, -82.8, 42.6, 9.35),
         (14.69, -22.06, -23., 25.9, 8.37))

def _click(v, q, t):
    thimble26.old_detail(v, q, t)
    if not 70.274 < v.t < 70.493:
        return
    cap = rig.box.Plate(q.box, 409.)
    cx, cy = xy(cap(538.24, rig.digit.CAP + q.drop))
    for j, (x, y, angle, length, width) in enumerate(_RAYS):
        # Hold the high contrast interval over the detent (~70.364)
        # before the lens flare overtakes it. Release the shafts first.
        u = v.t - .009 * j
        head = S(u, 70.274, 70.359)
        tail = S(u, 70.390, 70.483)
        alpha = S(u, 70.274, 70.314) * (1. - S(u, 70.413, 70.477))
        if head - tail < .002 or alpha < .002:
            continue
        a, b = pt(cx + x, cy + y, 3.7 * head + length * tail, angle)
        c, d = pt(a, b, length * (head - tail), angle)
        w = width * (1. - .191 * tail)
        v.line(a, b, c, d, N, w + 3.32, alpha)
        v.line(a, b, c, d, P, w, alpha)

def install():
    if rig.faceplate is thimble26.detent:
        rig.faceplate = _click
