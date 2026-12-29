"""LakeHands67_01, after timeglass162_scene. A single displaced waterline
at the entering star, a taper off its point, and a small return on the left.
All three belong to the water under the hands, chapter ring and reflections.
"""
from functools import wraps
from math import atan2, cos, hypot, pi, sin

from paper import sk, WH, S, lerp, shape, op
from hn_tint import pool
from indicate import xy, turn
import sandthought as day
import watchwater32 as plate
import timeglass162_scene as glass


def _envelope(f, start, peak, end):
    return S(f, start, peak)*S(f, end, peak)


def _surface(t, p):
    # Height of y=481 in the projected negative before the paper rises.
    return -19.*.862+p.walk*(1.-glass._power(t))*(1.-S(t, 83.58, 84.59))


def _swell(f):
    right = f < 5010.
    start, peak, end = (4982.01, 4986.34, 5003.83) if right else (5050., 5055.7, 5064.24)
    if not start < f < end:
        return None
    u = (f-start)/(end-start)
    k = _envelope(f, start, peak, end)
    if right:
        x = 4.2+100.*u*(1.34-.34*u)
        w = 20.8+25.6*u
        h = 18.19*k
        trough = h*(.13+.367*S(f, peak+7.1, peak-1.6))
    else:
        x = -.6+89.*S(f, 5054.72, end+3.)
        w = 11.4+21.*u
        h = 18.3*k*1.08
        trough = 0.
    # Inward distance from the star and height relative to the water.
    # The negative, the wash and the brushing light share these cubics.
    profile = ((-52., 0.), (x-1.74*w, 0.),
               (x-1.29*w, 0., x-1.17*w, trough, x-.95*w, trough),
               (x-.35*w, trough, x-.5*w, -h, x-.04*w, -h),
               (x+.51*w, -h, x+.55*w, 0., x+1.93*w, 0.))
    return k, u, x, w, h, profile


def _projection(profile, scale, origin, height):
    for section in profile:
        coords = []
        for a, b in zip(section[::2], section[1::2]):
            coords.extend((origin+(314.-a)/scale, height+b/scale))
        yield tuple(coords)


class _Water:
    """Replace just the sea's top clip, leaving #162's own exposure intact."""
    def __init__(self, v, swell):
        self.v = v
        self.swell = swell

    def __getattr__(self, key):
        return getattr(self.v, key)

    def clip(self, x, y, w, h, r=0.):
        if y != 481.:
            return self.v.clip(x, y, w, h, r)
        # Both undisturbed ends coincide with the original rectangular
        # clip on the raster. Let only the moving centre float subpixel.
        mat = self.c.getTotalMatrix()
        _, px = mat.mapXY(0., y)
        offset = (round(px)-px)/mat.getScaleY()
        height = y+offset*(1.-self.swell[0])
        pts = list(_projection(self.swell[-1], .862, 500., height))
        pts[0] = (x+w, y+offset)
        pts[1] = (pts[1][0], y+offset)
        pts[-1] = (*pts[-1][:-1], y+offset)
        pts.extend(((x, y+offset), (x, y+h), (x+w, y+h), ()))
        self.c.clipPath(shape(*pts), True)


def _band(v, points, widths, color, power):
    if power < .001:
        return
    left, right = [], []
    for i, z in enumerate(points):
        delta = points[min(len(points)-1, i+1)]-points[max(0, i-1)]
        normal = complex(-delta.imag, delta.real)*widths[i]*.5/max(.000001, abs(delta))
        left.append(xy(z+normal))
        right.append(xy(z-normal))
    v.poly(left+right[::-1], color, 0., power, True)


def _ribbon(v, points, width, shade, color, alpha):
    for dy, w, c, a in ((4., width*1.61, shade, .5*alpha), (0., width, color, alpha)):
        with v.at(0., dy):
            weights = [w*sin(pi*i/(len(points)-1))**.74 for i in range(len(points))]
            _band(v, points, weights, c, a)


def _ring(v, dist, u, alpha):
    # As the ripple spreads the far side compresses in perspective.
    w = 19.+dist
    center = 9.+.136*dist+1j*(3.+.148*dist)
    points = []
    for i in range(23):
        angle = lerp(1.89, -.29, i/22.)
        ph = sin(angle)*.22
        points.append(center+(w*cos(angle)+1j*w*ph)/(1.-ph*.81))
    _ribbon(v, points, 4.98-2.*u, 0xff1b719b, 0xfffffaf0, alpha)


def _crest(v, profile, power):
    def bez(i, t):
        p = complex(*profile[i-1][-2:])
        q, r, s = [complex(x, y) for x, y in zip(profile[i][::2], profile[i][1::2])]
        a = 1.-t
        return a*a*a*p+3.*a*t*(a*q+t*r)+t*t*t*s

    points, weights = [], []
    for i in range(25):
        t = lerp(-.276, .625, i/24.)
        z = bez(3, t+1.) if t < 0. else bez(4, t)
        points.append(z+2.94j)
        weights.append(4.57*sin(pi*i/24.)**.71)
    _band(v, points, weights, 0xfffff4ca, power)


