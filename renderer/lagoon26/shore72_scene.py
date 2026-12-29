"""The lower clock rim turns directly into the sleeping kitten's cushion.

Append to ns_scene+oa_scene on the two sides of f9120, after iridium35
when present. No extra cels, stars, exposure samples or lyric retiming.
"""
from functools import wraps
from math import pi, sin, sqrt

import skia as sk
import cradlemotion as k
import moonwake as moon
import oa_cradle as light
from paper import C, P, S, event, lerp, mix


def _height(u, m, hub, r, scale, lift):
    # Work in the cat's own tilted frame. The upper scarf tip is the first
    # point to meet the concave edge. Solve this intersection each exposure
    # while the crescent is still opening, so gold follows gold without a fade.
    if lift >= 1.:
        return 0.
    mid, rad = moon.shape_at(u, m, hub, r)
    tip = (66.-181.j)*scale - (mid-hub)*(371./r)/k.turn(m.roll)
    dy = sqrt(max(0., (rad*371./r)**2 - tip.real**2)) - tip.imag
    return (dy + 1.)*(1. - lift)


def _rise(v, m, hub, r, u):
    light.cradle(v, m, hub, r, u)
    lift = S(u, .205, .459)
    if lift <= 0.:
        return

    scale = .643 + .357*S(u, .243, .544)
    high = _height(u, m, hub, r, scale, lift)
    # Keep the original ink reveal. The head settles before the eyes and
    # curled paws have to read. The fine wire reaches its old pose on time.
    density = 1. - S(u, .391, .593)
    shade = mix(P, C, .28*event(u, .333, .224))
    ink = sk.ColorFilters.Blend((round(255.*density) << 24) + (shade & 0xffffff),
                                 sk.BlendMode.kSrcATop)
    with v.at():
        if high > .001:
            # Keep the moving matte off the antialiased outer rim.
            v.disc(hub.real, hub.imag, r-2.)
        with v.at(hub.real, hub.imag, r/371., m.roll):
            with v.at(0., high, scale):
                v.c.saveLayer(None, sk.Paint(AntiAlias=True, ColorFilter=ink))
                try:
                    moon.cat.kit(v, m)
                finally:
                    v.end()


def install():
    if getattr(moon, '_shore72_scene', False):
        return
    if not getattr(moon, '_oa_cradle', False):
        raise RuntimeError('shore72_scene requires oa_scene before it')
    travel, paint = moon.travel, moon.printkit

    @wraps(travel)
    def lead(u, m):
        z, r, p = travel(u, m)
        if .046 < u < .72:
            # Spend a little more of the horizontal pan on the empty moon.
            # Same velocity and position at both ends, unchanged zoom and tilt.
            p += .103*sin(pi*(u-.046)/(.72-.046))**2
            z = complex(lerp(960., m.hub.real, p), z.imag)
        return z, r, p

    @wraps(paint)
    def surface(v, m, hub, r, u):
        if .171 < u < .57:
            return _rise(v, m, hub, r, u)
        return paint(v, m, hub, r, u)

    moon.travel = lead
    moon.printkit = surface
    moon._shore72_scene = True
