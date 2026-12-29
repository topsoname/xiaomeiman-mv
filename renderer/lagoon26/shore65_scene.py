"""V14. Moonlight brushes a flower in the jar, then the glass rolls past it.

Append to the six existing V13 reels from f7830 to f7980. Only the three
keepsakes and the water seen through one waiting star change. The tag, jar
camera, liquid section and all release arcs still come from the old layers.
"""
from functools import lru_cache, wraps
from math import cos, radians, sin

import numpy as np
import skia as sk
from paper import C, R, S, event, mix, polygon, shape
import starwell as jar


def _amount(t):
    f = t * 60.
    return S(f, 7830.78, 7870.) * (1. - S(f, 7954., 7978.5))


@lru_cache(160)
def _flow(curve, t):
    # A short weighted moving average of the already animated slosh.
    return (curve(t-.070) + 2.*curve(t-.036) + 3.*curve(t)
            + 2.*curve(t+.036) + curve(t+.070)) / 9.


@lru_cache(48)
def _float(t, roll, i, x, y, r):
    # The deep red, far ivory and near red flowers hang at different
    # depths. Keep them in the old current and let drag vary by depth.
    a = _amount(t)
    d, j = t-jar.AT, i//2
    lag = (.084, .118, .143)[j]
    lean = _flow(jar.SLOSH, d-.022)
    wake = _flow(jar.SLOSH, d-lag)
    speed = _flow(jar.ROLL, d) - _flow(jar.ROLL, d-lag)
    behind = S(-jar.ROLL(d-lag), 4., 42.4) - S(-roll, 4., 42.4)
    dx = (89.817, 31.625, -26.829)[j]*behind + (.56, .796, 1.46)[j]*wake
    dy = (.44, .382, .275)[j]*speed + (.439, .683, .916)[j]*x*sin(radians(lean))
    if i == 0:
        # The lower flower almost brushes the highlight along the wall.
        dx *= .194
        dy = dy*.774 + 3.14*event(t, 131.548, .613)
    elif i == 4:
        # A crown first rides the impact, then slips under on the roll.
        dx += 7.4*event(t, jar.CATCH+.037, .385)
        dy += 3.86*cos(.021*x+4.1*(t-jar.START)) - 2.1*event(t, jar.CATCH, .349)
        f = 60.*(t-131.)
        y += a*(13.8*S(f, 6., 29.)*(1.-S(f, 62., 84.))
                - 9.576*event(f, -6., 32.) - 6.7*event(f, 39., 28.))
    return x+.928*a*dx, y+.928*a*dy, r


def _attitude(t, roll, j, a):
    d = t-jar.AT
    past = d-(.076, .128, .134)[j]
    wake = _flow(jar.SLOSH, past)
    speed = _flow(jar.ROLL, d) - _flow(jar.ROLL, past)
    turn = ((1.4, .87, -.72)[j]*speed + (2.87, -3.12, 3.33)[j]*wake
            + (-8., 11., -10.)[j]*(1.-.7*S(-roll, 4., 42.)))
    lean = ((.104, .145, .219)[j] + (.036, -.028, -.047)[j]*sin(3.757*d-1.9*j)
            + .006*abs(speed) + .042*sin(4.12*d+1.3*j))
    axis = ((-27., 16., -5.)[j] + _flow(jar.SLOSH, d-.021)
            + (.256, .432, .105)[j]*jar.ROLL(past))
    return .821*a*turn, 1.-.837*a*lean, axis


_PETAL = sk.Rect.MakeLTRB(-.3475, -1.01, .3475, .05)


@lru_cache(1)
def _silhouette():
    p = sk.Path()
    oval = sk.Path()
    oval.addOval(_PETAL)
    for j in range(5):
        p.addPath(oval, sk.Matrix.RotateDeg(j*72.))
    return p


def _bloom(v, pose, i, strength, water=0.):
    x, y, r, axis, flat, spin = pose
    a = .789*strength*(.825 if i == 4 else 1.)
    if i == 2:
        base, heart = C, mix(R, 0xffd66468, .39*a)
        light = (0xffeef9ff, 0xffbedff3, 0xffc0e0f9)
    else:
        base, heart = R, mix(C, 0xffd4ebfc, .39*a)
        light = (0xffff8d71, 0xffff6c4c, 0xffba4b62)
    inks = [mix(base, c, a*k) for c, k in zip(light, (.88, .49, .87))]
    if water:
        inks = [mix(c, 0xffc6e7fb, water*.611) for c in inks]
        heart = mix(heart, 0xffc6e7fb, water*.56)
    # Paper.flower's original five ellipses and centre. Counter-rotate
    # the gradient so that the light doesn't spin with the flower.
    with v.at(x, y, r, axis, r*flat):
        v.c.rotate(spin-axis)
        p = sk.Paint(AntiAlias=True)
        for j in range(5):
            phi = radians(spin+72.*j)
            z = (.245*cos(phi)+sin(phi), cos(phi)-.245*sin(phi))
            p.setShader(sk.GradientShader.MakeLinear(
                [(-z[0], -z[1]), z], inks, [0., .552, 1.]))
            v.c.drawOval(_PETAL, p)
            v.c.rotate(72.)
        v.dot(0., 0., .224, heart)


