"""A little wave over the rail. Append after sunprints26 on Glassbead01.

The wink and the held negative keep their original exposure. The warm
pads are the four toes and palm that later mark the seventh print.
"""
from dataclasses import dataclass, replace
from functools import wraps
from math import asin, cos, pi, radians, sin

import prints
import rp_photos as m
import seaphoto as shot
from paper import S, lerp, op, shape


def _hold(n, a, b, c, d):
    return S(n, a, b) * S(n, d, c)


def _arc(n, a, b, c):
    return _hold(n, a, b, b, c)


@dataclass(frozen=True)
class _Pose:
    lean: complex
    press: float
    ear: float
    scarf: float
    lift: float
    curl: float
    palm: float
    dx: float
    dy: float
    roll: float
    land: float


def _pose(n):
    # The planted paw takes the weight first. The elbow clears the rail
    # before the wrist turns, and the pads stay up through the wink.
    load = _hold(n, 5190.31, 5201.75, 5220.69, 5236.66)
    dip = _arc(n, 5190.42, 5195.8, 5201.22)
    rise = _arc(n, 5195.3, 5205.5, 5218.85)
    land = _arc(n, 5226., 5232.02, 5236.47)
    ear = -6.1 * _arc(n, 5190.52, 5196.61, 5205.65) + 2.71 * _arc(n, 5196.61, 5205.4, 5214.84)
    lift = _hold(n, 5193.36, 5207.37, 5218.61, 5231.71)
    curl = _hold(n, 5196.35, 5205.04, 5219.66, 5227.48)
    palm = _hold(n, 5199.08, 5204.75, 5219.88, 5224.83)
    turn = lift - curl
    swing = _arc(n, 5204.91, 5213.91, 5224.58)
    lean = complex(-52.55 * load, 7.7 * dip - 10.22 * rise + 9.8 * land)
    press = _hold(n, 5191.27, 5198.56, 5222.27, 5234.86)
    scarf = _hold(n, 5195.21, 5203.18, 5222.8, 5230.04)
    return _Pose(lean, press, ear, scarf, lift, curl, palm,
                 184. * lift + 26. * swing - 11. * turn,
                 -192. * lift + 5.1 * swing - 12. * turn,
                 4. * lift + 21. * swing + 9.5 * turn, land)


def _split(row, periods):
    # Divide the resting wrist's original cubic at the toe roots.
    a, b, c, d = [complex(*row[i:i+2]) for i in range(0, 8, 2)]
    left = 0.
    out = []
    for right in periods:
        t = (right - left) / (1. - left)
        ab, bc, cd = lerp(a, b, t), lerp(b, c, t), lerp(c, d, t)
        abc, bcd = lerp(ab, bc, t), lerp(bc, cd, t)
        end = lerp(abc, bcd, t)
        out.append((*m.xy(ab), *m.xy(abc), *m.xy(end)))
        a, b, c, left = end, bcd, cd, right
    return out


_TOP = _split((-60., -71., -17., -105., 54., -91., 83., -44.), (.225, .494, .771, 1.))
_HEEL = _split((71., -22., 70., 24., 42., 49., -7., 47.), (.49, 1.))
_TOES = ((-74., -47., -61., -56., -50., -54.), (-43., -77., -21., -89., -4., -76.),
         (16., -96., 41., -79., 45., -59.), (62., -61., 76., -50., 81., -28.))


