"""Catch the same three amber notes that leave the moon jar at night.

Append after the three V74 Windfall69 daylight specs. Work in the moving
glass, on the original contact clock. Existing water, airborne jets, paper
flowers, rim, lettering, background and exposure schedule stay in place.
"""
from functools import wraps
from math import cos, radians, sin

import numpy as np
import seaglass as jar
from paper import C, S, U, event, lerp, mix, op, polygon, shape, sk

BEGIN, END = -1.821, 6.21   # frames about each liquid surface contact
AMBER = 0xfffb7837          # the warm crossing in luster32


class _Reflection:
    """Follow only the familiar pin and short white stroke in the drop."""
    def __init__(self, layer, u):
        self.layer = layer
        self.travel = S(u, BEGIN, 0.)

    def __getattr__(self, key):
        return getattr(self.layer, key)

    def bar(self, x, y, n, theta, c, w, a=1.):
        if c == C and abs(w - .146) < 1e-6:
            d = self.travel
            x, y = x * (1. - .85*d), y * (1. - d)
            n, w, a = n * (1. - d), w * (1. - .46*d), a * (1. - d)
        return self.layer.bar(x, y, n, theta, c, w, a)

    def dot(self, x, y, r, c, a=1., sw=0.):
        if c == C and abs(r - .086) < 1e-6 and not sw:
            x, y = x * (1. - self.travel), y * (1. - self.travel)
        return self.layer.dot(x, y, r, c, a, sw)


def _skin(v, u, x, y, x0, h, r):
    """Let the clear lower lobe meet the free plane before its centre.
    The blue cup flattens on the actual wave, leaving the jets unobscured."""
    if u >= 1.531:
        return
    press = S(u, -.974, 1.412)
    collapse = S(u, -.078, 1.325)
    a = 1. - S(u, 0., 1.531)
    pull = S(u, 0., 1.34)
    px, py = lerp(x, x0, .85*pull), lerp(y, h, .98*pull)
    width = r * (1. + .233*press + .026*collapse)
    height = r * (1. - .261*press - .411*collapse)
    with v.at(px, py, width, 0., height):
        level = (h - py) / height
        tip = -1.58 + 1.159*collapse
        top, mid = -.91 + .491*collapse, -.33 + .09*collapse
        side, foot = .22 - .174*collapse, 1.36 - .354*collapse
        point = shape((0., tip), (-.08 - .37*collapse, top, -.85, mid, -.85, side),
                      (-.85, foot, .85, foot, .85, side),
                      (.85, mid - .04, .14 + .31*collapse, top, 0., tip), ())
        wet = S(u, -1.007, -.074) * (1. - S(u, .39, 1.431))
        air = mix(U, 0xff80aee4, .753*press)
        lower = mix(U, 0xff89baec, .848*press)
        inks = [op(air, a), op(air, a*(1. - .198*press)),
                op(mix(air, 0xffc6e6ff, .102*wet), a),
                op(mix(U, 0xffa5cefa, .815*press), a*(1. - .192*press)),
                op(mix(lower, 0xffa2cff5, .766*wet), a*(1. - .447*press - .221*wet))]
        pen = sk.Paint(AntiAlias=True)
        pen.setShader(sk.GradientShader.MakeLinear(
            [(0., level - .976), (0., level + .816)], inks, [0., .488, .535, .605, 1.]))
        v.c.drawPath(point, pen)
    if u < 0.:
        with v.at(x, y, r):
            _Reflection(v, u).bar(-.37, .25, .34, 85., C, .146)


