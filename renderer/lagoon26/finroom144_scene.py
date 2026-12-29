"""Room for the daylight fluke before the train reaches the bay.

Append to Capstan03 and Packet55_07. Keep the spine and the moving
shore on their own clocks. Nothing is carried past the final lift.
"""
from functools import wraps
from kitecalf import Calf


def _ease(n, a, b):
    u = min(1., max(0., (n - a) / (b - a)))
    return u**3 * (10. + u * (6. * u - 15.))


def _clearance(n):
    if n <= 2573.6 or n >= 2621.3:
        return 0.
    # Slow the approach to the top. Release after the wings have
    # turned, while the camera is still pulling away. The extra glide
    # is less than two pixels at HD and avoids a second tip reversal.
    bend = 16. + 1.5 * _ease(n, 2591.5, 2605.5)
    return bend * _ease(n, 2573.6, 2589.2) * (1. - _ease(n, 2598.5, 2621.3))


def install():
    draw = Calf.draw
    if getattr(draw, '_finroom144', False):
        return

    @wraps(draw)
    def under_sky(m):
        dy = _clearance(m.v.t * 60.) if type(m) is Calf else 0.
        if not dy:
            return draw(m)
        with m.v.at(0., dy):
            return draw(m)

    under_sky._finroom144 = True
    Calf.draw = under_sky
