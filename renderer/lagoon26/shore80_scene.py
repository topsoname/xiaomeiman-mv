"""Keep the near carpus of the three harbour gulls legible in projection.

Append after the train passes. Only the projected near-side feathers change.
The lift, wing bones, feet, posture and timing belong to shore17_scene.
"""
from functools import wraps
from math import hypot

import harbourgull as gull
from paper import C, L, N, S, lerp


def unit(z):
    return z / max(.001, abs(z))


def cross(a, b):
    return (a.conjugate() * b).imag


def dot(a, b):
    return (a.conjugate() * b).real


def blend(a, b, k):
    # The ordered controls correspond, including both primary notches.
    return [tuple(lerp(p, q, k) for p, q in zip(x, y))
            if isinstance(x, tuple) else lerp(x, y, k)
            for x, y in zip(a, b)]


def geometry(q):
    a, elbow, b, t = gull.positions(q, 1)
    s, w = a + 6., b + 8. - 1.j
    fold = q.power * gull.FOLD(q.f)
    depth = 48. * (1. - .28 * fold)
    chord = complex(-depth * (.6 + .4 * gull.viewscale(q)),
                    .21 * depth + (.66 + .35 * fold) * q.bank)
    # Signed projected widths. The outer one goes through zero on both
    # beats while the arm can still show a broad face to the camera.
    return s, w, t, chord, cross(unit(w - s), chord), cross(unit(t - w), chord), elbow


def extended(q, data):
    # Original fully spread wing, for a tangent-continuous hand-off to it.
    s, w, t, ch, _, _, e = data
    h, l = t - w, w - s
    arch = q.view((8., -2., 0.))
    root = complex(-34 * gull.viewscale(q), 4.5) + .08 * l
    top0 = (s + .37*l + .31*(e - s) + arch, w - .31*l + arch*.49, w)
    top1 = (w + .23*h + arch*.49, t - .21*h + arch*.69, t)
    mid = w + .46*h + .59*ch
    end = w + .72*h + .34*ch
    notch = t - .176*h + .156*ch
    back = w + ch
    edge = [s, top0, top1, (t - .071*h + .135*ch, t - .184*h + .123*ch),
            notch, (notch - .043*h + .096*ch, end), t - .214*h + .213*ch,
            (end + .152*ch, mid - .11*ch, mid),
            (back + .24*h, back + .15*l, back),
            (back - .25*l - .083*ch, root + .31*l - .03*ch, root),
            (-14. + 11.j, 15. + 6.j, s), ()]
    knee = w + .27*ch
    band = [s, top0, top1, (t - .14*h + .22*ch, knee + .33*h, knee),
            (knee - .33*l, s - .21*l + 16.j, s), ()]
    return edge, band


def folded(q, data):
    s, w, t, ch, da, dh, _ = data
    f = q.power * gull.FOLD(q.f)
    center = w + (.391 - .059*f) * ch
    arm, hand = center - s, t - center
    u, v = unit(arm), unit(hand)
    axis = unit(u + v)
    a, h, normal = -1j*u, -1j*v, -1j*axis
    face = S(-da, -.5, 25.)
    # The arm recovers before the primaries. Keep a little thickness as
    # each projected panel turns edge-on, including in the banked glide.
    load = S(-da, 3., 18.) * (1. - S(dh, -7., 4.))
    roll = S(-dh, -1., 6.)
    depth = hypot(6., dh*.255) + 1.777 * (1. - dot(u, v))
    depth += load * 1.7 + roll * 1.5
    span = hypot(3.65, .519*dh) + load * 1.93 + roll * 1.72
    high = center - normal * (depth * (.665 + .235*face) + 2.2*face)
    low = center + normal * depth * (.89 + .15*face)
    knee = lerp(high, low, .294)

    # A softer ridge across the wrist, with a sharper break underneath.
    tangent = unit(unit(high - s) + unit(t - high))
    shoulder = s + .26*(high - s) - a*(4.73 + 2.2*f)
    arm0 = high - abs(arm)*.25*lerp(u, axis, .24) - .079*a*depth
    arm1 = high + lerp(v, axis, .24)*abs(hand)*.205 - h*span*(.263 + .228*f)
    nib = t - .239*hand - h*span*(.523 - .154*f)
    top0 = (shoulder, lerp(arm0, high - 13.*tangent, .43), high)
    top1 = (lerp(arm1, high + 12.5*tangent, .43), nib, t)
    p0 = arm1 + h*depth*.71 + (.07 - .056*f)*arm
    p1 = arm0 + a*depth*.63 + .051*hand
    band = [s, top0, top1,
            (nib + h*span*(.307 + .158*f), lerp(p0, knee + 11.*tangent, .577), knee),
            (lerp(p1, knee - 12.5*tangent, .577), s + .045*arm + 11.8j, s), ()]

    # Primary tips and their incisions stay in the plane of the hand.
    def feather(x, y):
        return t - x*hand + h*y*span

    mid = feather(.56, .768)
    base = s - 18. + 18.2j + 1j*min(9., max(-6., .199*arm.imag))
    root = lerp(base, complex(-34*gull.viewscale(q), 4.5) + .08*(w - s), face)
    tail = lerp(root + .41*(low - root), root + .19*arm, .6)
    end = lerp(root + .4*(low - root), tail, .6) + a*(2.79 + depth*.346)
    rear0 = lerp(low + .21*hand + h*span*.067, low + 13.*tangent, .283)
    rear1 = lerp(low - .152*arm + a*depth*.51, low - 11.5*tangent, .283)
    edge = [s, top0, top1, (feather(.053, .226), feather(.128, .519)),
            feather(.165, .373), (feather(.154, .653), feather(.225, .843)),
            feather(.268, .586), (feather(.291, 1.01), mid + .18*hand + h*span*.183, mid),
            (mid - .165*hand - h*.138*span, rear0, low),
            (rear1, end, root),
            (lerp(root - .32*arm, -12. + 11.j, .732), s + 8.5 + 10.73j, s), ()]
    return edge, band, hand


