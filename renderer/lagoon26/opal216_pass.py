"""One existing corneal reflection catches both thoughts. SunSpark01 only."""
from copy import copy
from functools import wraps
from math import cos, sin, radians, hypot

import harbour
import sandthought as sea
from paper import S, mix, pm, sk, xywh


def reflected(v, x, y, w, h, direction, length, colors, stops):
    # Undo each eye's own foreshortening, rotation and horizontal mirror.
    # The two reflections then face the same way even as the head tilts.
    a, b, _, c, d, *_ = v.c.getTotalMatrix().get9()
    a *= w
    c *= w
    b *= h
    d *= h
    dx, dy = direction.real, direction.imag
    det = a * d - b * c
    u, r = (d * dx - b * dy) / det, (a * dy - c * dx) / det
    k = abs(direction) / hypot(u, r)
    local = sk.Matrix.MakeAll(.5 * w, 0., x, 0., .5 * h, y, 0., 0., 1.)
    halo = sk.GradientShader.MakeRadial((u * k, r * k), length, colors, stops)
    paint = sk.Paint(pm(harbour.GLOW))
    paint.setShader(halo.makeWithLocalMatrix(local))
    v.c.drawOval(xywh(x, y, w, h), paint)


def surface(v, x, y, w, h, warmth, night, bubble):
    ivory = harbour.GLOW
    if warmth > .001:
        # Warm only the far side of the glint, preserving a creamy centre.
        t = .623 * warmth
        colors = [ivory, mix(ivory, 0xffffedc0, t), mix(ivory, 0xffffca88, t),
                  mix(ivory, 0xffff995e, t)]
        return reflected(v, x, y, w, h, -.36 - .44j, 1.604, colors, [0., .389, .722, 1.])
    # Inherit the unlit limb's direction from the crescent inside the bubble.
    angle = radians(bubble.angle)
    centre = (-.925 - .38j) * complex(cos(angle), sin(angle)) * (.779 + .279 * (1. - night))
    edge = .722
    spread = .323
    stops = [0., edge - spread * .787, edge - spread * .264, edge + spread * .103,
             edge + spread * .394, edge + .426, 2.25]
    shade = (0xff2e466c, 0xff2e466c, 0xff63799c, 0xffbbcbdf, 0xfffff6df, ivory, 0xffffe4ae)
    return reflected(v, x, y, w, h, centre, 2.25, [mix(ivory, c, night) for c in shade],
                     [a / 2.25 for a in stops])


def install():
    draw = harbour.Head.features
    if getattr(draw, '_opal216', False):
        return

    @wraps(draw)
    def features(self, v):
        n = v.t * 60.
        if not 4770. < n < 4878.:
            return draw(self, v)
        q = self.q
        opening = S(min(q.left, q.right), .393, .795)
        warm = S(n, 4770.37, 4782.53) * (1. - S(n, 4789.96, 4806.1))
        warm *= S(-q.target.real, .09, .731) * opening
        bubble = sea.thought(v.t, 1)
        night = S(bubble.x, 25., 328.) * S(q.target.real, .139, .717) * opening
        if max(warm, night) < .002:
            return draw(self, v)
        view = copy(v)
        ready = False

        def oval(x, y, w, h, c, *args, **kw):
            nonlocal ready
            # Work downstream of the original #57 correction. Only the
            # first highlight after the dark iris gets the graded paint.
            if c == harbour.INK and abs(w - 18.66) < .001:
                ready = True
            if c == harbour.GLOW and ready and not args and not kw:
                ready = False
                return surface(v, x, y, w, h, warm, night, bubble)
            return v.oval(x, y, w, h, c, *args, **kw)

        view.oval = oval
        return draw(self, view)

    features._opal216 = True
    harbour.Head.features = features
