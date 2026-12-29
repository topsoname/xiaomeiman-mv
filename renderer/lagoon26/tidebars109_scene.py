"""Shorten the existing water strokes as they pass the reflected ferry.

All distances below are local to the 194-unit launch. The window, iris and
curved cornea have different coordinate systems. Only background strokes are
visited. No ink or mask is placed on top of the boat, the wake or its reflection.
"""
from copy import copy
from functools import wraps
from math import cos, hypot, radians, sin

import coastline
import eyelid
import reflection
import rested
from paper import C, D, L, Paper, S, lerp


# (centre, half extents) of the hull, cabins, funnel, pennant, mirrored
# hull and wake. Leave a little headroom for the pitch of the deck.
_ROOMS = ((0., -18., 99., 21.), (-6., -43., 68., 16.),
          (6., -67., 42., 14.), (-48., -75., 13., 23.),
          (2., -101., 27., 25.), (-4., 13., 80., 13.5),
          (-155., -8., 89., 20.5))
_LAUNCH = 1.106  # throughtrain.launch, before either eye projection


def _piece(pts, trim_a, trim_b):
    """Keep every interior point on the existing curved reflection."""
    if not (trim_a or trim_b):
        return pts
    n = len(pts) - 1
    a, b = n * trim_a, n * (1. - trim_b)

    def at(t):
        i = min(n - 1, int(t))
        p, q = pts[i], pts[i + 1]
        return (lerp(p[0], q[0], t - i), lerp(p[1], q[1], t - i))

    return [at(a), *pts[int(a) + 1:int(b + .9999999999)], at(b)]


class _Water:
    bar = Paper.bar  # draw the ordinary bar through this page's line method

    def __init__(self, v, x, y, scale, angle=0., vertical=None):
        self.v = v
        self.x, self.y = x, y
        self.sx, self.sy = scale, vertical or scale
        self.cos, self.sin = cos(radians(angle)), sin(radians(angle))
        f = 60. * v.t
        self.enter = S(f, 2970.65, 2976.5)
        # The window collapses faster than the water travels. Let strokes
        # below the wash gain ink over several frames as the zoom settles.
        self.sweep = S(f, 2972., 2984.) * (1. - S(f, 2996., 3007.))
        self.aft = 1. - S(f, 2991.5, 2999.35)
        self.white = []

    def __getattr__(self, key):
        return getattr(self.v, key)

    def local(self, x, y):
        x, y = (x - self.x) / self.sx, (y - self.y) / self.sy
        return x * self.cos + y * self.sin, y * self.cos - x * self.sin

    def limits(self, x0, y0, x1, y1, width):
        a, b = self.local(x0, y0), self.local(x1, y1)
        reverse = a[0] > b[0]
        (x, y), (X, Y) = (b, a) if reverse else (a, b)
        if x > 155. or X < -267. or min(y, Y) > 113. or max(y, Y) < -164.:
            return 0., 0., 1.

        # Work along the stroke's chord, so a turn of the eye also turns
        # the protected space. The cap nearest the boat retreats first.
        dx, dy = X - x, Y - y
        n = max(.0001, hypot(dx, dy))
        dx, dy = dx / n, dy / n
        to_left = 1. - S((x + X) * .5, -40., 36.)
        room = 11. + .5 * width / self.sy
        under = S((Y + y) * .5, -4., 8.)
        extra = self.sweep * lerp(40. * self.aft, 38., under)
        cut = quiet = 0.
        for i, (cx, cy, h, k) in enumerate(_ROOMS):
            t = (cx - x) * dx + (cy - y) * dy
            d = abs((cx - x) * dy - (cy - y) * dx) - abs(dx) * k - abs(dy) * h
            span = abs(dx) * h + abs(dy) * k
            lo, hi = t - span - room, t + span + room
            fall = 19. + (extra if i >= 5 else 0.)
            if hi <= 0. or lo >= n or d >= room + fall:
                continue
            weight = 1. - S(d, room, room + fall)
            free = min(n, max(0., lerp(n - hi, lo, to_left)))
            dim = 1. - S(free, min(12., n * .35), min(38., n * .94))
            quiet = max(quiet, dim * weight)
            # A wave passing mostly below the vessel fades up in place.
            # A wave passing the bow retains its far end and rounded cap.
            soft = lerp(1. - min(.99, (1. - weight) * dim),
                        1. - dim * .937 * S(d, room, room + 6.), self.sweep)
            cut = max(cut, (1. - free / n) * weight * soft)

        a = self.enter * cut * (1. - to_left)
        b = self.enter * cut * to_left
        opacity = 1. - self.enter * quiet
        return (b, a, opacity) if reverse else (a, b, opacity)

    def line(self, x, y, X, Y, c, w=3, a=1.):
        if c == D:  # Keep the blue troughs in the original window light.
            return self.v.line(x, y, X, Y, c, w, a)
        j, k, gain = self.limits(x, y, X, Y, w)
        if gain < .001 or j + k > .9999:
            return
        left, right = lerp(x, X, j), lerp(X, x, k)
        if self.v.t > 49.64 and y == Y and abs(self.sin) < 1.e-7:
            # The two marks under the mirrored stripe arrive from opposite
            # sides. Hold open the gap between their visible end caps.
            u, down = self.local(min(left, right), y)
            if 21. < down < 106.:
                if c == C and -104. < u < 90.:
                    self.white.append((u, down, w * .5 / self.sy, gain * a))
                if c == L and -210. < u < -.1:
                    end = self.local(max(left, right), y)[0]
                    trim = 0.
                    for xt, yt, r, alpha in self.white:
                        sep = r + w * .5 / self.sy + 11.
                        air = S(alpha, .03, .41) * S(xt - u, 10., 28.)
                        air *= 1. - S(abs(yt - down), sep * .42, sep * 1.26)
                        trim = max(trim, max(0., end - xt + sep) * air)
                    if trim > 0.:
                        gain *= S(end - u - trim, 8., 27.)
                        if gain <= .001:
                            return
                        if left > right:
                            left -= trim * self.sx
                        else:
                            right -= trim * self.sx
        return self.v.line(left, lerp(y, Y, j), right, lerp(Y, y, k), c, w, gain * a)

    def poly(self, points, c, sw=0, a=1., close=False):
        if close or sw <= 0. or not 1 < len(points) < 22:
            return self.v.poly(points, c, sw, a, close)
        j, k, gain = self.limits(*points[0], *points[-1], sw)
        if gain >= .001 and j + k <= .9999:
            return self.v.poly(_piece(points, j, k), c, sw, gain * a, close)


