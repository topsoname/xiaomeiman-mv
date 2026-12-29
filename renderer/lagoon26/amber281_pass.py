"""Let the day-camera's gold pair become legible before the flash.

Append to V56 Frost70_04 and Frost70_05. Only the last glyph's entrance
is stretched. The original peak, downbeat and outgoing exposure are intact.
"""
from functools import wraps

import instamoment
from paper import S


class _Entrance:
    def __init__(self, view, early):
        self.view = view
        self.early = early

    def __getattr__(self, name):
        return getattr(self.view, name)

    def sing(self, key, x, y, size, ink, style, gap, start, *args, **kwargs):
        if key == 'second' and start == 6:
            first, last = kwargs['lead']
            kwargs['lead'] = (first, last + self.early)
        return self.view.sing(key, x, y, size, ink, style, gap, start, *args, **kwargs)


def install():
    original = instamoment.second
    if getattr(original, '_amber281', False):
        return

    @wraps(original)
    def second(view, t):
        f = 60. * t
        if 4191. < f < 4209.2:
            # Ease the advance away without reversing time. The original
            # size crest is at 4209.43, well before the lens lights up.
            early = (6.2 / 60.) * (1. - S(f, 4197.5, 4209.2))
            view = _Entrance(view, early)
        return original(view, t)

    second._amber281 = True
    instamoment.second = second
