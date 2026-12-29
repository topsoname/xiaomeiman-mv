"""A local shutter flash and a separate, slower development of the sky.

Install after starlift27 on the two sides of frame 4230. The key exposure,
the little marks above the finger, the flower and the writing keep their
own original clocks.
"""
from paper import N, C, S, res, lerp, mix, op, sk, WH, pm
from indicate import xy
from acting_curves import Curve
from breezy import breath
from relay import pool
import lark27 as arc
import instamoment as im
import flutter6_sky as sky
import petalcatch as cat


# Retain the eight colours of the travelling wash in lark27. Schedule
# the glass, the open space and the far margin separately in luma so
# they do not all arrive at cream on the same exposure.
_INKS = (N, 0xff1a2d53, 0xff203d78, 0xff426ac3, 0xff6894e0, 0xffa8cbed, 0xffe0eafa, C)
_LIGHT = tuple(sum(((c >> j) & 255)*v for j, v in ((16, .2126), (8, .7152), (0, .0722)))
               for c in _INKS)


def _timing(a,b,c,d,e,f,g):
    return Curve(4216.68, _LIGHT[0], 4220,a, 4224,b, 4228,c, 4232,d,
                 4236,e, 4240,f, 4244,g, 4248.24, _LIGHT[-1])


_FAR = _timing(45,70,98,129,161,193,225)
_MID = _timing(49,81,111,139,166,197,229)
_GLASS = _timing(52,96,132,159,187,217,241)


def _ink(q):
    for j, right in enumerate(_LIGHT[1:]):
        if q <= right:
            return mix(_INKS[j], _INKS[j+1], res(q, _LIGHT[j], right))
    return C


def _wash(v, t, z):
    n = 60.*t
    a, b, c = _FAR(n), _MID(n), _GLASS(n)
    palette = [_ink(y) for y in (c, lerp(c,b,.317), b, lerp(b,a,.783), a)]
    paint = sk.Paint(AntiAlias=True)
    paint.setShader(sk.GradientShader.MakeRadial(xy(z), 1600., palette, [.0,.314,.616,.941,1.]))
    v.c.drawPaint(paint)


def _camera(v, t, z):
    glass = 1. - S(t,70.384,70.583)
    if glass < .0001:
        return
    rim = 1. - S(t,70.351,70.547)
    x, y, r = im.frame(t)
    # Lose the frame corners first. The shutter remains visible in the
    # middle of the light as the flower leaves its reflection.
    v.c.saveLayer(None, None)
    im.portrait(v,t)
    im.timer(v,t,x,y,r)
    im.corners(v,x,y,2.*r+24.,2.*r+24.,C,79.,4.62)
    paint = sk.Paint(AntiAlias=True, BlendMode=sk.BlendMode.kDstIn)
    paint.setShader(sk.GradientShader.MakeRadial(xy(z), 519.,
                    [op(C,glass), op(C,glass*.731+rim*.269), op(C,rim)],
                    [.0,.52,1.]))
    v.c.drawPaint(paint)
    v.c.restore()


def _flash(v, t, z):
    phase = breath(t,70.34,70.485,70.732)
    if phase > .001:
        q = arc.gate(t)[0]
        lift = S(t,70.410,70.59)
        r = (46.+998.*S(t,70.344,70.656))*(1.-lift*.397)
        a = .894*phase*(1.-lift*.155)
        h = .429*breath(t,70.404,70.545,70.738)*(1.-.15*S(t,70.51,70.704))
        im.glow(v,*xy(lerp(z,q,.723*lift)),r,a,0xffffeed5)
        pool(v,*xy(z),281.,271.,C,.456*phase)
        pool(v,*xy(q),362.,347.,0xffffe8be,h)
    snap = breath(t,70.342,70.426,70.551)
    if snap > .001:
        v.star(*xy(z),119.*snap,C,snap**.436,18.*(t-70.),1.04)


def _air(v, t, amount):
    x, y, r = sky.frame(t)
    if t >= 70.778:
        # Once the matte has cleared, match the incoming cel directly.
        with v.at():
            v.disc(x,y,r)
            cat.backdrop(v)
        return
    # Even when fully exposed, isolate the sky while its sides develop.
    # This prevents the matte from touching any ink lower in the stack.
    v.c.saveLayer(None,pm(WH,amount))
    with v.at():
        v.disc(x,y,r)
        cat.backdrop(v)
    near = S(t,70.632,70.769)
    edge = S(t,70.656,70.777)
    paint = sk.Paint(AntiAlias=True, BlendMode=sk.BlendMode.kDstIn)
    paint.setShader(sk.GradientShader.MakeRadial((x,y), r,
        [C, op(C,.9+.1*near), op(C,.406+.594*near), op(C,edge)],
        [.0,.45,.785,.994]))
    v.c.drawPaint(paint)
    v.c.restore()


def _kitten(v, t):
    paw = S(t,70.502,70.674)
    if paw < .0001:
        return
    cloud = S(t,70.541,70.748)
    # Give the kitten priority without letting the clouds show through
    # the paw. Keep a single opaque foreground inside the developing image.
    with im.bay.wash(v,paw):
        if cloud > .0001:
            _air(v,t,min(1.,cloud/paw))
        cat.reach(v)


def _develop(v, t):
    z = arc.ray(t)[0]
    _wash(v,t,z)
    _camera(v,t,z)
    _flash(v,t,z)
    ink = 1.-S(t,70.394,70.516)
    if ink > .0:
        with im.bay.wash(v,ink):
            im.second(v,t)
    _kitten(v,t)
    arc.cast(v,t)


def install():
    before = im.passing
    if getattr(before, '_shore46', False):
        return
    def passing(v):
        if arc.BEGIN < v.t < arc.END:
            return _develop(v,v.t)
        return before(v)
    passing._shore46 = True
    im.passing = passing
