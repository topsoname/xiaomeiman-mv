"""Carry the last red mark with the folding linen, then let the new line lead.

Append to V56 Sailflower66_01 and Sailflower66_02. The first three marks,
embroidered flower, sail, cat and incoming words retain their own timing.
"""
from functools import wraps
from math import sqrt

import linen
from paper import S


class _LastMark:
    def __init__(self, view, sheet):
        self.view = view
        self.sheet = sheet

    def __getattr__(self, name):
        return getattr(self.view, name)

    def sing(self, key, x, y, size, ink, style, gap, start, *args, **kwargs):
        v = self.view
        if key != 'dsheet' or start != 3:
            return v.sing(key, x, y, size, ink, style, gap, start, *args, **kwargs)

        # The second hinge starts from rest. Its angle grows quadratically,
        # so use its square root to track the crease through the handover.
        bend = sqrt(self.sheet.b)
        opacity = min(kwargs['a'], 1. - S(bend, .105, .628))
        if opacity < .0001:
            return
        kwargs['a'] = opacity
        # Keep the printed centre and tilt. Let the mark recede with the
        # real panel instead of compressing one axis to rush its exit.
        scale = min(1., self.sheet.scale / .900)
        with v.at(0., 0., 1. + (scale - 1.) * S(bend, .05, .25)):
            return v.sing(key, x, y, size, ink, style, gap, start, *args, **kwargs)


def install():
    original = linen.typeface
    if getattr(original, '_selvage282', False):
        return

    @wraps(original)
    def typeface(view, panel, t, *args, **kwargs):
        if 9465.5 < view.t * 60. < 9479.5 and hasattr(panel, 'b'):
            view = _LastMark(view, panel)
        return original(view, panel, t, *args, **kwargs)

    typeface._selvage282 = True
    linen.typeface = typeface