def taper(edge, data, k):
    # Stagger the two front feathers while the chord reverses. Directly
    # tweening both nicks can put the second one in front of the first.
    h = S(k, .0, .065) * (1. - S(k, .551, .966))
    if not h:
        return
    _, w, t, ch, _, _, _ = data
    b = 1j*unit(w + .35*ch - t)
    mid = edge[7][-1]
    span = mid - t
    z = max(.93, abs(dot(span, b))) * (1. - .215*k)

    def point(d, r):
        return t + d*span + r*z*b

    strip = [(point(.114, .16), point(.232, .34)), point(.303, .111),
             (point(.311, .441), point(.441, .535)), point(.503, .177),
             (point(.546, .617), edge[7][1], mid)]
    edge[3:8] = blend(edge[3:8], strip, h)


def paint(v, q, data, k):
    _, w, t, _, da, dh, _ = data
    edge, band, hand = folded(q, data)
    if k < 1.:
        edge0, band0 = extended(q, data)
        edge = blend(edge0, edge, k)
        band = blend(band0, band, k)
        taper(edge, data, k)

    rim = gull.perimeter(edge)
    v.path(rim, L)
    v.path(rim, L, 2.9)
    with v.at():
        v.clipshape(rim)
        # The secondary feathers cover the base of the primaries. Tint
        # below one continuous leading light, using the existing far blue.
        high, low = edge[1][-1], edge[8][-1]
        h = low - high
        panel = [high, *edge[2:9],
                 (low + .093*hand - .46*h, high + .081*hand + .29*h, high), ()]
        v.path(gull.perimeter(panel), gull.J, 0, .181*k*(.33 + .67*S(dh, 0., 29.)))
        v.path(gull.perimeter(band), C, 0, .88)

        # The dark cap rotates with the primaries, not the arm.
        ratio = .266 - .017*S(-da, 1., 15.)
        ratio += (.055 + .011*S(-da, 0., 20.)) * (1. - S(dh, .0, 14.))
        m = lerp(w + (t - w)*.675, t - ratio*hand, k)
        u = unit(lerp((t - w)/(abs(t - w) + .001), unit(hand), .684*k))
        c = 1j*u
        v.path(gull.perimeter([m + c*87. + 16.*u, m - c*87. - 16.*u,
                               t + u*32. - 87.*c, t + u*32. + 87.*c, ()]), N)


def install():
    old = gull.pen
    if getattr(old, '_shore80_wing', False):
        return

    @wraps(old)
    def pen(v, q, j, outline=False, bones=False):
        n = v.t * 60.
        if j != 1 or outline or bones or q.spread < .97 or not 2676.75 < n < 2794.6:
            return old(v, q, j, outline, bones)
        data = geometry(q)
        k = S(data[5], -18.4, .7) * (1. - S(n, 2793.8, 2794.6))
        if k <= .00001:
            return old(v, q, j)
        return paint(v, q, data, k)

    pen._shore80_wing = True
    gull.pen = pen
