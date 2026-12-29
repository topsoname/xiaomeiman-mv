"""Carry the solar gradient into the second lamp on the original ribs.

Optional after oa_scene. The old skin, caps, pendant, stamps and type
keep their original timing and geometry. No light outside the shade.
"""
from paper import S
from relay import pool, tint
import oa_dawn, chochin


def _shade(v, x, y, w, h):
    n = v.t*60.
    u = S(n, 9682.5, 9698.)
    a = (1. - S(n, 9673.5, 9698.)) * (1. - .39*u)
    # Retain the exact source inks while the solar rings change shape.
    oa_dawn.wall(v, x-w, y-h, x+w, y+h, [
        tint(0xfffff6d6, .81*a), tint(0xffffd07e, .54*a),
        tint(0xffffaf66, .947*a)], [0., .627, 1.])
    # As the face turns translucent, move the centre of illumination
    # up from the amber foot of the disc to the existing paper light.
    rise = S(n, 9682.5, 9694.5) * (1. - S(n, 9692., 9699.))
    pool(v, x, y+(.25-.26*u)*h, .939*w, .691*h, 0xffffe8ac, .532*rise)


def install():
    if getattr(chochin, '_shore64_sun', False):
        return
    disc = oa_dawn.disc
    skin = chochin.PaperLight.skin

    def before(v, x, y, r):
        if not (161.191 < v.t < 161.372):
            return disc(v, x, y, r)
        with v.at():
            v.disc(x, y, r-.3)
            _shade(v, x, y, r, r)

    def after(lamp, v, glow=1., ink=1., sun=0.):
        skin(lamp, v, glow, ink, sun)
        if lamp.j and 161.372 <= v.t < 9699./60.:
            with v.at():
                v.clipshape(lamp.smooth(.9985))
                _shade(v, 0., 0., lamp.a, lamp.b*lamp.q)

    oa_dawn.disc = before
    chochin.PaperLight.skin = after
    chochin._shore64_sun = True