def _pose(m, t, i, u):
    dt, now = t - jar.CONTACT[i], t - jar.CONTACT[0]
    if dt < 0.:
        x, y, f = jar.approach(i, dt)
        r, size = jar.LAYOUT[i][2], 32. + 5.*f
    else:
        x, y, r = jar.position(m, now, i, dt)
        size = 37.
    release = S(dt, -.014, .052)
    seed = .395*S(u, -1.012, .46)
    opening = release + (1. - release)*seed + .198*event(dt, .008, .094)
    envelope = 1. - S(u, 4.77, END)
    pulse = S(u, -.58, 2.682) * (1. - S(u, 2.682, END))
    # Use the same branch of the turn in each lane. The upper point is
    # held in the gap between the two jets. It relaxes as they separate.
    angle = 41.*now + 72*i - 18.*(1. - release)*(1. - .625*seed)
    hold = S(u, -1.47, -.29) * (1. - S(u, 1.271, END))
    tip = 89.7 + 180.*(i//2) + (0., 3.56, 1.49)[i//2]*event(u, .32, 5.137)
    angle = lerp(angle, tip, .955*hold)
    # Keep a single white centre throughout. A small share of the actual
    # approach velocity survives underwater. The first star has almost no
    # clearance at the floor, and is cushioned before it reaches the glass.
    d = (1. - S(u, BEGIN, 0.))*size
    cx, cy = x - .31*d, y - .13*d
    if 0. < u < END:
        speed = 2.*(jar.hit_y(i) + 532.)/(60.*.478)
        carry = (.025, .193, .241)[i//2]*speed*u*(1. - u/END)**2.33
        spring = (0. if i == 1 else 3.9)*event(u, .65, 4.45)
        recoil = (4.6 if i == 1 else 2.72)*event(u, 1.27 if i == 1 else 2.96,
                                                    4.94 if i == 1 else 3.25)
        cy += (carry + spring - recoil)*envelope
    press = S(u, -.18, 1.57)*(1. - S(u, 2.92, 5.47))
    pinch = (.166, .172, .152)[i//2] * press
    radius = r*opening*(1. - (.073 if i == 1 else .051)*pulse)*(1. - pinch)
    thin = (.83 + .036*pulse)*(1. + 1.39*pinch)
    dot = lerp(.086*size, radius*.178, S(u, -.666, 1.26))*(1. + .253*event(u, -1.012, 1.477))
    return (x, y, size), (cx, cy, 1.23*radius, angle, thin, dot)


def _gold(v, u, edge, x, y, r, angle, thin, dot):
    """The tips seen through the side turn gold before those in the cap."""
    left, level, right = np.interp((x - 16., x, x + 16.), edge[:, 0], edge[:, 1])
    slope = (right - left)/32.
    warm = .743*S(u, -.12, 1.28)*(1. - S(y-level, 1., 43.))*(1. - S(u, 4.836, END))
    tone = mix(0xffffefbb, jar.GOLD, S(u, -1.012, .642))
    if warm <= 0.:
        v.star(x, y, r, tone, 1., angle, thin)
    else:
        k = radians(angle)
        def uv(dx, dy):
            return x+r*(cos(k)*dx-sin(k)*dy*thin), y+r*(sin(k)*dx+cos(k)*dy*thin)
        path = shape(uv(0., -1.), (*uv(.12, -.24), *uv(.24, -.12), *uv(1., 0.)),
                     (*uv(.24, .12), *uv(.12, .24), *uv(0., 1.)),
                     (*uv(-.12, .24), *uv(-.24, .12), *uv(-1., 0.)),
                     (*uv(-.24, -.12), *uv(-.12, -.24), *uv(0., -1.)), ())
        v.star(x, y, r + 3.24, 0xfffff7db, .331*warm, angle, thin)
        pen = sk.Paint(AntiAlias=True)
        band = 9. + .32*r
        pen.setShader(sk.GradientShader.MakeLinear(
            [(x + slope*band, level - band), (x - slope*band, level + band)],
            [mix(tone, AMBER, warm*amt) for amt in (1., 1., .398, .199)],
            [0., .36, .715, 1.]))
        v.c.drawPath(path, pen)
    v.dot(x, y, dot, C)


def install():
    if getattr(jar, '_jartide457', False):
        return
    base = jar.charm

    @wraps(base)
    def crossing(v, m, t, i):
        if i not in (1, 3, 5) or not hasattr(m, '_shore71'):
            return base(v, m, t, i)
        u = 60.*(t - jar.CONTACT[i])
        if not BEGIN < u < END:
            return base(v, m, t, i)
        if u <= -1.012:
            return base(_Reflection(v, u), m, t, i)
        (x, y, size), star = _pose(m, t, i, u)
        with v.at():
            v.clipshape(polygon(m.silhouette(jar.INNER)))
            if u < 1.531:
                x0 = jar.LANES[i]
                h = float(jar.Pool(m, t, jar.CONTACT, jar.LANES).elev(x0))
                _skin(v, u, x, y, x0, h, size)
            _gold(v, u, m._shore71[1], *star)

    jar.charm = crossing
    jar._jartide457 = True
