"""The missing photograph is number seven, not the girl's reflection.

Append after the current album pass on Trace78_02 through BoatPrint57_17.
Take E. Keep the light on the small print, eyes and cat on their own clocks.
"""
from functools import wraps

from paper import N, S
import rp_album as album


class _Imprint:
    """Follow the raking light across the lower margin, in paper coordinates."""

    def __init__(self, view, frame):
        self.view = view
        self.frame = frame

    def __getattr__(self, name):
        return getattr(self.view, name)

    def flower(self, x, y, radius, *args):
        if y == 395.:
            radius = 32. * S(self.frame, 5773.3, 5786.3)
            if not radius:
                return
        return self.view.flower(x, y, radius, *args)

    def line(self, x, y, right, bottom, ink, width, alpha):
        if y == bottom == 395. and ink == N:
            # At this height the edge of the reflection moves ~57 units/frame.
            # The signature belongs to the moving paper even after the tap.
            alpha = S(self.frame, 5777.85, 5786.5)
            x = max(x, min(right, right - (self.frame - 5780.2) * 56.75))
            if right <= x or not alpha:
                return
        return self.view.line(x, y, right, bottom, ink, width, alpha)

    def latin(self, text, x, y, size, ink, style, spacing, alpha):
        if text == '07':
            # Same typeface as the completed photograph at 190.9 seconds.
            alpha = S(self.frame, 5783.8, 5793.8)
            if not alpha:
                return
            size, style = 46., 'monob'
        return self.view.latin(text, x, y, size, ink, style, spacing, alpha)


def install(enabled=True):
    previous = album.stock
    if getattr(previous, '_dryplate263', False):
        if not enabled:
            album.stock = previous.__wrapped__
        return
    if not enabled:
        return

    @wraps(previous)
    def stock(v, t, u, weight=0.):
        frame = t * 60.
        # Begin before the old caption develops. At the end the sun has
        # already covered the number, before the next reel starts at 5900.
        if 5746.31 < frame < 5900.:
            v = _Imprint(v, frame)
        return previous(v, t, u, weight)

    stock._dryplate263 = True
    album.stock = stock