def _contact(v, swell, right):
    k, u, x, w, h, profile = swell
    length = x+2.*w+112.
    v.clipshape(shape(*profile, (length, 0.), (length, 114.), (-52., 114.), ()))
    if right:
        power = .78*k
        pool(v, x-.12*w, 1., w*2.53, h+33., 0xff3592cf, .57*power)
        pool(v, x, -.37*h, w*1.56, h+6., 0xff0c90dc, .53*power)
        _crest(v, profile, power)
        _ring(v, 89.*(1.29*u-.29*u*u), u, 1.157*power)
    else:
        # A smaller second crest holds for a moment after the tip lifts.
        power = .87*.79*k
        pool(v, x-.15*w, 1., w*2.65, h+32., 0xff3592cf, .58*power)
        pool(v, x, -.41*h, w*1.56, .96*h+5., 0xff0c89cb, .63*power)
        z = complex(x+.12*w, -.71*h)
        points, weights = [], []
        for i in range(21):
            t = i*.05
            points.append(z+w*.99*(t-.5)+.17*h*1j*(t**1.5-t)*4.7)
            weights.append(sin(pi*t)**.67*4.9)
        _band(v, points, weights, 0xfffef7e1, power)
        _ring(v, 72.*(1.31*u-.31*u*u), u, 1.12*power)


def _gliss(v, t, f, k):
    if k <= .0001:
        return
    q = S(f, 4991., 4984.)
    with v.at(0., 0., 1., day.clock_phase(t)):
        v.clip(70., -215., 272., 215.)
        pool(v, 259.-6.*q, -34., 179., 139., 0xff1192df, k*(.461+.196*q))
        pool(v, 251., -14., 167., 43., 0xff0e86c8, k*(.22+.16*q))
        pool(v, 301., -45., 52., 123., 0xff95e9ff, .36*k)


def _trail(v, t, f, k):
    # Sample where the moving hand was, rather than painting a fixed arc.
    e = _envelope(f, 4990., 5010.1, 5036.4)
    s = _envelope(f, 4987.1, 4990.8, 4996.1)
    d = _envelope(f, 5018.3, 5027., 5035.)
    e = 1.-(1.-e)*(1.-.43*s)*(1.-.63*d)
    if e < .001:
        return
    points = []
    for i in range(26):
        q = i/25.
        back = 1.05+(2.15+2.48*e)*q
        angle = day.clock_phase(t-back/60.)
        r = 307.+q*.16-20.7*q*q
        points.append(r*turn(angle))
    _ribbon(v, points, 8.02-1.2*(1.-e), 0xff2c8ac4, 0xfffffbeb, k*e)


def _wash(v, t, p):
    f = t*60.
    if not (4981.97 < f < 5049.25 or 5050. < f < 5064.24):
        return
    y = _surface(t, p)
    right = f < 5049.25
    swell = _swell(f)
    radius = p.inner-3.2
    with v.at():
        v.disc(0., 0., radius)
        if right:
            v.c.saveLayer(sk.Rect.MakeLTRB(-337., -66., 337., 337.), None)
            k = S(f, 4981.97, 4985.75)*S(f, 5049.25, 5031.51)
            with v.at():
                # Keep the same subpixel clip as the crest flattens out.
                top = ((366., y), (312., y)) if swell is None else _projection(swell[-1], 1., 0., y)
                v.clipshape(shape(*top, (-342., y), (-342., 342.), (370., 342.), ()))
                _gliss(v, t, f, .58*k)
                _trail(v, t, f, .94*k)
        if swell is not None:
            sign = 1 if right else -1
            with v.at():
                if right:
                    d = turn(day.clock_phase(t))
                    v.clipshape(shape(xy(-38.*d), xy(368.*d), xy((368.-340j)*d),
                                      xy((-38.-340j)*d), ()))
                with v.at(sign*314., y, -sign, 0., 1.):
                    _contact(v, swell, right)
        if right:
            d = radius
            steps = [0., 282./d, 310./d, 319./d, 326./d, 1.]
            levels = [1., 1., .997, .95, .646, 0.]
            plate.gate(v, sk.GradientShader.MakeRadial(
                (0., 0.), d, [op(WH, a) for a in levels], steps))
            v.end()


def install():
    """Append to the timeglass exposure once, with no new image assets."""
    base = plate.catch
    if getattr(base, '_dialwash312', False):
        return
    if not hasattr(base, '_timeglass162'):
        raise RuntimeError('dialwash312_pass must follow timeglass162_scene')
    original_water, original_mark = glass._water, glass._light

    @wraps(original_water)
    def water(v, t):
        if 4982.01 < t*60. < 5003.83:
            v = _Water(v, _swell(t*60.))
        return original_water(v, t)

    @wraps(original_mark)
    def mark(ink, x, y, n, theta, col, width, alpha):
        # Brighten existing strokes in the swept area, then let them go.
        t = ink.v.t
        f = t*60.
        if 4982. < f < 5051.:
            dx = (x-500.)*.862
            dy = (y-481.)*.862+_surface(t, plate.selected[0])
            r = hypot(dx, dy)
            delta = day.clock_phase(t)-atan2(dy, dx)*180./pi
            k = _envelope(delta, 2., 17., 38.)*S(f, 5051., 5033.)
            k *= S(r, 151., 220.)*S(r, 335., 290.)*.47
            if k > .001:
                n *= 1.+.42*k
                y -= 4.3*k
                width *= 1.+.54*k
                alpha = min(1., alpha*(1.+.21*k))
        return original_mark(ink, x, y, n, theta, col, width, alpha)

    @wraps(base)
    def render(v, t, p):
        base(v, t, p)
        if p is not None:
            _wash(v, t, p)

    render._dialwash312 = True
    glass._water, glass._light, plate.catch = water, mark, render
