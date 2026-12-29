"""Pass between the open wooden shutters without compositing the town over them.

Append to the existing tidalchart chain. Only the last foreground exposure
changes. The aperture, camera motion, projected moon and distant lights keep
the original stage coordinates and drawing.
"""
from functools import wraps

import portlight
import tidalchart
from paper import S, sk
from softstop26 import e


class _Foreground:
    def __init__(self, panel):
        self._panel = panel

    def __getattr__(self, key):
        return getattr(self._panel, key)

    def frame(self, v, *args):
        t = self._panel.t
        f = 60. * t
        k = S(t, 135.481, 136.135)
        # As the near plane passes the lens, soften the wood instead of
        # seeing the far shore through the slats.
        blur = 3.78 * k + 10.5 * S(f, 8146., 8179.)
        loss = (22. * k + 69. * e(t, 135.537, 135.856, 136.305))
        opacity = round(255. - loss * (1. - S(f, 8136., 8159.)))
        p = sk.Paint(Alpha=opacity)
        p.setImageFilter(sk.ImageFilters.Blur(blur, blur, sk.TileMode.kDecal))
        v.c.saveLayer(None, p)
        try:
            # Reuse the original hinged wood, handles, light spill and jamb.
            # Skip only Wood.frame's previous blur/opacity pass.
            super(tidalchart.Wood, self._panel).frame(v, *args)
        finally:
            v.end()


def install():
    prior = portlight.design
    if getattr(prior, '_moonwind186', False):
        return

    @wraps(prior)
    def design(t, i):
        panel, expose, lift = prior(t, i)
        f = 60. * t
        if (i in (2, 3) and 8136. < f < 8184.
                and isinstance(panel, tidalchart.Wood)):
            # At 8179 the right leaf is gone. The last soft left edge
            # crosses the gate at 8180, then clears before the next pose.
            return _Foreground(panel), expose, S(f, 8179., 8184.)
        return panel, expose, lift

    design._moonwind186 = True
    portlight.design = design