def _active(v):
    return 2970.65 < 60. * v.t < 3129.4


def _land(old):
    def land(lens, v):
        if _active(v):
            v = copy(v)
            v._tidebars109_lens = lens
        return old(lens, v)
    return land


def _pane(old):
    def pane(v, bay):
        lens = getattr(v, '_tidebars109_lens', None)
        if lens is not None:
            # The train's two drawing axes contract at different rates.
            x = bay.disc[0] + (lens.sx - lens.sunx) / lens.combo
            y = 513. + (lens.sy - lens.horizon) / lens.level
            size = lens.ship * _LAUNCH
            v = _Water(v, x, y, size / lens.combo, 0., size / lens.level)
        return old(v, bay)
    return pane


def _view(old):
    def view(v, t, night, ink, sky, light, hot, look):
        if _active(v) and not night:
            v = copy(v)
            v._tidebars109_gaze = look
        return old(v, t, night, ink, sky, light, hot, look)
    return view


def _flat(old):
    def flat(v, t, place, sky, light):
        lens = getattr(v, '_tidebars109_lens', None)
        if lens is not None:
            x = lens.place + (lens.sx - lens.sunx) / lens.h
            y = 90. + (lens.sy - lens.horizon) / lens.h
            v = _Water(v, x, y, lens.ship * _LAUNCH / lens.h)
        elif hasattr(v, '_tidebars109_gaze'):
            _, x, y = eyelid.geometry(t, v._tidebars109_gaze)
            v = _Water(v, x, y, .34 * _LAUNCH)
        return old(v, t, place, sky, light)
    return flat


def _curved(old):
    def curved(surface, v):
        if _active(v):
            x, y, angle = surface.icon()
            v = _Water(v, x, y, .351 * _LAUNCH, angle)
        return old(surface, v)
    return curved


def install(enabled=True):
    for owner, key, bind in ((reflection.Lens, 'land', _land),
                             (coastline, 'water', _pane),
                             (eyelid, 'seascape', _view),
                             (eyelid, 'ripples', _flat),
                             (rested.Daylight, 'stripes', _curved)):
        old = getattr(owner, key)
        if getattr(old, '_tidebars109', False):
            if not enabled:
                setattr(owner, key, old.__wrapped__)
        elif enabled:
            new = wraps(old)(bind(old))
            new._tidebars109 = True
            setattr(owner, key, new)
