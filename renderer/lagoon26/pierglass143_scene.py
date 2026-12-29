"""Let the high sky follow the camera as the pier gives way to the whale.

Only the incoming sky pass is reprojected. The painter still chooses every
point, pulse, size and colour. Its old sky, moon orbit, water and foreground
retain their own transforms. Coordinates are in the film's 1920-wide space.
"""
from functools import wraps
from math import hypot

import soundings
import voyage
from paper import C, S


_OUTGOING = ((130., 60., 782., 508.),)
_LAST_LINE = ((294., 407., 689., 538.),)
_INCOMING = (1399, 89, 1850, 734)


class _Sky:
    def __init__(self, view, avoid):
        self.view = view
        self.t = view.t
        self.avoid = avoid
        c = soundings.Channel(self.t)
        # Give the more distant layer part of the camera's pan and tilt.
        # Resolve back to the unshifted painting before the flower rises.
        scale = .08 * (c.F / (soundings.F0 * .7) - 1.)
        self.dx = -113. * (1. - S(c.pan, -231., 6.)) - scale * c.center
        self.dy = -66. * (1. - S(c.horizon, 683., 851.)) - scale * c.horizon
        self.zoom = 1. + scale
        self.margin = 1. - S(self.t * 60., 9994., 10026.)
        self.exit = 1. - S(self.t * 60., 9964.81, 9974.8)
        # The shorter bottom line remains readable for four more frames.
        self.last = 1. - S(self.t * 60., 9969.1, 9976.8)

        # The amber key on the whale washes out one background flare as
        # it passes. Use the same tracked stripe as lead6_glint, before
        # its handoff to the plume. Restore the sky behind the silhouette.
        f = self.t * 60.
        self.wash = S(f, 10003., 10005.) * (1. - S(f, 10020., 10026.))
        if self.wash:
            import oa_crown
            m = voyage.swim_pose(None, self.t - soundings.CUT)
            station = -432. + 285. * S(self.t, 166.485, 167.274)
            self.key = oa_crown.span(m, station, .211 * (1. - S(self.t, 166.933, 167.27)))

    def _place(self, x, y, alpha):
        u, v = self.dx + x * self.zoom, self.dy + y * self.zoom
        # Fade the old crop edge. Do not reveal points behind the words
        # or bring back points hidden by the moon's original clearance.
        alpha *= 1. - self.margin * (1. - S(min(x, 1920. - x, y, 1080. - y), 0., 26.))
        before = voyage.room(x, y, self.avoid)
        after = voyage.room(u, v, self.avoid)
        if after < before:
            alpha *= after / before
        if self.exit > 0.:
            alpha *= 1. - self.exit * (1. - voyage.room(u, v, _OUTGOING))
        if self.last > 0.:
            alpha *= 1. - self.last * (1. - voyage.room(u, v, _LAST_LINE))
        return u, v, alpha

    def dot(self, x, y, r, colour, alpha):
        x, y, alpha = self._place(x, y, alpha)
        return self.view.dot(x, y, r, colour, alpha)

    def star(self, x, y, r, colour, alpha, *extra):
        x, y, alpha = self._place(x, y, alpha)
        if self.wash:
            distance = hypot(x - self.key[0], y - self.key[1])
            alpha *= 1. - self.wash * (1. - S(distance, 41., 144.))
        return self.view.star(x, y, r, colour, alpha, *extra)


def install():
    prior = voyage.night
    if getattr(prior, '_pierglass143', False):
        return

    @wraps(prior)
    def night(v, t, xshift=0, yshift=0, clr=C, amount=1, avoid=()):
        if 9940. < v.t * 60. < 10028. and avoid and avoid[0] == _INCOMING:
            v = _Sky(v, avoid)
        return prior(v, t, xshift, yshift, clr, amount, avoid)

    night._pierglass143 = True
    voyage.night = night
