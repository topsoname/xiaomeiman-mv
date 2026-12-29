"""V60 #297. Bottle, three sung seals, white glint into a flower.

Append to the V58 Tricolor60_02, _03, _04 and Wheel74_01 specs.
Only the existing cues, glints, paper paths and the center print are used.
The branches, the next line, the reel clock and the exposure are inherited.
"""
from cmath import rect
from copy import copy
from math import cos, exp, pi, radians, sin

from paper import C, J, R, U, S, event, lerp, sat
import droplets as drops
import stitch_bloom as line
import conch22_blossom as wheel

IN = 6391.18
FOLD = 6468.18
END = 6498.06


def _seat(n, i):
    """A shallow common arch with a slight traveling lift."""
    y = 537. + (2., -21., 2.)[i] + 5. * cos((n - 6419.) * .079 - i * .43)
    roll = (-5.9, -1., 5.2)[i] + .78 * cos((n - 6418.) * .07 - i * .29)
    return y, roll


def _weight(n, i):
    return S(n, (6400., 6407.1, 6406.)[i], 6422. + i) * (1. - S(n, 6459.1, 6475.2))


def _point(n, i):
    # Optical size on the same 432-unit discs. Keep the denser last glyph lighter.
    return 1. + (.081, .057, .038)[i] * _weight(n, i)


def _drop(v, x, y, r, k, sw=0., alpha=1.):
    """The glass rim stretches to a point while the water falls."""
    if k <= .00001:
        return v.dot(x, y, r, U, alpha, sw)
    height = r * (1. + .80 * k)
    a = .55228475 * r
    tip, top = a * (1. - k), -height + .50 * k * r
    v.curve([
        (x, y-height),
        (x+tip, y+top, x+r, y-a, x+r, y),
        (x+r, y+a, x+a, y+r, x, y+r),
        (x-a, y+r, x-r, y+a, x-r, y),
        (x-r, y-a, x-tip, y+top, x, y-height),
        ()], U, sw, alpha)


def _gleam(n):
    return complex(-93., -165.) * rect(1., radians(16.5 * S(n, 6462.8, 6471.)))


class _Ink:
    """A local view of the existing printer, with no changes to the shared Paper."""
    def __init__(self, page, n, i, roll=0.):
        self.page = page
        self.n, self.i, self.roll = n, i, roll

    def __getattr__(self, name):
        return getattr(self.page, name)

    def at(self, x=0., y=0., s=1., r=0., v=None):
        return self.page.at(x, y, s, r + self.roll, v)

    def dot(self, x, y, r, c, *a, **kw):
        # One point of white leaves the upper rim. The center print takes
        # ownership on the exact subframe that the solid disk disappears.
        if self.i == 2 and self.n > 6462.8 and (x, y, r, c) == (-93., -165., 9., C):
            if self.n > FOLD:
                return
            p = _gleam(self.n)
            return self.page.dot(p.real, p.imag, r, C)
        return self.page.dot(x, y, r, c, *a, **kw)

    def char(self, ch, x, y, sz, *a, **kw):
        return self.page.char(ch, x, y, sz * _point(self.n, self.i), *a, **kw)


