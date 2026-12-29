"""Uncover the sleeping kitten from its ear, then its cheek, then its paws.

Append after shore72_scene on [9110,9120) and [9120,9130).
The original crescent and camera carry the kitten throughout.  At 9129.39
we hand back its original live cel before the first thread exposure.
"""
from functools import wraps
import skia as sk
import moonwake as moon
import shore72_scene as shore
import oa_cradle as light
from paper import P, C, S, mix, op, event


def _advance(f):
    # Bring just the near side of the gold wash ahead. Ease in and out of
    # a constant catch-up rate. Peak rate is < 1 even across the cut at 9120.
    t = max(0., min(1., (9129.39-f)/11.71))
    a = .20
    if t < a:
        s = t*t/(2.*a)
    elif t > 1.-a:
        s = 1.-a-(1.-t)**2/(2.*a)
    else:
        s = t-.5*a
    return 8.41*s/(1.-a)


def _gold(f, u):
    # Work in the tilted cel's own units. Source-atop preserves hairline
    # coverage. The red ends rise beside the ear without flashing first.
    base = S(u, .391, .593)
    advance = S(u+_advance(f)/60., .391, .593)-base
    gold = mix(P, C, .28*event(u, .333, .224))
    reach = 229.+235.*S(f, 9118.35, 9132.3)

    def tint(q):
        extra = (1.-q)*advance
        return op(mix(gold, C, .63*extra), 1.-base-extra)

    stops = [0.]+[1.-142.*(1.-i/8.)/reach for i in range(9)]
    colors = [tint(0.)]+[tint(S(i/8.)) for i in range(9)]
    wash = sk.Paint(AntiAlias=True)
    wash.setShader(sk.GradientShader.MakeRadial((-116., -178.), reach, colors, stops))
    wash.setBlendMode(sk.BlendMode.kSrcATop)
    return wash


def install():
    previous = shore._rise
    if getattr(previous, '_mooncradle441', False):
        return
    if not getattr(moon, '_shore72_scene', False):
        raise RuntimeError('Install mooncradle441_pass after shore72_scene')

    @wraps(previous)
    def uncover(v, m, hub, r, u):
        f = v.t*60.
        if not 9109.8 < f < 9129.39:
            return previous(v, m, hub, r, u)
        light.cradle(v, m, hub, r, u)
        lift = S(u, .205, .459)
        scale = .643+.357*S(u, .243, .544)
        high = shore._height(u, m, hub, r, scale, lift)
        # Let ear and scarf surface together. Return to the resting
        # angle before whiskers meet the closing crescent.
        tip = 16.35*(1.-S(f, 9113.67, 9122.51))
        with v.at():
            if high > .001:
                v.disc(hub.real, hub.imag, r-2.)
            with v.at(hub.real, hub.imag, r/371., m.roll):
                with v.at(0., high, scale, tip):
                    v.c.saveLayer(None, None)
                    try:
                        moon.cat.kit(v, m)
                        v.c.drawRect(sk.Rect.MakeLTRB(-444., -350., 444., 350.), _gold(f, u))
                    finally:
                        v.end()

    uncover._mooncradle441 = True
    shore._rise = uncover
