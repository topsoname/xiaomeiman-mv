"""Keep a lane of blue between the distant ferry and the first near swell.

Append after the existing night spec. The passing wave changes in space,
before the foam, reflected marks and spray share its surface. The whole
right shoulder of the emergence and the boat's horizon are left alone.
"""
from functools import wraps

import numpy as np

import breakwater
from paper import S


def dip(n, x):
    """A gently lower west shoulder. Positions are in 1920-wide artwork units."""
    lift = 21. * S(n, 9967., 9977.) * (1. - S(n, 9977., 9988.8))
    # Travel with the advancing wave, rather than stick to the hull.
    left = np.clip((x - 24.) / 181., 0., 1.)
    right = np.clip((x - 484.) / 152., 0., 1.)
    gate = left * left * (3. - 2. * left) * (1. - right * right * (3. - 2. * right))
    return lift * gate * np.exp(-((x - 492. + 4. * (n - 9978.)) / 162.) ** 2)


def install():
    before = breakwater.Swell.__init__
    if getattr(before, '_bluegap385', False):
        return

    @wraps(before)
    def swell(self, ch):
        before(self, ch)
        n = ch.t * 60.
        if not self.live or not 9967. < n < 9988.8:
            return
        dy = dip(n, self.x)
        self.crest += dy
        self.white += dy
        self.blue += dy

    swell._bluegap385 = True
    breakwater.Swell.__init__ = swell
