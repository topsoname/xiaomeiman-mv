"""Seat the spar in the first raised ridge of the paper skiff, V36 + 134.

The original luff, passenger, hull, waterline and wakes remain in their
original draw order. Fit a folded slot to the projected deck, with the
near edge and the passenger occluding the foot of the spar.
"""
from functools import wraps

import skiff
from paper import sk, polygon, S, C, L, J, mix, op


def _ridge(offset):
    # The mast is at x=16. The existing right crease runs from the
    # midpoint between F and H (-91, -27, 0) to (445, -89, 0).
    return -27. - 62. * (((16. + offset) + 91.) / 536.)


def _wash(v, poly, start, end, stops):
    paint = sk.Paint(AntiAlias=True)
    paint.setShader(sk.GradientShader.MakeLinear(
        [start, end], [op(c, a) for t, c, a in stops], [t for t, c, a in stops]))
    v.c.drawPath(polygon(poly), paint)


class _Step:
    def __init__(self, h, v, strength):
        self.h, self.v, self.k = h, v, strength

    def point(self, x, y=0., z=0.):
        return (16. + x, _ridge(x) + y, z)

    def screen(self, *xyz):
        return tuple(self.h.project(self.point(*xyz)))

    def side(self, pts, color, opacity=1., width=0.):
        self.h.polygon(self.v, [self.point(*p) for p in pts],
                       color, width * self.h.z, opacity * self.k)

    def wash(self, pts, start, end, stops):
        _wash(self.v, [self.screen(*p) for p in pts], self.screen(*start),
              self.screen(*end), [(r, c, a * self.k) for r, c, a in stops])

    def far(self):
        # The far plane catches some of the cool sky behind the pole.
        self.wash([(-107., 0., 0.), (429., 0., 0.), (-107., 0., 154.)],
                  (0.,), (0., 0., 154.),
                  [(0., 0xff5885b9, .23), (.84, 0xff516ea1, .086), (1., 0xff364567, 0.)])

    def near(self):
        h, v = self.h, self.v
        x, y = self.screen(0.)
        if v.t >= 159.616:
            # Once the skiff retreats, measure its position in shore space.
            import foreshore
            s = foreshore.Strand(v.t)
            x = s.px + (x - h.x) * s.scale
            y = s.waterline + (y - h.horizon) * s.scale
        ray = h.R.T @ [(1394. - x) * .74, (398. - y) * .74, 615.]
        lean = -122. * ray[0] / ray[2]
        self.wash([(-107., 0., 0.), (429., 0., 0.), (-107., 0., -154.)],
                  (0.,), (0., 0., -124.), [(0., 0xff0a1635, .17), (1., 0xff0c1941, .15)])
        self.wash([(-14., 0., 0.), (14., 0., 0.),
                   (24. + 1.3 * lean, 0., -164.), (-24. + 1.3 * lean, 0., -164.)],
                  (0.,), (lean, 0., -136.),
                  [(0., 0xff040f2a, .645), (.62, 0xff061736, .38), (1., 0xff091734, .083)])

    def foot(self):
        h, v, k = self.h, self.v, self.k
        end = _ridge(0.)
        x, y, z, angle, _ = h.boat
        # Extend the cream reflection past the rear gunwale into the cool fold.
        with v.at(x, y, z, angle):
            _wash(v, [(8.54, -73.), (13.46, -73.), (13., end + 1.), (8.68, end + 1.)],
                  (11., -69.), (11., end), [(0., C, k), (.48, L, k), (1., J, .75 * k)])
            _wash(v, [(23.23, -145.), (24., end), (21.3, end), (21., -89.)],
                  (23., -145.), (23., end), [(0., J, 0.), (.48, J, .236 * k), (1., J, .51 * k)])

        # A little warmth from the existing paper lantern as it opens.
        flash = 0.
        lamp = getattr(v, '_shore64_light', None)
        if lamp is not None and lamp.boat is h:
            flash = (min(1., lamp.open * 1.55 * lamp.flux)
                     * S(h.u, 1.921, 2.24) * (1. - S(h.u, 2.63, 2.867)))
        sky = .5 + 4.7 * h.heel
        plane = mix(mix(0xff426492, 0xff547fac, sky), 0xffb3c7de, flash * .214)
        front = mix(mix(0xff305082, 0xff436497, sky), 0xff9fc2ec, flash * .071)
        edge = mix(0xffa0c5e7, 0xffffe2ad, flash * .56)
        left, right = (-107., 0., 0.), (120., 0., 0.)
        a, b, lip = (-12.6, -12., -6.9), (12.6, -12., -6.9), (0., 4., -33.)
        self.side([left, a, b, right, lip], 0xff213966)
        self.side([left, a, lip], plane)
        self.side([a, b, lip], front)
        self.side([left, a, b, right], edge, .92, 2.19)


def install(enabled=True):
    previous = skiff.Skiff.mast
    if getattr(previous, '_keel134', False):
        if not enabled:
            skiff.Skiff.mast = previous.__wrapped__
        return
    if not enabled:
        return

    @wraps(previous)
    def draw(h, v):
        n = 60. * v.t
        k = S(n, 9480.38, 9494.) * (1. - S(n, 9612., 9658.8))
        if k <= .0001:
            return previous(h, v)
        step = _Step(h, v, k)
        step.far()
        previous(h, v)
        step.near()
        step.foot()

    draw._keel134 = True
    skiff.Skiff.mast = draw
