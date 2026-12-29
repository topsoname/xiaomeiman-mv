"""One of the quay gulls stays alongside the passenger before banking into the sun.

Append to DoorGlance01/02 and SpindriftLight01/02. Both the carriage window
and its continuation in the iris use the same outside clock. No image assets.
"""
from math import pi, sin, cos, radians

from acting_curves import Curve
from paper import C, N, L, J, P, U, S, lerp, mix, sk
from harbourgull import perimeter
import wings
import coastline
import reflection


# At the bottom of the shallow swoop, the bank leads the climb.
ROLL = Curve(-.32, -2., .134, 3.1, .37, 8.12, .97, -6.2, 1.548, -15.7,
             2.344, -1.82, 2.766, 3.16, 3.38, -2.9)
HEIGHT = Curve(-.38, 369., .128, 383., .426, 388., .86, 374., 1.453, 329.,
               1.991, 306., 2.456, 303., 3.29, 312.)


def colours(t):
    # The eye and upper rim are the last lit parts before the silhouette.
    shade = .099 + .901 * S(t, .736, 1.662)
    rim = S(t, .916, 1.678)
    near = mix(mix(J, U, .721), N, shade)
    far = mix(mix(J, N, .721), N, shade)
    return N, mix(C, N, rim), near, far, mix(L, N, shade), min(shade, rim), mix(P, N, rim)


def wing(v, side, phase, power, bank, yaw, ink):
    base, lit, near, far, _, shadow, _ = ink
    fold = wings.turn(phase) * power
    arm = radians(lerp(24.3, wings.humerus(phase), power) + side * bank * .12)
    hand = radians(lerp(-14.61, wings.primaries(phase), power) + side * bank * .184)
    left = side == -1
    span = 1. - side * (.131 - .061 * yaw)
    view = lerp(.742, .984, yaw)

    def reach(length, angle):
        return complex(side * view * span * length * cos(angle), -length * sin(angle))

    def below(seg):
        return 1j * side * seg / abs(seg)

    # Bend about the shoulder. The outer feathers trail the wrist. Use
    # a shared tangent on each side of the wrist so no hinge is visible.
    shoulder = complex(-3.87 + 1.49 * yaw, -2.373) if left else complex(-.45, -4.6)
    e = reach(46. - 7. * fold, arm)
    g = reach(54. - 5. * fold, hand)
    w = below(e)
    b = below(g)
    d = .5 * (w + b)
    chord = (1. - .365 * fold) * (d * (12.1 - .36 * yaw) + (-2. if left else -1.01))
    front = shoulder - 5.7 * w
    root = shoulder + 5.68 * w
    joint = shoulder + e + 1.73 - .91j
    tip = joint + g - (7.6 - 5. * yaw) - 6. * fold
    unit = e / abs(e)
    tangent = complex(side * 11., .068 * (tip - front).imag)
    wrist = joint - 6.1 * d
    saddle = joint + .524 * chord
    path = perimeter([
        front,
        (front + .272 * e - 2.01 * w, wrist - .979 * tangent, wrist),
        (wrist + tangent, tip - .211 * g - 3.66 * b, tip),
        (tip - .042 * g + 1.6 * b, tip - .135 * g + 2.86 * b),
        tip - .096 * g + 3.7 * b,
        (tip - .316 * g + 4.8 * b, saddle + 1.08 * tangent, saddle),
        (saddle - .77 * tangent, root + .372 * e + 1.13 * w, root),
        (root - 5.069 * unit, front - 7.68 * unit, front), ()
    ])
    v.path(path, near if left else far)
    if shadow >= .999:
        return
    with v.at():
        v.clipshape(path)
        if left:
            edge = wrist + 3.41 * d
            v.path(perimeter([
                front - .421 * unit - 12. * w, wrist - 26. * d, tip - 12. * b,
                tip - .275 * g - 1.69 * b,
                (tip - .46 * g - 2.36 * b, edge + tangent, edge),
                (edge - tangent, front + .162 * e + 1.78 * w, front), ()
            ]), lit)
        cut = tip - .315 * g
        v.path(perimeter([
            cut - 22. * b - side * 3.17, cut + 22. * b + side * 3.17,
            tip + 14. * b + .5 * g, tip - 24. * b + .5 * g, ()
        ]), base)


