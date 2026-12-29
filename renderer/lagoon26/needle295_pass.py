"""From the two tapes to one hoop. Append to Turn71_02 and PickCrimson01.

The hem clears the lower return first. The upper tips wait for her flower.
Both images sit behind the same oblique advancing edge, on opposite sides.
Both source poses and lyric clocks are read at their original times.
"""
from math import cos, exp, pi, radians, sin

import spool
import stitch_silk as silk
from indicate import turn, xy
from paper import C, L, N, P, R, S, ease, event, lerp, mix, pt, res
from stitch_silver import layer, mask, smooth_run
from stitch_stage import mount
from sunlace import fade

h = silk.h
_FIRST, _LAST = 7202.61, 7237.82
_STAND = 960. + 537.j
_DIRECTION = turn(159.2)


def _travel(f):
    q = res(f, _FIRST, _LAST)
    p = .237*S(q) + .763*smooth_run(q, .275)
    # Spend slightly more of the run under the moving fold. Hold the kitten
    # near the pin for the later, higher-contrast part of the movement.
    p += 1.177*(p*(1. - p))**2
    lift = sin(pi*p)
    return (lerp(_STAND, h.HOOP, p) - 9.7j*lift,
            lerp(411., h.RADIUS, p) - 8.5*lift)


def _edge(f):
    q = res(f, 7202.78, 7226.66)
    wash = S(q)
    advance = .36*res(q, .030/.278, .217/.278) + .64*wash
    return lerp(696., -712., advance), wash


def _glass(v, z, r, edge, wash):
    if wash <= 0.:
        v.dot(*xy(z), r, L)
        return
    with v.at(*xy(z)):
        v.disc(0., 0., r)
        layer(v, .0j, _DIRECTION,
              [(edge - 184., L), (edge - 72., mix(L, C, .446)),
               (edge + 9., mix(L, C, .72)), (edge + 134., P)])
        k = 204.*(1. - wash)
        # Same two oblique highlights as the resting hoop.
        for a, b, c, d in ((-422., -278., 98., -42.), (-137., -67., 309., 241.)):
            v.poly([(a + k, -488.), (b + k, -488.), (c + k, 491.), (d + k, 491.)],
                   C, 0., .25*wash)


def _tapes(v, t, z, r):
    f = t*60.
    stop = S(t, 120.082, 120.254)
    tape = S(f, 7205.04, 7215.22)
    # The lower run follows the clearing skirt. Waiting to close the upper
    # gap avoids cutting across the departing hair or the red hair clip.
    upper = 54. + 36.*S(f, 7212.3, 7219.91)
    lower = 54. + 12.*S(f, 7204.92, 7211.84) + 24.*S(f, 7211.68, 7215.44)
    length = .5*(upper + lower)
    radius = lerp(371., r + 4.5, stop)
    w = 27.*(1. - tape)
    ink = lerp(2.6, 9., stop)
    colour = mix(N, h.INK, stop)
    with v.at(*xy(z)):
        for mid, side in ((180., -1.), (0., 1.)):
            measure = t - spool.START - (.282 if side > 0. else .13)
            rock = 1.8 - .9*ease(res(t, spool.START, spool.ZERO))
            rock += 2.9*event(measure, .03, 2.21)
            mid += side*(rock*(1. - stop) + .5*(lower - upper))
            if 2.*w > ink:
                v.arc(0., 0., radius, mid - length, length*2., C, 2.*w)
                for edge in (radius - w, radius + w):
                    v.arc(0., 0., edge, mid - length, length*2., colour, ink)
            else:
                v.arc(0., 0., radius, mid - length, length*2., colour, 2.*w + ink)
            for sign in (-1., 1.):
                a = mid + length*sign
                pos = pt(0., 0., radius, a)
                if 2.*w > ink:
                    v.arc(*pos, w, a - (180. if sign < 0. else 0.), 180., colour, ink)
                v.dot(*pos, 10.*(1. - tape), R)
                v.dot(*pos, 4.*(1. - tape), C)
            if tape < .999:
                for j in range(-20, 21):
                    ang = mid + j*(length - 5.2)/20.
                    size = (34, 12, 16, 16, 12)[j % 5]*(1. - tape)
                    out = radius + w - 1.
                    v.line(*pt(0., 0., out - size, ang), *pt(0., 0., out, ang),
                           N, 3.75 if j % 5 == 0 else 2.15, 1. - tape)
        for j in range(69):
            phi = j*360./69
            lag = .137*(1. - cos(radians(phi + 37.)))
            seen = S(t, 120.147 + .43*lag, 120.372 + .556*lag)
            if seen > 0.:
                v.arc(0., 0., r + 24., phi, 2.56*seen, R, 4.43, seen)


