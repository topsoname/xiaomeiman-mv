"""Reflected light on the signal as it gives up the sun.

Add after SignalHood05. A disk passing the rim of the unlit glass
warms only the existing metal and pane. No extra flash or glass marks.
"""
from functools import wraps
import skia as sk
import lantern
from conch27_bellows import parts
from paper import S
from relay import tint


def _housing(v, extension, middle, hinge):
    # Match the painted enamel and side retainers, even when the top
    # light grows larger than the box. The suspension and sky stay cool.
    shape = sk.Path()

    def add(x, y, w, h, radius):
        rect = sk.Rect.MakeXYWH(x, y, w, h)
        shape.addRRect(sk.RRect.MakeRectXY(rect, radius, radius))

    add(-129.5, -129., 259., 258. + 414.*extension, 72.)
    for center, opened in ((0., 1.), (middle, hinge)):
        if opened <= .001:
            continue
        for side in (-1., 1.):
            x = side*(127. + 6.*opened)
            add(x - 6., center - 36.*opened, 12., 72.*opened, 4.)
    v.clipshape(shape)


def _return(v, extension):
    # Keep the light in the moving plane of the housing. Use projected
    # separation to time the reflection and its release from the middle
    # pane. The lens holding the cat's reflection is never reached.
    f = 60.*v.t
    if not 1570.44 < f < 1589.68:
        return
    (y, s, _, hinge), (lower, bottom, _, _) = parts(extension)
    scale = 1. - .621*S(v.t, 26.133, 26.791)
    r = lantern.sign(v.t)[1] / (lantern.Z*scale)
    gap = (y - 84.7*s - r)*lantern.Z*scale
    reach = min(75., lower - 99.*bottom - r - 2.)
    approach = .691*S(38.65 - gap, 0., 37.10) + .309*S(f, 1570.36, 1576.73)
    strength = .496*approach*(1. - S(-gap, 2.94, 63.51))
    if strength < .001 or reach <= 0.:
        return

    tints = (0xffffc688, 0xffffb26d, 0xffff9959, 0xffff784f, 0xffff6d53, 0xffff6d53)
    weights = (1., .815, .558, .277, .079, 0.)
    stops = (0., .063, .184, .386, .658, 1.)
    outer = r + reach
    colors = [tint(c, a) for c, a in zip(tints, weights)]
    positions = [(r + reach*t)/outer for t in stops]
    radial = sk.GradientShader.MakeRadial(
        (0., 0.), outer, [colors[0]] + colors, [0.] + positions)
    # Most of the light falls on the lip below the red lamp.
    weight = sk.GradientShader.MakeLinear(
        [(0., -34.), (0., r + .16*reach)],
        [tint(0xffffff, a) for a in (.522, .52 + .48*.522, 1.)],
        [0., .68, 1.])
    light = sk.Shaders.Blend(sk.BlendMode.kDstIn, radial, weight)
    paint = sk.Paint(AntiAlias=True, Alphaf=strength)
    paint.setShader(light)
    paint.setBlendMode(sk.BlendMode.kScreen)
    with v.at():
        _housing(v, extension, y, hinge)
        v.c.drawCircle(0., 0., outer, paint)


def install(enabled=True):
    case = lantern.case
    active = getattr(case, '_shorelight93', False)
    if not enabled:
        if active:
            lantern.case = case.__wrapped__
        return
    if active:
        return

    @wraps(case)
    def housing(v, k):
        result = case(v, k)
        _return(v, k)
        return result

    housing._shorelight93 = True
    lantern.case = housing
