"""Let the last red letter settle on the sheet before the first fold.

Use after the existing Moonlinen48 and Linen83 passes. Only the cues for
the two adjacent syllables in brine.lift change. The cloth, boat and ink
release all follow the native time, including every shutter sample.
"""
from functools import wraps

import brine
from paper import S


_EARLY = 5.0
_LATE = 3.0


class _Reading:
    def __init__(self, view, frame):
        self.view = view
        self.frame = frame

    def __getattr__(self, name):
        return getattr(self.view, name)

    def sing(self, key, x, y, size, ink, style, gap, start, stop, **options):
        if key == 'dsheet' and (start, stop) == (3, 4):
            options['lead'] += _EARLY / 60.
        elif key == 'dwarm' and (start, stop) == (0, 3):
            # The first character rises from below as the red ink folds
            # away. Rejoin its original resting position before f9480.
            lead = options['lead']
            wait = _LATE * (1. - S(self.frame, 9471., 9479.5))
            options['lead'] = (lead - wait / 60., lead, lead)
        return self.view.sing(key, x, y, size, ink, style, gap, start, stop, **options)


def install():
    prior = brine.lift
    if getattr(prior, '_sailread389', False):
        return

    @wraps(prior)
    def lift(v):
        frame = v.t * 60.
        if 9420.5 < frame < 9479.5:
            v = _Reading(v, frame)
        return prior(v)

    lift._sailread389 = True
    brine.lift = lift
