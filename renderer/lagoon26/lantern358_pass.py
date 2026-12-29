"""Let the last negative see the same lamp before the six prints open.

Append to the V63/64 specs for the ten-frame pickups starting 5460, 5470
and 5480. Only the original image rectangles receive the lamp falloff.
The stock, sprockets, transport, numbered margin and timing are untouched.
"""
from functools import wraps
import sys

from paper import N, S, op, rect4, sk
import daystrip as gate

_IN = 91.035 * 60.
_HANDOFF = 91.274 * 60.
_OUT = 5489.63
_HALF = 360.


def _aperture(v, offset, x=0., edge=None):
    f = v.t * 60.
    # The old lamp already lights the leading edge of the approaching
    # frame. Let the last part of the aperture lead it by a little too.
    lead = .114 * S(f, 5463., 5468.45) * (1. - S(f, 5469.24, 5478.6))
    d = abs(offset - lead)
    shade = .379 * S(d, .19, 1.065) + .048 * S(d, .923, 1.97)
    shade *= .84 * S(f, _IN, _HANDOFF) * (1. - S(f, 5484.1, _OUT))
    if shade < .0018:
        return

    # The film clears the lower rail first on the departing side. Lift
    # that lip with the same light as the stock, so 05's white wave flows
    # into the paper. On the incoming side the sun catches the top first.
    if offset < 0.:
        skew = 0.
        release = shade * (1. - S(f, 5476.86, 5490.52))
        foot = S(f, 5472.81, 5478.80)
        values = [release * (1. - foot*S(j*30.-_HALF, 71., 222.)) for j in range(25)]
    else:
        slope = .35
        skew = slope * _HALF
        values = [shade * (1. - S(f-4.92*(j/24.-.5)*(1.+slope), 5476.86, 5490.52))
                  for j in range(25)]
    a, b = (x-skew, -_HALF), (x+skew, _HALF)
    if max(values) < .0018:
        return
    for coverage, blend in ((.64, sk.BlendMode.kSrcOver), (.36, sk.BlendMode.kMultiply)):
        colors = [op(N, 1.-(1.-alpha)**coverage) for alpha in values]
        p = sk.Paint(AntiAlias=True)
        p.setShader(sk.GradientShader.MakeLinear([a, b], colors))
        p.setBlendMode(blend)
        if edge is not None:
            v.c.drawPath(edge, p)
        else:
            v.c.drawRect(rect4(-_HALF, -_HALF, 720., 720.), p)


def install():
    original = gate.snapshot
    if getattr(original, '_lantern358', False):
        return

    @wraps(original)
    def exposed(v, i, *args, **kwargs):
        original(v, i, *args, **kwargs)
        if _IN < v.t*60. < _OUT:
            # The same image call occurs in the throat and inside the
            # loose mount. The first photo wraps to the right of number 6.
            phase = gate.film(v.t)[0]
            _aperture(v, (i-phase+3.)%6.-3.)

    exposed._lantern358 = True
    gate.snapshot = exposed

    # Bent portions of the Blender transport have their own UV mesh.
    # Obey that live print boundary until the stock has gone completely flat.
    ribbon = sys.modules.get('reelfield30')
    if ribbon is not None:
        lamp = ribbon.lantern

        @wraps(lamp)
        def curved(v, sheet, i, t, phase, x, edge):
            if _IN < t*60. < gate.READY*60.:
                _aperture(v, i-phase, x, edge)
            return lamp(v, sheet, i, t, phase, x, edge)

        ribbon.lantern = curved
