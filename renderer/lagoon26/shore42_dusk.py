"""Moonlight reaches the two faces just in time to read the shared blink.

Place after nightquay + harbor6_cut + noon17_share. Reuse the moon centre,
existing portrait shadow, ferry, spray, deck lights and every camera mark.
"""
from functools import wraps
from paper import S, sk
from relay import tint
import harbor6_album as album
import harbor


def moonward(v, start, finish, colors):
    # The portrait is still easing out of the locket. Take the lamp into
    # that space, so the first light finds the kitten before her shoulder.
    t = v.t
    z, _ = album.disc(t)
    ease_out = 1. - S(t, 127.918, 128.39)
    anchor = 1396. + 1096.j
    light = anchor + (z - anchor - 56. * ease_out) / (1. + .028 * ease_out)
    shadow = 1. - S(t, 127.956, 128.329)
    # Account for the silhouette's own fade. Easing only the shadow
    # would compound both ramps and make the eyes pop into view.
    opacity = S(t, 127.919, 128.047)
    target = S(t, 127.886, 128.188)
    wanted = max(0., target - opacity * (1. - shadow))
    amount = min(shadow, wanted / (opacity + .035 * (1. - opacity)))
    key = .82 * amount / max(1e-5, shadow)
    a, b = .358, .781
    stops = [0.] + [a + (b - a) * i / 10 for i in range(11)] + [1.]
    weights = [tint(0xffffffff, 1. - key * (1. - S(d, a, b))) for d in stops]
    base = sk.GradientShader.MakeLinear([album.xy(start), album.xy(finish)], colors)
    mask = sk.GradientShader.MakeRadial(album.xy(light), 920., weights, stops)
    # Keep the legacy plate's nearly transparent left margin out of
    # the light, including the area just beyond the water bottle.
    edge = sk.GradientShader.MakeLinear([(1008., 0.), (1024., 0.)],
                                        [0xffffffff, 0x00ffffff])
    mask = sk.Shaders.Blend(sk.BlendMode.kSrcOver, mask, edge)
    paint = sk.Paint(BlendMode=sk.BlendMode.kSrcATop)
    paint.setShader(sk.Shaders.Blend(sk.BlendMode.kDstIn, base, mask))
    v.c.drawPaint(paint)


def install():
    prior = album.gradient
    if getattr(prior, '_shore42', False):
        return
    ferry = harbor.ferry

    @wraps(prior)
    def shade(v, x, y, colors, spots=None, mode=sk.BlendMode.kSrcOver):
        if (127.919 < v.t < 128.329 and x == 914. + 186.j and y == 1352. + 1046.j
                and spots is None and mode == sk.BlendMode.kSrcATop):
            return moonward(v, x, y, colors)
        return prior(v, x, y, colors, spots, mode)

    @wraps(ferry)
    def crossing(v, q):
        # Keep the rising wake and hull in the cool dusk just a few
        # frames longer. The mast and its lamp clear the veil first.
        t = v.t
        density = .443 * S(t, 127.797, 127.914) * (1. - S(t, 128.009, 128.327))
        if density <= .002:
            return ferry(v, q)
        with v.at():
            v.clip(-273., -181., 461., 281.)
            with album.fade(v, 1.):
                ferry(v, q)
                top = tint(0xff304d7b, density * (1. - S(t, 127.976, 128.084)))
                water = tint(0xff304d7b, density)
                prior(v, -140.j, 20.j, [top, top, water, water],
                      [.0, .13, .52, 1.], mode=sk.BlendMode.kSrcATop)

    shade._shore42 = True
    album.gradient = shade
    harbor.ferry = crossing