def body(v, yaw, phase, power, ink):
    base, lit, _, _, chest, shadow, bill = ink
    # Depress the tail during the downstroke. Shorten the projection
    # continuously as the broadside view turns into a rear view.
    spread = 1. - .89 * yaw
    a = -2. - 35.6 * spread
    b = 18.67 * (1. - .644 * yaw)
    press = S(phase, .186, .394) * (1. - S(phase, .534, .848))
    bend = (.55 * sin(2. * pi * phase + .18) + 4.45 * press) * power
    drop = -1.05 - 1.026 * yaw + bend * (1. - yaw)
    # Fold the near edge of the fan as it disappears behind the forewing.
    tuck = 3.3 * power * (1. - yaw) * S(phase, .267, .394) * (1. - S(phase, .588, .893))
    root = -2.6 - 17. * spread
    v.curve([
        (a, -5.03 + drop), (a + 8. * spread, -1. + drop, root + .21, -7.2, -4., -8.),
        (5., -9., b - 8., -6., b - 5.4, -10.), (b - 2., -15.8, b + 6., -14.9, b + 7.1, -7.8),
        (b + 6.8, -2.4, b + 3.9, -2.8, b + .45, 2.8),
        (b - 3., 10.3, -4.7, 10.4, root, 5.6),
        (root - 4. * spread, 3.71, a + 5. * spread, 5.18 + drop - .842 * tuck,
         a + spread, 6.12 + drop - tuck),
        (a + 2.96 * spread - .623 * tuck, 3.21 + drop - .35 * tuck),
        (a + .3 + .189 * tuck, 3.56 + drop - .491 * tuck),
        (a + 1.52 * spread, .33 + drop, a + .873 * spread, -1.081 + drop, a, -5.03 + drop), ()
    ], base)
    v.curve([(b + 4.5, -8.94), (b + 10.4, -9., b + 15.8, -7.45, b + 16.55, -4.2),
             (b + 13., -4.95, b + 10.68, -3.7, b + 4.4, -4.16), ()], base)
    if shadow >= .999:
        return
    crown = (b - .8, -14.12, b + 5.52, -13.6, b + 5.82, -7.8)
    chin = (b + 5.74, -3.5, b + 3.2, -3.2, b - 1.13, 1.97)
    v.curve([
        (a + 2. * spread, -1.5 + drop), (a + 9. * spread, 1.43 + drop, root + 2., -6., -4., -6.8),
        (5., -7.9, b - 7., -5., b - 4.35, -9.45), crown, chin,
        (b - 6.7, 9.7, -1.65, 7.3, root, 3.4),
        (root - 4. * spread, 2.48, a + 9. * spread, 4. + drop - .776 * tuck,
         a + 4.3 * spread, 4.39 + drop - .931 * tuck), ()
    ], chest)
    v.curve([(3., -6.8), (b - 8.3, -6., b - 7., -5., b - 4.35, -9.45),
             crown, chin, (b - 5., 6., b - 15., 2., 2., -1.), ()], lit)
    v.curve([(b + 4.34, -7.95), (b + 11., -8., b + 13., -6.76, b + 15.09, -5.17),
             (b + 10.9, -5.72, b + 8.5, -4.78, b + 4.2, -5.14), ()], bill)
    v.dot(b + 1.1, -8.79, 1.72, base)


def leader(v, t, x):
    rise = S(t, .431, 1.948)
    yaw = .109 + .873 * rise
    z = 1.142 - .455 * rise
    bank = ROLL(t)
    phase = (1.882 * t + .228) % 1.
    power = .032 + .904 * S(t, .312, .65) * (1. - S(t, .908, 1.167)) + .279 * S(t, 2.534, 3.26)
    ink = colours(t)
    with v.at(x, HEIGHT(t) + wings.heave(phase) * power * z * 57., z):
        with v.at(0., 0., 1., bank):
            wing(v, 1, phase, power, bank, yaw, ink)
        with v.at(0., 0., 1., bank * .36):
            body(v, yaw, phase, power, ink)
        with v.at(0., 0., 1., bank):
            wing(v, -1, phase, power, bank, yaw, ink)


def flight(v, t, x0, y0, z, c, vel):
    # Original horizontal travel, two original companions. Change just
    # the nearest bird during the small window's brightest exposure.
    x = x0 + vel * t + 15. * sin((t + .24) * 1.36)
    blend = S(t, -.299, -.216)
    if blend < 1.:
        q = t + .24
        y = y0 + 16. * sin(q * 1.96 - .35) - 6.55 * t
        p = .045 + .955 * S(sin((q * .915 + .019) * pi), -.55, .36)
        bank = -10. * cos(q * 2.054) + 2.8 * sin(q * 4.825)
        bounds = sk.Rect.MakeLTRB(x - 138., 190., x + 138., 499.)
        v.c.saveLayerAlpha(bounds, round(255. * (1. - blend)))
        wings.soar(v, x, y, 124. * z, q * 2.21, p, c, bank, True)
        v.end()
        v.c.saveLayerAlpha(bounds, round(255. * blend))
        leader(v, t, x)
        v.end()
    else:
        leader(v, t, x)
    for dx, dy, w, rate, delta in ((-148, -67, 75., 2.61, 1.28), (-259, 37, 52., 2.44, -.4)):
        q = t + delta
        p = .045 + .955 * S(sin((q * .915 + .019) * pi), -.55, .36)
        x = x0 + dx * z + vel * t + 15. * sin(q * 1.36)
        y = y0 + dy * z + 16. * sin(q * 1.96 - .35) - 6.55 * t
        bank = -10. * cos(q * 2.054) + 2.8 * sin(q * 4.825)
        wings.soar(v, x, y, w * z, q * rate, p, c, bank, w * z > 87.)


def doorway(previous):
    def passage(v, t, x0, y0, z, c, vel=161.):
        if (46.31 < v.t < 49.84 and -.299 < t < 3.216
                and (x0, y0, z, vel) == (911, 337, 1.04, 163)):
            return flight(v, t, x0, y0, z, c, vel)
        return previous(v, t, x0, y0, z, c, vel)
    passage._shore60 = True
    return passage


def install():
    for module in (coastline, reflection):
        if not getattr(module.passage, '_shore60', False):
            module.passage = doorway(module.passage)
