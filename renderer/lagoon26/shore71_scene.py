"""V16. Keep the daylight keepsakes behind the moving waterline.

Append to the unaltered GlassDrip01, Rainletter01 and Immersion01 specs.
The live jar is the only state shared between its water, shadow and flower
passes. The original rim, release, stars, iris, typography and shutter stand.
"""
from functools import lru_cache, wraps
from math import cos, radians, sin

import numpy as np
import skia as sk
from paper import C, R, U, S, event, lerp, mix, polygon
import bay7_scene as day
import seaglass as jar

_PETAL = sk.Rect.MakeLTRB(-.3475, -1.01, .3475, .05)


def _amount(t):
    f = t * 60.
    return S(f, 6291.42, 6294.26) * (1. - S(f, 6375.44, 6388.39))


@lru_cache(48)
def _wake(t, i):
    # Ripple.Pool sends each crest out at 365 local units/s. Average the
    # arrival over a petal's footprint, with a much smaller return.
    x = jar.LAYOUT[i][0]
    result = 0.
    for j in range(i + 1, len(jar.CONTACT)):
        distance = abs(x - jar.LANES[j])
        u = t - jar.CONTACT[j] - max(0., (distance - 46.) / 365.)
        if 0. < u < .486 and distance < 175.:
            result += ((1. - S(distance, 62., 175.))
                       * (event(u, 0., .300) - .39 * event(u, .207, .279)))
    return result