class _Scene:
    def __init__(self):
        self.old_wet, self.old_bubble = drops.wet, drops.bubble
        self.old_disk, self.old_parcel = line.disk, line.parcel
        self.old_lettering, self.old_center = line.lettering, wheel.print_head
        self.old_dial = wheel.dial

    def disk(self, t, i):
        org, rot = self.old_disk(t, i)
        n = 60. * t
        if 6400. < n < 6475.2 and i in (0, 1, 2):
            k = _weight(n, i)
            y, ang = _seat(n, i)
            return complex(org.real, lerp(org.imag, y, k)), lerp(rot, ang, k)
        return org, rot

    def wet(self, v):
        if IN < v.t * 60. < 6420.:
            # 121's red flower has left the reflection. Draw the remaining
            # blue water once, as the third seal, instead of a pair of circles.
            return v.all(C)
        return self.old_wet(v)

    def bead(self, v, n):
        t = v.t
        org, _ = self.old_disk(t, 2)
        z, roll = self.disk(t, 2)
        a = S(t, 106.142, 106.59)
        coast = S(t, 106.403, 106.637)
        u = S(t, 106.267, 106.784)
        x = 1331. + 141. * u
        y = lerp(587. - 67. * a, org.imag, S(t, 106.468, 106.884)) + z.imag - org.imag
        y += (-34. * S(n, 6391.23, 6399.8) + 63. * S(n, 6399.8, 6410.4)
              - 29. * S(n, 6410.4, 6423.4))
        lean = S(n, 6397.3, 6403.) * (1. - S(n, 6409.4, 6414.4))
        r = lerp(479., 75., a) - 52.1 * coast + 22.5 * S(n, 6391.21, 6398.17)
        r = lerp(r, 216., S(n, 6410., 6423.5)) + 6.7 * event(n, 6418.2, 14.3)
        scale = r / 216.
        ring = S(n, 6410., 6422.)
        if n < 6422.:
            _drop(v, x, y, r + 5.4, lean, 3.4, .838 * (1. - ring))
        if coast < .999:
            # Preserve the live glass contents until the existing iris closes.
            v.dot(x, y, r, J, .736)
            with v.at():
                v.disc(x, y, r - .26)
                with v.at(x, y, 1. - .69 * S(t, 106.171, 106.522), 9. * sin(pi * a)):
                    v.c.translate(-1331., -587.)
                    drops.j.collect(v, 1328., 549., drops.glass.scale(t), t)
                    drops.j.notes(v)
        _drop(v, x, y, r, lean, alpha=coast)
        if n < 6413.7:
            v.star(x, y, min(29., r * .51) * event(t, 106.444, .45), C, .942, 43. * u)

        lift = S(n, 6407., 6417.8)
        with v.at(x, y, 1., roll * S(n, 6408., 6422.6)):
            cx = lerp(-.31 * r, -93. * scale, lift)
            cy = lerp(-.745 * r, -165. * scale, lift)
            v.dot(cx, cy, lerp(max(1.4, .054 * r), 9. * scale, lift), C)
            v.arc(0., 0., lerp(.857 * r, 191. * scale, lift), 205. + 4. * lift,
                  29. - 6. * lift, C, lerp(max(3.1, r * .058), 14. * scale, lift))
            v.arc(0., 0., 233. * scale, -45., 136., U, 3. * scale, .8 * ring)
            size = 223. * scale * _point(n, 2) * (.76 + .24 * S(n, 6412., 6418.))
            v.char(drops.Q['collect'][0][8], 0., 0., size, C, 'm900', S(n, 6413.4, 6416.7))

        edge = S(n, 6414.75, 6423.6)
        if edge > 0.:
            f = t - drops.Q['collect'][1][8]
            reach = scale * lerp(.8, 1., edge)
            v.star(x - 142. * reach, y + 213. * reach, 45. * scale * edge, U, 1., f * 34.)
            v.flower(x + 179. * reach, y - 193. * reach, 63. * scale * edge, U, C, f * 44.)

    def bubble(self, v, i):
        n = v.t * 60.
        if not IN < n < 6450.:
            return self.old_bubble(v, i)
        if i == 2 and n < 6439.2:
            return self.bead(v, n)
        if n < 6400. or (i == 1 and n < 6407.1):
            return self.old_bubble(v, i)
        org, rot = self.old_disk(v.t, i)
        z, a = self.disk(v.t, i)
        with v.at(z.real - org.real, z.imag - org.imag):
            return self.old_bubble(_Ink(v, n, i, a - rot), i)

    def parcel(self, t, i):
        n = t * 60.
        end = 6482.94 + 3.48 * i
        if i not in (0, 1) or not 6449.18 < n < end:
            return self.old_parcel(t, i)
        onset = 6457.33 + 2.13 * i
        delay = onset - (6454.92 + 2.46 * i)
        x = sat((n - onset) / (end - onset))
        # A flatter middle than smoothstep. The pair leave the shelf together,
        # then ease onto their exact original ends of the moving thread.
        q = x*x * ((3. - 2.*x) + 2.05 * (1. - x)**2 * (1. - 2.*x))
        arc = sin(pi * q)
        y, a = _seat(n, i)
        src = complex(448. + 512. * i, y)
        dst = complex(202. + 582. * i, 816.)
        z = lerp(src, dst, q) + (-28.-26.j, -9.-29.j)[i] * arc
        p = S(n, 6455.58 + 2.34 * i + delay * .88, 6480.84 + 3.06 * i)
        r = lerp(216., 5.8 + 19.2 * i, p)
        r += 4.8 * event(n, 6451.26 + 2.46 * i + delay * .75, 8.46)
        goal = self.old_disk(t, i)[1] - 16.
        return z, r, lerp(a, goal, q) - 3. * arc, q

    def lettering(self, v, t, i, z, r, ang, alpha, outline=1., body=1.):
        n = t * 60.
        if 6449. < n < 6475.2:
            if i == 2:
                alpha = 1. - S(n, 6463.5, 6471.94)
            v = _Ink(v, n, i)
        return self.old_lettering(v, t, i, z, r, ang, alpha, outline, body)

    def dial(self, v, t, x, r):
        n = 60. * t
        if not FOLD < n < 6478.4:
            return self.old_dial(v, t, x, r)
        # Wait for cream paper between the petals and each inner circle.
        # The dark edge, angle, arc lengths and all stems keep their own time.
        page = copy(v)

        def dot(x, y, r, c, a=1., sw=0.):
            if (x, y, r, c) == (0., 0., 266., R):
                a *= S(n, 6472.80, 6476.4)
            return v.dot(x, y, r, c, a, sw)

        def arc(x, y, r, begin, span, c, w, a=1.):
            if (x, y, r, c) == (0., 0., 247., U):
                a *= S(n, 6475.01, 6478.4)
            return v.arc(x, y, r, begin, span, c, w, a)

        page.dot, page.arc = dot, arc
        return self.old_dial(page, t, x, r)

    def center(self, v, t, z, w):
        n = t * 60.
        if not FOLD < n < END:
            return self.old_center(v, t, z, w)
        # The clock of the outer stems stays linear. Only the blue center
        # opens sooner, while still large enough to read at phone size.
        phase = S(n, 6469.56, END)
        spin = 1. - (1. - phase) * exp(-((n - FOLD) / 8.2)**2)
        size = lerp(w, 60. * (1. - .112 * event(t, 108.283, .55)), S(n, FOLD, 6491.70))
        v.dot(z.real, z.imag, w, C)
        with v.at(z.real, z.imag, size, 61. * spin + 6.):
            for _ in range(5):
                v.oval(0., -.48 * spin, 2. - 1.305 * spin, 2. - .94 * spin, U)
                v.c.rotate(72.)
        a = S(n, 6468.77, 6478.8)
        _, ang = self.disk(t, 2)
        ray = _gleam(n) * rect(size / 216. * (1. - a), radians(ang + 4. * sin(pi * a)))
        p = z + ray
        v.dot(p.real, p.imag, lerp(9. * size / 216., .224 * size * spin, a), C)


def install():
    if getattr(drops, '_floret297', False):
        return
    s = _Scene()
    drops.wet, drops.bubble = s.wet, s.bubble
    line.disk, line.parcel, line.lettering = s.disk, s.parcel, s.lettering
    wheel.print_head, wheel.dial = s.center, s.dial
    drops._floret297 = True
