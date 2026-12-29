"""Release the harbour from the two strokes of the viewfinder.

Append to EastBay54_01 and EastBay54_02. The lens, hand cels, foreground
and sun have independent clocks. Only the existing port layer opens sooner.
"""
from functools import wraps
from math import sin
from types import SimpleNamespace

import morningbay as bay
from paper import S, sk
from reflection import density


def _centre(y):
    # Time in frames, in water space. The lantern room leads the red cap by
    # less than a frame. Wait for the thumb to clear before exposing the hull.
    return (3309.38 + .9*(1. - S(y, 346., 378.)) + 2.83*S(y, 367., 473.)
            + 5.46*S(y, 470., 551.) + 2.53*S(y, 517., 643.))


_STOPS = tuple(_centre(310. + 343.*i/48.) for i in range(49))


def _port(v, u, f):
    # This is the actual daylight pier lighthouse in EastBay54_02. Its
    # existing projection also covers the preceding exposure in EastBay54_01.
    from lanternwalk28 import bench
    # The left side of the index finger is briefly clear of the lamp before
    # the knuckle covers it. Start the fade only on its outgoing side.
    clear = S(f, 3307.27, 3308.81)
    ink = [round(255.*clear*S(f, t-4.59, t+4.59)) << 24 | 0xffffff for t in _STOPS]
    fade = sk.GradientShader.MakeLinear([(697., 310.), (697., 653.)], ink)
    v.c.saveLayer(None, None)
    try:
        bench(v, u)
        bay.reflection(v, u, bay.sea.surf*.759)
        with v.at(674. + u*29., 592. + 3.12*sin(4.3*u), .476):
            bay.ferry(v, SimpleNamespace(ferry=(0., 0.), u=u))
        v.c.drawPaint(sk.Paint(Shader=fade, AntiAlias=True, BlendMode=sk.BlendMode.kDstIn))
    finally:
        v.c.restore()


def install(enabled=True):
    original = bay.water
    if not enabled:
        bay.water = getattr(original, '_gazeport130', original)
        return
    if hasattr(original, '_gazeport130'):
        return

    @wraps(original)
    def water(v, u, pan):
        f = 60.*v.t
        if not 3307.27 < f < 3326.64 or abs(v.t-u-55.034) >= .00001:
            return original(v, u, pan)

        # Keep morningbay.water's drawing order, including the live surface
        # passes added by jetty and solstice54. No second image of the port.
        d = bay.sea
        sx = 918. + 27.*(1. - pan)
        bay.front(v, u, d)
        with v.at(sx, 409., .63 + .37*pan):
            v.c.translate(-918., -409.)
            bay.sliver(v, u, d)
        with density(v, .35 + .65*S(u, -.092, .308)):
            bay.sparks(v, u, d)
        bay.morning_glints(v, v.t, sx)
        _port(v, u, f)
        bay.lighting(v, u)

    water._gazeport130 = original
    bay.water = water
