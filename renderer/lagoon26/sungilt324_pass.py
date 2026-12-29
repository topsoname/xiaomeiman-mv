"""Raking sunlight on the satin impression, before the smile.
Append to Trace78_01 after littlemark252. No change to the actor or the stamp.
"""
from functools import wraps

import littlemark252 as mark
from paper import S, op, sk
from rp_tint import gradient


# The cream in the centre and the apricot shoulder return the two warm
# panels of the sheet. Foil catches the cool sky on the unlit side.
_SPECTRUM = (
    (0xffffbf67, .524), (0xffffd584, .58), (0xffffe192, .68),
    (0xffffedb9, .78), (0xffffdaad, .71), (0xffffcd76, .42),
    (0xffc9e0ff, .17),
)
_STOPS = (0., .207, .395, .548, .630, .806, 1.)


def sunlight(v, t):
    f = t * 60.
    if not 5704.25 < f < 5742.:
        return
    # Keep the exact impression and deformation from littlemark252. Move
    # the reflected window in lockstep with rp_lustre.back on the paper.
    p = mark.artwork(.548, .472, .432, -17.)
    x = 1090. + 338. * S(t, 94.862, 95.634) - 82. + 140. * .363
    y = 532. + 75. * .363
    a = S(f, 5704.25, 5714.8) * (1. - S(f, 5728.7, 5742.))
    # Leave the original unlit bevel in shadow. At the smallest toe this
    # keeps a sliver of blue paper visible on the projected master.
    face = sk.Path(p)
    face.offset(-.77, -1.23)
    with v.at():
        v.clipshape(face)
        gradient(v, (x - 145., y - 77.68), (x + 115., y + 61.61),
                 [op(c, w * a) for c, w in _SPECTRUM], _STOPS, p)


def install():
    previous = mark.paint
    if getattr(previous, '_sungilt324', False):
        return

    @wraps(previous)
    def expose(v, t):
        # Underpaint only. The pre-existing silver rim, original moving
        # glint and the recess between each toe and the pad stay on top.
        sunlight(v, t)
        return previous(v, t)

    expose._sungilt324 = True
    mark.paint = expose
