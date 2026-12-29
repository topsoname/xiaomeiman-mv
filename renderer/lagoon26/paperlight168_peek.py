"""Keep a beat of bare glass, then bring the eyes up to the light.

Use on BoatPrint57_13 and BoatPrint57_14 after mackerel33.
This is the X take of the seventh-print peek.
"""
from functools import wraps
from paper import S
import mackerel33 as glass


def reflection_frame(n):
    # Raise the ears and eyes at one pace. Delay the return to the
    # original clock until the slight overshoot has already settled.
    q = 5788.06 + 1.108 * (n - 5796.18)
    return n + (q - n) * (1. - S(n, 5812.65, 5826.5))


def install(enabled=True):
    prior = glass.portrait
    if getattr(prior, '_paperlight168', False):
        if not enabled:
            glass.portrait = prior.__wrapped__
        return
    if not enabled:
        return

    @wraps(prior)
    def reflected(v, m, t, paper, sun, sight, life):
        n = 60. * t
        if 5789.5 < n < 5826.5:
            q = reflection_frame(n)
            if q < 5785.02:  # The ears are still below the mirror.
                return
            paper = glass.sample(q / 60.)[0]
        # The pupil target, light, actual paw and paper stay on the score.
        return prior(v, m, t, paper, sun, sight, life)

    reflected._paperlight168 = True
    glass.portrait = reflected