def _edge(line, x, r):
    lo, hi = np.searchsorted(line[:, 0], (x-r-14., x+r+14.))
    return line[max(0, lo-2):hi+2]


def _draw(v, m, t, i, x, y, r):
    a = _amount(v.t)
    turn, flat, axis = _attitude(v.t, m.roll, i//2, a)
    pose = x, y, r, axis, flat, 41.*t + 72.*i + turn
    with v.at():
        v.clipshape(polygon(m.silhouette(jar.INNER)))
        if i != 4:
            return _bloom(v, pose, i, a)
        m._near65 = pose
        edge = _edge(m._front65, x, r)
        level = np.interp(x, edge[:, 0], edge[:, 1])
        touch = .689*a*(1.-S((y-level)/r, 1., 1.195))
        if touch < .003:
            return _bloom(v, pose, i, a)
        # Use the original, animated near edge of the water. The upper
        # part is viewed through the top plane and seems shallower.
        cap = polygon(np.vstack(((edge[0, 0], -315.), edge, (edge[-1, 0], -315.))))
        with v.at():
            # Give the upper AA edge a subpixel of opaque underpaint.
            # Two complementary translucent mattes leave a dotted seam.
            bleed = .89 / v.c.getTotalMatrix().getMaxScale()
            v.c.translate(0., -bleed)
            v.c.clipPath(cap, sk.ClipOp.kDifference, False)
            v.c.translate(0., bleed)
            _bloom(v, pose, i, a)
        with v.at():
            v.clipshape(cap)
            v.c.translate(x-2.95*touch, level)
            v.c.scale(1., 1.-.347*touch)
            v.c.translate(-x, -level)
            _bloom(v, pose, i, a, touch)
        strip = np.zeros_like(edge)
        strip[:, 1] = 1.99*np.maximum(0., 1.-((edge[:, 0]-x)/(r+5.2))**2)
        v.poly(np.r_[edge+strip, (edge-strip)[::-1]], C, 0., .824*touch, True)


_POINT = shape((0., -100.), (12., -24., 24., -12., 100., 0.),
               (24., 12., 12., 24., 0., 100.), (-12., 24., -24., 12., -100., 0.),
               (-24., -12., -12., -24., 0., -100.), ())


def _still_in_water(v, m, t, x, y, r):
    # The last point is partially under the same crest before it takes
    # off. Retire before the existing sunbeam32 release takes control.
    a = .57*_amount(v.t)*(1.-S(v.t*60., 7907.21, 7916.))
    if a < .0001:
        return
    s = r*1.23
    edge = _edge(m._front65, x, s)
    if y-s > np.max(edge[:, 1])+2.:
        return
    with v.at():
        start = v.c.getTotalMatrix()
        v.c.translate(x, y)
        v.c.rotate(41.*t+360.)
        v.c.scale(s/100., s*.83/100.)
        v.clipshape(_POINT)
        v.c.setMatrix(start)
        cap = np.vstack(((edge[0, 0], -176.), edge, (edge[-1, 0], -176.)))
        v.poly(cap, 0xffbce7ff, 0., .618*a, True)
        v.poly(edge, C, 3.73, .864*a)


def install():
    if getattr(jar, '_shore65_scene', False):
        return
    liquid, course, light, air = jar.fluid, jar.at_water, jar.drift, jar.bubbles

    @wraps(liquid)
    def store(v, m, t, impact=0., night=False):
        section = liquid(v, m, t, impact, night)
        if night and section is not None and _amount(v.t) > .0001:
            m._front65 = section[1]
        return section

    @wraps(course)
    def drift(q, i):
        p = course(q, i)
        if i in (0, 2, 4) and _amount(q.t) > .0001:
            return _float(q.t, q.m.roll, i, *p)
        return p

    @wraps(light)
    def draw(v, m, t, i, x, y, r, a=1.):
        if i in (0, 2, 4) and hasattr(m, '_front65'):
            return _draw(v, m, t, i, x, y, r*a)
        light(v, m, t, i, x, y, r, a)
        if i == 5 and hasattr(m, '_front65'):
            _still_in_water(v, m, t, x, y, r*a)

    @wraps(air)
    def bubbles(v, q):
        # The two little bubbles pass behind the near flower. As the
        # camera dips, the first is seen faintly through the petal.
        f = v.t*60.
        if not (7831. < f < 7945. and hasattr(q.m, '_near65')):
            return air(v, q)
        x, y, r, axis, flat, spin = q.m._near65
        with v.at():
            start = v.c.getTotalMatrix()
            v.c.translate(x, y)
            v.c.rotate(axis)
            v.c.scale(r, r*flat)
            v.c.rotate(spin-axis)
            if f < 7843.:
                with v.at():
                    v.clipshape(_silhouette())
                    v.c.setMatrix(start)
                    v.c.saveLayerAlpha(None, round(255.*(1.-S(f, 7831., 7843.))))
                    air(v, q)
                    v.c.restore()
            v.clipshape(_silhouette(), True)
            v.c.setMatrix(start)
            return air(v, q)

    jar.fluid, jar.at_water, jar.drift, jar.bubbles = store, drift, draw, bubbles
    jar._shore65_scene = True
