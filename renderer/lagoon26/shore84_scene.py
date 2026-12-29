"""Keep the tiny ferry on one side of the breaching whale's far flipper.

For KelpBlue03 through KelpRise02, after jetty. The frame of the bay and
the camera's parallax, waterline and focus remain in soundings.Channel.
"""
from functools import wraps

import voyage


def install():
    previous = voyage.ferry_moon
    if getattr(previous, '_shore84', False):
        return

    @wraps(previous)
    def crossing(v, u, h):
        f = v.t * 60.
        if f <= 10000.5 or f >= 10116.5:
            return previous(v, u, h)

        # Hold the foreground occlusion through the small opening between
        # the belly and the far fin. Both cuts are inside opaque paint.
        if f < 10028.6:
            return

        # A single registration for the far plate in the low camera.
        # Its .70 scale gives 22.4 x 11.9 at HD. Keep the original
        # current, roll, cabin reflections and wake on the same drawing.
        with v.at(32., 17.):
            return previous(v, u, h)

    crossing._shore84 = True
    voyage.ferry_moon = crossing
