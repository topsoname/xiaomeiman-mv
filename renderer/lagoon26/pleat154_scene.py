"""Keep the pin inside the picture on the way to the second hoop."""
from functools import wraps
import spool


def install():
    previous = spool.centre
    if getattr(previous, '_pleat154', False):
        return

    @wraps(previous)
    def centre(t):
        z = previous(t)
        u = (60. * t - 7210.) / 16.5
        if -1. < u < 1.:
            # The thread tip and the five petals share this point. Ease only
            # the outward excursion, with zero velocity and acceleration at
            # each join. Leave the approach to the hoop and the landing alone.
            return z - 27. * (1. - u * u) ** 3
        return z

    centre._pleat154 = True
    spool.centre = centre
