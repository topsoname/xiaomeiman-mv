"""Rolled enamel on the three small sunshades at the crossing.

Add after the existing V13 layers, including conch27_bellows and pupil34
where present. The clock, bulb, two reflections, glass and sign all keep
their original painters, pivots and timing.
"""
from contextvars import ContextVar
from functools import wraps
from math import radians, sin

import skia as sk
import lantern
from paper import C, N, S, mix, pulse, shape


def _band(crest, inside):
    # A symmetric cubic passes through the specified height at u=.5.
    # Put the underside and the lip on the same two meeting points.
    top = (-crest + 8.)/.75
    bottom = (-inside + 8.)/.75
    reach = 69. - .33*(crest-inside)
    return shape((-94., -32.), (-69., top, 69., top, 94., -32.),
                 (reach, bottom, -reach, bottom, -94., -32.), ())


# The lens pitch is 207, its seat radius 98. Leave 6.2 units between
# adjacent seats and lips even at full extension. No floating line ends.
_BOWL = _band(102.8, 80.32)
_FOLD = _band(102.8, 91.82)
_LIP = _band(102.8, 96.88)
_CAST = _band(100.8, 74.72)
_INACTIVE = ContextVar('shore66_inactive', default=False)


def _wash(v, path, points, colors, stops):
    brush = sk.Paint(AntiAlias=True)
    brush.setShader(sk.GradientShader.MakeLinear(points, colors, stops))
    v.c.drawPath(path, brush)


def _shade(v, inactive):
    t = v.t
    f = 60.*t
    # Let the red disk clear the metal before the sky catches the edge.
    if inactive:
        light = .142 + .858*S(f, 1425., 1435.6)*(1.-S(f, 1572.75, 1580.27))
        level, bounce = .924*light, 0.
    else:
        light = S(f, 1427., 1435.)*(1.-S(f, 1572.18, 1578.3))
        level, bounce = light, .92*(.38+.36*pulse(t))

    # The reflection follows the sky as the casing rocks on its hinge.
    drift = -92.*sin(radians(lantern.hinge(t)[1]))
    cool = mix(N, 0xff3b6388, .734*.93*level)
    steel = mix(N, 0xff6490b5, .507*.93*level)
    deep = mix(N, 0xff203555, .896*.93*level)
    pearl = mix(N, C, .982*level)
    blue = mix(N, 0xffd5ecff, .931*.93*level)
    lower = mix(N, 0xffd5ecff, .314*.93*level)
    dark = mix(N, 0xff08172d, .96)
    warm = mix(dark, 0xffa24840, .53*bounce)

    _wash(v, _BOWL, [(-98., -53.), (78., -49.)],
          [deep, warm, dark], [0., .385, 1.])
    if inactive:
        with v.at():
            v.disc(0., 0., 84.65)
            v.path(_CAST, 0xff091734, 0., .184*light)
    _wash(v, _FOLD, [(-105.+drift, -89.), (93.+drift, -83.)],
          [cool, steel, cool, deep, dark], [0., .301, .491, .769, 1.])
    _wash(v, _LIP, [(-98.+drift, -87.), (99.+drift, -79.)],
          [cool, blue, pearl, blue, lower, deep],
          [0., .164, .291, .52451, .838878, 1.])


def install():
    if getattr(lantern.visor, '_shore66', False):
        return
    glass, old = lantern.dark, lantern.visor

    @wraps(glass)
    def dark(v, y):
        state = _INACTIVE.set(True)
        try:
            return glass(v, y)
        finally:
            _INACTIVE.reset(state)

    @wraps(old)
    def visor(v, y):
        if not 1410. < v.t*60. < 1600.:
            return old(v, y)
        with v.at(0., y+12.):
            _shade(v, _INACTIVE.get())

    visor._shore66 = True
    lantern.dark, lantern.visor = dark, visor
