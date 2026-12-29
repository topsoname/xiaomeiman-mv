"""A gibbous phase between the row of moons and the final drawn crescent.

Give the two horns a place to emerge along the existing bright outline.
Only the one solid fill from wane() is intercepted. Keep the camera,
haze, archive drawing at either end and the area of every exposure.
"""
from functools import wraps
from math import sqrt, tan, pi

from paper import S, lerp
import prismdog as sky

START = 140.095
END = 140.731
K = 4. / 3. * tan(pi / 8.)


def _cross(a, b):
    return a.real * b.imag - a.imag * b.real


def _area(path):
    # Integral on the four original cubic segments, clockwise in screen space.
    result = 0.
    for i in range(0, 12, 3):
        a, b, c, d = path[i:i + 4]
        result += 6. * (_cross(a, b) + _cross(c, d))
        result += 3. * (_cross(a, c) + _cross(b, c) + _cross(b, d))
        result += _cross(a, d)
    return -.05 * result


def _outer(points, normal, offset):
    # Cut, don't scale, each bright limb. Both new poles are on the
    # original outline at the same distance from the moving axis.
    a, b, c, d = points
    lo, hi = 0., .75
    for _ in range(23):
        u = (lo + hi) * .5
        ab, bc, cd = lerp(a, b, u), lerp(b, c, u), lerp(c, d, u)
        left, right = lerp(ab, bc, u), lerp(bc, cd, u)
        pole = lerp(left, right, u)
        if (pole / normal).real < offset:
            lo = u
        else:
            hi = u
    return pole, right, cd, d


def _phase(t, old):
    original = .5 * (old[6] + old[0])
    span = .5 * (old[6] - old[0])
    normal = span * (-1j)
    offset = (original / normal).real * S(t, START, END)**.51
    bottom, a, b, edge = _outer(old[6:10], normal, offset)
    top, d, c, _ = _outer(old[9:13][::-1], normal, offset)

    # Project a half ellipse. Keep each tip tangent to the outline while
    # the moon is nearly full. Give the straight phase finite handles so
    # the emerging points can turn smoothly across the quarter.
    center = .5 * (top + bottom)
    axis = .5 * (bottom - top)
    lateral = axis * 1j
    align = 1. - S(t, 140.251, 140.481)
    ease = axis * (.26 * S(t, START, 140.307) * (1. - S(t, 140.517, 140.671)))

    # Restore the exact asymmetry of the drawn crescent at the handoff.
    return_ink = S(t, 140.435, END)
    drift = ((old[3] - original) / span).real * span
    reach = old[3] - original - drift

    def draw(u):
        peak = center + u * lateral + drift * return_ink

        def arm(point, tail, handle, step):
            end = point + step + u * lateral * K + (handle - reach * K) * return_ink
            if not align:
                return end
            tangent = (point - tail) / lateral
            smooth = point + lateral * tangent * (u * K / tangent.real)
            return lerp(end, smooth, align)

        return [top, arm(top, d, old[1] - old[0], ease),
                peak + lerp(-axis * K, old[2] - old[3], return_ink), peak,
                peak + lerp(axis * K, old[4] - old[3], return_ink),
                arm(bottom, a, old[5] - old[6], -ease), bottom,
                a, b, edge, c, d, top]

    # The area is quadratic in the single width u. Choose the small root
    # to preserve the original brightness, without an extra layer or fade.
    curves = [draw(u) for u in (0., 1., -1.)]
    middle, left, right = map(_area, curves)
    q = .5 * (left + right) - middle
    g = .5 * (left - right)
    target = _area(old) - middle
    width = 2. * target / (g + sqrt(g * g + 4. * q * target))
    return [lerp(x, y, width) for x, y in zip(*curves[:2])]


class _Moon:
    def __init__(self, paper):
        self.paper = paper

    def __getattr__(self, key):
        return getattr(self.paper, key)

    def curve(self, ops, color, *args, **kw):
        if (color == sky.P and len(ops) == 6 and ops[-1] == ()
                and len(ops[0]) == 2 and all(len(row) == 6 for row in ops[1:5])):
            old = [complex(*row[i:i+2]) for row in ops[:-1] for i in range(0, len(row), 2)]
            pts = _phase(self.paper.t, old)
            ops = [sky.xy(pts[0])] + [sky.stamp(*pts[i:i+3]) for i in (1, 4, 7, 10)] + [()]
        return self.paper.curve(ops, color, *args, **kw)


def install():
    before = sky.wane
    if getattr(before, '_shore28_limb', False):
        return

    @wraps(before)
    def waning(v, p):
        return before(_Moon(v) if START < v.t < END else v, p)

    waning._shore28_limb = True
    sky.wane = waning
