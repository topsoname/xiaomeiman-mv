"""A small echo of the smile at the sill, in the passing train window.

After seaglass261_pass on TrainGlass80_01, [2895,2940) at 60 fps.
The glass still carries both reflections, the moving light and the ink.
"""
from contextvars import ContextVar
from functools import lru_cache, wraps

from acting_curves import Curve
from noon46_answer import _corner
import seaglass261_pass as glass


# Time the tip of the actual curved stroke. The last part of the pen line
# covers more distance than the first, so ease its approach to the hold.
_TURN = Curve(2895.52, .0, 2897.62, .112, 2899.05, .241, 2901.74, .581,
              2903.4, .716, 2905.43, .827, 2907.62, .891, 2910.37, .865,
              2915.3, .762, 2918.5, .746, 2923., .638, 2928., .406,
              2934.22, .111, 2938.7, .0)
_AMOUNT = ContextVar('plateglass424', default=0.)


class _Passenger:
    """Only the passenger uses this cel. Leave baypose itself untouched."""
    def __init__(self, source):
        self._source = source

    def __getattr__(self, name):
        return getattr(self._source, name)

    @lru_cache(1)
    def _cel(self, t, amount):
        def paint(v, im):
            v.c.drawImage(im, 0., 0.)
            _corner(v, amount)
        return glass.b.matte(self._source.profile(t), paint)

    def profile(self, t):
        k = _AMOUNT.get()
        if k <= 0.:
            return self._source.profile(t)
        return self._cel(t, k)


def install():
    if getattr(glass.ride, '_plateglass424', False):
        return
    original = glass.ride

    @wraps(original)
    def ride(v, q, A, f):
        # Use the actual exposure time, including the unrounded album sample.
        token = _AMOUNT.set(_TURN(f))
        try:
            return original(v, q, A, f)
        finally:
            _AMOUNT.reset(token)

    ride._plateglass424 = True
    glass.bp = _Passenger(glass.bp)
    glass.ride = ride