class _Hand:
    def __init__(self, pose):
        t = pose.curl
        self.connection = S(pose.lift, .335, .631)
        self.seal = s = S(pose.lift, .018, .14)

        def join(a, b):
            return tuple(lerp(x, y, t) for x, y in zip(a, b))

        self.start = join((-60., -71.), (-80., -28.))
        self.toes = [join(a, b) for a, b in zip(_TOP, _TOES)]
        # Round the old outside notch as the paw leaves the edge.
        snug = s * (1. - t)
        end = self.toes[-1]
        self.toes[-1] = (*end[:2], end[2] - 6.8*snug, end[3] - 5.8*snug,
                         end[4] - 12.1*snug, end[5] - 3.*snug)
        x, y = self.toes[-1][-2:]
        side = join((71., -22.), (83., -11.))
        self.rim = (x+1.4, y+4., side[0]+.35, side[1]-8., *side)
        self.outer = join(_HEEL[0], (84., 10., 78., 29., 66., 49.))
        self.lower = join(_HEEL[1], (51., 63., 21., 71., -5., 70.))
        self.lower2 = join((-25., 49., -44., 47., -56., 40.), (-33., 69., -53., 62., -66., 49.))
        self.inner = join((-95., 28., -102., -38., -60., -71.), (-78., 29., -88., 4., -80., -28.))
        self.a, self.b = self.lower2[-2:], self.outer[-2:]
        self.fill = shape(self.start, *self.toes, self.rim, self.outer, self.lower, self.lower2, self.inner, ())

    def ink(self, v, t):
        c, s = self.connection, self.seal
        if c < .998:
            v.path(shape(self.b, self.lower, self.lower2), m.INK, 8.59*(1.-c))
        if s < .998:
            v.path(shape(self.a, self.inner), m.INK, 8.59)
            v.path(shape(self.rim[-2:], self.outer), m.INK, 8.59)
            if s > .002:
                v.path(shape(self.start, *self.toes, self.rim), m.INK, 8.59*s)
            v.curve([(67., -22.), (68., -33., 78., -37., 83., -37.),
                     (78., -34., 76., -29., 75., -22.), (67., -22.)], m.INK, 0., 1.-s)
            v.curve([(81., -46.), (50., -91., -17., -110., -63., -74.), (-58., -67.),
                     (-18., -101., 49., -87., 81., -46.)], m.INK, 0., 1.-s)
        else:
            v.path(shape(self.a, self.inner, *self.toes, self.rim, self.outer), m.INK, 8.59)
        if t < .378:
            k = 1. - S(t, .015, .378)
            with v.at(-6., self.lower[-1]+1., k, 0., k):
                v.curve([(0., 0.), (-3., -16., -3., -31., 5., -43.),
                         (-8., -32., -12., -15., -9., -1.), ()], m.INK)
            with v.at(self.a[0]+4., self.a[1]+1., k, 0., k):
                v.curve([(0., .0), (-6., -13., -5., -27., 5., -40.),
                         (-10., -30., -14., -15., -9., 1.), ()], m.INK)
        if t > .29:
            k = S(t, .29, .88)
            for row, h, z in zip(self.toes, (13., 16., 14.), (4., 1., -4.)):
                with v.at(*row[-2:], k):
                    v.curve([(-3.8, -1.), (z-2.5, h*.44, z-1., h*.9, z, h),
                             (z+2.2, h*.83, z+4., h*.49, 3.8, 0.), ()], m.INK)

    def pads(self, v, amount):
        # Each pad crosses the curved surface at its own latitude. At
        # full extension the original ink shapes are seen face on.
        theta = 2.34 * (1. - amount)
        scale, colour = .648, 0xfff77f6e

        def roll(y, radius, middle=False):
            angle = asin(y / radius)
            a = min(pi*.5, angle + theta*(1.20 if middle else 1.))
            h = min(1., cos(a)/cos(angle))
            return h, radius*sin(a) - (3. if middle else 15.5)*(1.-h)

        with v.at():
            v.clipshape(self.fill)
            for x, y, a in prints.TOES:
                h, off = roll(y*scale, 55.6-.103*abs(x))
                if h > .01:
                    with v.at(x*scale, off, scale*h**.52, a*h, scale*h):
                        v.oval(0., 0., 35., 50., colour)
            h, off = roll(18.*scale, 47., True)
            if h > .01:
                with v.at(0., off, scale*h**.59, 0., scale*h):
                    with v.at(0., -18.):
                        v.curve([*prints.PAD, ()], colour)


def _sleeve(v, pose, z, a, b, connection):
    # Meet the original flank precisely along its cubic, above the rail.
    t = lerp(.156, .195, connection)
    k = 1. - t
    e = ((735.+861.j)*k**3 + 3.*(724.+725.j)*t*k*k +
         3.*(z+111.+163.j)*t*t*k + (z+99.+49.j)*t**3)
    scale = S(pose.lift, .245, .60)
    p = lerp(a, complex(566.+pose.lean.real*.24, 741.), scale)
    span = max(0., a.real - p.real)
    a0 = a+(2.-3.j)
    t1 = p + complex(span*.44, 19.*scale)
    t2 = a + complex(-span*.24, 19.*scale)
    w, h = max(.0, b.real-e.real), e.imag-b.imag
    s1 = b + complex(-.136*w, .42*h+.082*w)
    s2 = e + complex(.487*w, .058*w+.063*h)
    inner = (m.xy(p), (*m.xy(t1), *m.xy(t2), *m.xy(a0)))
    edge = (m.xy(b), (*m.xy(s1), *m.xy(s2), *m.xy(e)))
    path = shape(*inner, *edge, ())
    with v.at():
        v.clip(0., 0., 1000., 814.)
        v.path(path, m.FUR)
        with v.at():
            v.clipshape(path)
            m.gradient(v, (324., 701.), (655., 837.),
                       [op(m.P, .11), op(m.FUR, 0.), op(0xffaeb8d8, .23)], [.0, .45, 1.])
            g, f = .5*(p+e), .5*(a+b)
            if abs(f-g) > 1.:
                m.gradient(v, m.xy(g), m.xy(f), [op(m.FUR, 0.), op(m.FUR, .73), m.FUR], [.0, .49, .82])
            v.path(shape(*edge), 0xffb8adba, 29., .264*scale)
        if scale > .016:
            v.curve([m.xy(p), (*m.xy(t1-2.1j*scale), *m.xy(t2-4.5j*scale), *m.xy(a0-3.7j*scale)),
                     m.xy(a0+3.9j*scale), (*m.xy(t2+3.8j*scale), *m.xy(t1+3.4j*scale), *m.xy(p)), ()], m.INK)
    return shape(*edge), 8.51*S(w, 0., 18.)