def _departure(v, t, f, z, edge):
    words = 1. - S(t, 120.052, 120.173)
    if words > .0001:
        with fade(v, words):
            spool.words(v)
    amount = 1. - S(f, 7206.26, 7214.84)
    if amount <= .0001:
        return
    centre = lerp(_STAND, z, .183)
    with fade(v, amount):
        with v.at(*xy(centre), 1. - .072*S(f, 7205.4, 7216.74)):
            v.c.translate(*xy(-_STAND))
            spool.shade(v)
            spool.girl(v)
        if edge < 696.:
            mask(v, z, _DIRECTION, edge - 92., 92., False)


def _waiting(v, t, f, z, r, edge):
    u = t - h.ZERO
    # Translate the whole kitten, including the paw and collar. The chest
    # must end on the visible, moving hoop throughout the hand-off.
    amount = S(f, 7211.8, 7215.28)*(.177 + .823*S(f, 7210.58, 7224.25))
    if amount > .0001:
        # Use the distance still to run, not a second ease that would
        # accelerate her face again at the end of the slide.
        settle = (h.HOOP.real - z.real)/217.
        if settle > .91:
            settle = .91 + .18*(1. - exp(-((settle - .91)/.18)))
        shift, scale = 35.*settle, 1. - .069*settle
        dip = 3.1*(1. - S(t, 120.184, 120.522))
        with fade(v, amount):
            with v.at(*xy(z), r/h.RADIUS):
                v.disc(0., 0., h.RADIUS + .05)
                v.c.translate(shift, 0.)
                v.c.scale(scale, scale)
                v.c.translate(*xy(-h.HOOP))
                with v.at(0., dip):
                    h.bust(v, u)
                    h.mitten.outline(v, silk.paw.arm(u))
                with v.at(h.X(u), h.Y(u) + dip, h.SIZE):
                    g = h.expression(u)
                    c = h.cloth(g, u)
                    h.tails(v, c)
                    h.collar(v, c, .0j)
                    h.knot(v, c)
                    face = h.Head(g)
                    face.show(v, 8.23, False)
                    for a, b, d, w in h.tips(face):
                        h.stroke(v, a, b, d, w)
            if edge > -712.:
                mask(v, z, _DIRECTION, edge + 92., 92., True)
    h.jewels(v, u)


def _shot(v):
    t = v.t
    f = 60.*t
    u = t - h.ZERO
    z, r = _travel(f)
    edge, wash = _edge(f)
    v.all(C)
    spool.strand(v, t)
    if t >= 120.539:
        with v.at(*xy(z), r/h.RADIUS):
            v.c.translate(*xy(-h.HOOP))
            h.hoop(v, u)
    elif wash >= 1.:
        silk.field(v, t, z, r, 1.)
    else:
        _glass(v, z, r, edge, wash)
        _tapes(v, t, z, r)
    _departure(v, t, f, z, edge)
    _waiting(v, t, f, z, r, edge)
    spool.flower(v, t)
    h.labels(v, u)


def install():
    mount('needle295', _FIRST/60., _LAST/60., _shot)