def _carry(m, now, i, age, pose):
    x, y, r = pose
    amount, _ = m._shore71
    sign = -1. if not i else 1.
    push = _wake(now + jar.CONTACT[0], i)
    catch = event(age, .025, .303)
    x += .938 * amount * sign * (1.46 * catch + 4.36 * push)
    y -= .938 * amount * ((2.82, 1.77, .611)[i // 2] * catch + 5.2 * push)
    return x, y, r


def _impression(v, pose, i, wash, water=0.):
    # Match the night jar's five ellipses. Counter-rotate the faint sky
    # gradient relative to each petal so it stays on the same side.
    x, y, r, theta, axis, flat, border = pose
    if i == 2:
        color, glint, shade = C, 0xfffffefa, 0xffc1dbf0
        heart = mix(R, 0xffd05352, .26 * wash)
        if water:
            heart = mix(heart, 0xffcfedff, .39 * water)
    else:
        color, glint, shade, heart = R, 0xffff946e, 0xffbc455b, C
    inks = [mix(color, glint, .86 * wash), color, mix(color, shade, .915 * wash)]
    if water:
        inks = [mix(c, 0xffcfedff, water) for c in inks]
    with v.at(x, y, r, axis, r * flat):
        v.c.rotate(theta - axis)
        if border > .01:
            v.flower(0., 0., 1. + border / r, U, None)
        brush = sk.Paint(AntiAlias=True)
        for j in range(5):
            turn = radians(theta + j * 72.)
            s, c = sin(turn), cos(turn)
            d = (s + .25 * c, c - .25 * s)
            brush.setShader(sk.GradientShader.MakeLinear(
                [(-d[0], -d[1]), d], inks, [0., .505, 1.]))
            v.c.drawOval(_PETAL, brush)
            v.c.rotate(72.)
        v.dot(0., 0., .224, heart)


def _through(v, pose, i, amount, edge):
    x, y, r = pose[:3]
    lo, hi = np.searchsorted(edge[:, 0], (x - r - 14., x + r + 14.))
    near = edge[max(0, lo - 2):hi + 2]
    level = np.interp(x, near[:, 0], near[:, 1])
    z = (y - level) / r
    crossing = amount * S(z, -1.12, -.19) * (1. - S(z, .85, 1.26))
    wash = .414 * amount
    if .568 * crossing < .0001:
        return _impression(v, pose, i, wash)

    # The crest is the original near edge, in jar space, even during
    # the closing iris. Only the part seen through the top plane lifts.
    cap = polygon(np.vstack(((near[0, 0], -360.), near, (near[-1, 0], -360.))))
    with v.at():
        bleed = .89 / v.c.getTotalMatrix().getMaxScale()
        v.c.translate(0., -bleed)
        v.c.clipPath(cap, sk.ClipOp.kDifference, False)
        v.c.translate(0., bleed)
        _impression(v, pose, i, wash)
    with v.at():
        v.clipshape(cap)
        # Apply the common AA mask once to the complete bloom. Clipping
        # the ivory flower's outline and its fill separately leaks blue.
        bound = r + 9.
        v.c.saveLayer(sk.Rect.MakeLTRB(x-bound, y-bound, x+bound, y+bound), None)
        try:
            v.c.translate(x - 6.2 * .058 * crossing, level)
            v.c.scale(1., 1. - .058 * crossing)
            v.c.translate(-x, -level)
            _impression(v, pose, i, wash, .286 * .568 * crossing)
        finally:
            v.c.restore()

    # Continue the existing highlight faintly on the two outside petals.
    # Lose most of it before it reaches the centre of the flower.
    strip = np.zeros_like(near)
    strip[:, 1] = 1.834 * np.maximum(0., 1. - ((near[:, 0] - x) / (r + 5.2))**6)
    trace = polygon(np.r_[near+strip, (near-strip)[::-1]])
    brush = sk.Paint(AntiAlias=True)
    inks = [(round(255 * .568 * crossing * q) << 24) | (C & 0xffffff)
            for q in (1., .218, .218, 1.)]
    brush.setShader(sk.GradientShader.MakeLinear(
        [(x-r, y), (x+r, y)], inks, [0., .403, .597, 1.]))
    v.c.drawPath(trace, brush)


def _bloom(v, m, t, i):
    age, now = t - jar.CONTACT[i], t - jar.CONTACT[0]
    x, y, r = jar.position(m, now, i, age)
    # Start on the same petal and settle on the same turn as seaglass.
    delta = round(((jar.CONTACT[i] - jar.CONTACT[0])*106. - 72.*i) / 72.) * 72.
    theta = lerp(now * 147., 41. * now + 72. * i + delta, S(age, -.006, .171))
    if age < .066:
        r = lerp(41. + 9. * age / .478, r, S(age, -.012, .066))
    border = 4.6 * (1. - S(age, -.002, .067)) if i == 2 else 0.
    amount, edge = m._shore71
    amount *= S(age, 0., .058)
    j, wake = i // 2, _wake(t, i)
    # The near flower already turns on entry. Let it keep its own swing.
    turn = ((-7.74, 5.33, 0.)[j] * event(age, .028, .316)
            + (-4.31, 4.34, 0.)[j] * wake)
    lean = .066 + (.095, .128, .083)[j] * event(age, -.026, .227) + .039 * wake
    axis = (-27., 16., -5.)[j]
    pose = (x, y, r, theta + .586 * amount * turn, axis, 1. - .367 * amount * lean, border)
    with v.at():
        v.clipshape(polygon(m.silhouette(jar.INNER)))
        _through(v, pose, i, amount, edge)


def install():
    if getattr(day, '_shore71_scene', False):
        return
    water, position, charm = day.water, jar.position, jar.charm

    @wraps(water)
    def surface(v, m, wet, t, a):
        result = water(v, m, wet, t, a)
        strength = _amount(v.t)
        if strength > 0. and wet.liquid and wet.grow > .7:
            sections = wet.section()
            if sections:
                m._shore71 = strength, max((p[1] for p in sections), key=len)
        return result

    @wraps(position)
    def carry(m, now, i, age):
        pose = position(m, now, i, age)
        if hasattr(m, '_shore71') and i in (0, 2, 4) and age > 0.:
            return _carry(m, now, i, age, pose)
        return pose

    @wraps(charm)
    def expose(v, m, t, i):
        if hasattr(m, '_shore71') and i in (0, 2, 4) and t > jar.CONTACT[i]:
            return _bloom(v, m, t, i)
        return charm(v, m, t, i)

    day.water = surface
    jar.position = carry
    jar.charm = expose
    day._shore71_scene = True
