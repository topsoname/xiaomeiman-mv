"""Plumeria01, after noon36_turn + noon36_seam.

Carry the crown's wind arc and the parting above the flower onto the
incoming cel. The two painted holds and the pin itself stay untouched.
"""
from functools import wraps

import numpy as np
import skia as sk
from paper import S, lerp
import sunblink as sb


# Number of points and local displacements on the outgoing live curves.
# The clip, head transform, colour and exposure are all still the original.
OFFSETS = {
    'M322 220': (17, {0: (-1., -20.), 1: (-2.67, -46.79), 2: (44.49, 5.75)}),
    'M130 511': (86, {1: (-23.85, -6.64), 2: (22., 23.84), 3: (-5., 0.),
                     4: (-40.5, 20.), 5: (0., 2.), 6: (11.3, -11.4),
                     7: (5., -9.), 8: (0., 10.)}),
    'M129 418': (13, {4: (-37.8, -16.1), 5: (-2.14, -.32),
                     7: (-34.8, 29.5), 8: (-17.03, 7.1)}),
    'M517 149': (5, {0: (0., -3.), 1: (9., .7), 3: (-13.6, -6.6), 4: (0., -3.)}),
    'M265 448': (7, {0: (31., -116.), 1: (34.9, -98.), 2: (9.4, -36.),
                    3: (24., -48.), 4: (15.8, -36.), 5: (44.35, -100.),
                    6: (31., -116.)}),
    'M403 307': (5, {1: (0., 5.), 2: (2., -8.), 3: (0., -5.)}),
    'M236 414': (5, {1: (.5, -.5), 3: (-.5, .5)}),
}

INNER = np.asarray([(-31.35, 2.52), (-3.43, -7.08), (-33.875, 22.625),
                    (-27.2, 32.46), (3.15, -23.96), (-1., -20.)])


def divided(points, verbs, u):
    # Split the inner cubic exactly, then shape the return into the hair.
    # Its tip stays joined to the first point of the outer curve.
    a = np.asarray([(p.x(), p.y()) for p in points[13:17]])
    b = (a[:-1] + a[1:])*.5
    c = (b[:-1] + b[1:])*.5
    x = np.asarray([b[0], c[0], (c[0]+c[1])*.5, c[1], b[2], a[3]])
    p = points[:14] + [sk.Point(*pair) for pair in x + u*INNER]
    return p, verbs[:-1] + [verbs[-2], verbs[-1]]


class Crown:
    def __init__(self, v, u):
        self.v, self.u, self.key = v, u, ''

    def __getattr__(self, key):
        return getattr(self.v, key)

    def path(self, p, *args, **kw):
        edits = OFFSETS.get(self.key)
        if edits and p.countPoints() == edits[0]:
            pts = p.getPoints(p.countPoints())
            verbs = p.getVerbs(p.countVerbs())
            for j, (dx, dy) in edits[1].items():
                x, y = pts[j]
                pts[j] = sk.Point(x+self.u*dx, y+self.u*dy)
            if self.key == 'M322 220':
                pts, verbs = divided(pts, verbs, self.u)
            p = sk.Path.Make(pts, verbs, [], p.getFillType())
        return self.v.path(p, *args, **kw)


def endpoint(f, before, after):
    # Ease onto the new controls after the protected first exposure.
    w = S(f, 11371.4, 11375.)
    xy = [f'{lerp(l, r, w):.4f}' for l, r in zip(before, after)]
    return 'M' + ' '.join(xy[:2]) + ''.join(
        ' C' + ' '.join(xy[i:i+6]) for i in range(2, len(xy), 6))


def install():
    if getattr(sb, '_noon38_arc', False):
        return
    old, previous = sb.layer, sb.silk

    @wraps(old)
    def layer(v, u, *args, **kw):
        f = v.t*60.
        if not 11371.4 < f < 11382.5:
            return old(v, u, *args, **kw)
        crown = Crown(v, S(f, 11371.4, 11381.85))
        draw = old(crown, u, *args, **kw)

        def ink(a, b, *left, **rest):
            crown.key = ' '.join(a.split(' ', 2)[:2])
            return draw(a, b, *left, **rest)
        return ink

    @wraps(previous)
    def silk(v, x, a, b, width, height=0., sway=0.):
        f = v.t*60.
        if 11371.4 < f < 11382.5:
            u = S(f, 11371.4, 11381.85)
            if a.startswith('M500 146'):
                # Join the loose strand to the leading one geometrically.
                u = S(f, 11371.4, 11380.66)
                if u >= .99999:
                    return
                b = endpoint(f, (499,117,401,122,295,196,268,365),
                             (495,116,405,129,292,221,280,282))
                width = [w*(1.-u) for w in width]
            elif a.startswith('M524 138'):
                b = endpoint(f,
                    (598,127,443,77,297,198,280,277,276,306,281,334,299,358),
                    (573,132,418.9,78.4,292.9,204.5,282,281,277,307,280,337,294,358))
                thin = (6., 5.5, 5., 3.65, 2.3, 3.15, 4., 2., 0.)
                folded = (4., 5.7, 3.3, 2.12, 2.07, 1.91, 1.75, 2.39, 0.)
                width = [lerp(l, r, u) for l, r in zip(thin, folded)]
        return previous(v, x, a, b, width, height, sway)

    sb.layer, sb.silk = layer, silk
    sb._noon38_arc = True