def _wave(v, u, z, f):
    if f.lift < .00001:
        return m.foot(v, u, 1)
    # Match rp_photos.foot at both contacts, including the near shadow.
    p = .92*m.breath(u, .556, .886, 1.386) + .69*m.breath(u, 1.56, 1.864, 2.03)
    w = m.breath(u, 1.17, 1.484, 1.756)
    x, y = 611.+3.6*p+9.5*w+f.dx, 834.3+6.7*p-6.6*w+f.dy
    r = 2.67+2.2*w+f.roll
    sx = (1.+.047*p)*(1.+.086*f.lift)
    sy = (1.-.039*p)*(1.+.14*f.lift-.073*(f.lift-f.curl))
    hand = _Hand(f)
    at = (x, y, sx, r, sy)
    ink = 0.
    if f.lift < .245:
        stay = S(f.lift, .245, 0.)
        with v.at():
            v.clip(-119., 814., 1241., 177.)
            with v.at(*at):
                m.brush(v, hand.fill, 10.+3.*w, 13.+3.*w, 0xff06112f, .372*stay)
                m.brush(v, hand.fill, 4., 6., 0xff081632, .42*stay)
    else:
        pivot = complex(cos(radians(r)), sin(radians(r)))

        def spot(a):
            return complex(x, y) + complex(a[0]*sx, a[1]*sy)*pivot

        join, ink = _sleeve(v, f, z, spot(hand.a), spot(hand.b), hand.connection)
    with v.at(*at):
        v.path(hand.fill, m.FUR)
        with v.at():
            v.clip(-137., -14., 286., 125.)
            m.edge(v, hand.fill, -4., -10., 0xffbeb4bc, .293*(1.-hand.connection))
        with v.at():
            v.clipshape(hand.fill)
            m.field(v, -53., -44., 99., 95., 0xffffdf98, .229)
        if f.palm > .001:
            hand.pads(v, f.palm)
        hand.ink(v, f.curl)
    # Lay the outside stroke last so the palm cannot cut the wrist line.
    if ink > .005:
        with v.at():
            v.clip(0., 0., 1000., 814.)
            v.path(join, m.INK, ink)


def _reply(v, u, n):
    f = _pose(n)
    old = m.skiff.pose(u)
    g = replace(old, far=old.far+f.ear)
    z = complex(m.skiff.X(u), m.skiff.Y(u)) + f.lean
    c = m.ribbon(u, z, g)
    k = f.scarf
    c = replace(c, length=c.length*(1.-.215*k), lag=c.lag-.22*k, tip=c.tip-.34*k,
                rise=c.rise+.685*k, wind=c.wind+.437*k)
    h = m.Pier(g)
    m.flag(v, 221.+888.j, .62*sin(u*3.255), .46*sin(u*3.679-.767), .511*cos(u*2.171), .811)
    m.coat(v, z, c, h)
    m.tails(v, c)
    m.collar(v, c, z)
    m.knot(v, c)
    with v.at(*m.xy(c.root), 1., .583*c.angle+c.wind*.97, c.band):
        v.curve([(-30.,17.), (-11.,30.,24.,29.,38.,3.),
                 (36.,28.,21.,38.,4.,36.), (-9.,35.,-23.,27.,-30.,17.)], 0xffb62229, .0, .448)
    with v.at(*m.xy(z)):
        h.show(v)
    m.dock(v, u)
    for side, pressure in ((-1, f.press), (1, .73*f.land)):
        x = 500. + 111.*side
        with v.at(x, 843.+3.35*pressure, 1.+.085*pressure, -1.23*pressure, 1.-.106*pressure):
            with v.at(-x, -843.):
                if side < 0:
                    m.foot(v, u, side)
                else:
                    _wave(v, u, z, f)


def install():
    previous = shot.kitten
    if getattr(previous, '_billow426', False):
        return

    @wraps(previous)
    def wave(v, u, rail=True):
        n = 60.*v.t
        if rail and 5190.28 < n < 5236.8 and abs(v.t-u-m.skiff.T0) < .016:
            return _reply(v, u, n)
        return previous(v, u, rail)

    wave._billow426 = True
    shot.kitten = wave
