"""The last drop. Settle the jar without touching the independent camera motion."""
from math import cos, floor, pi
from paper import S


def install():
    import bottlesong as jar
    if getattr(jar, '_conch47_after', False):
        return
    drive = jar.scale

    def scale(t):
        if not 106.002 < t < 106.497:
            return drive(t)
        # Each 120 Hz value occupies its own bin. Center the impulse response
        # on the true bin centers, in phase with the earlier glass exposure.
        p = t * 120. - .5
        span = 6.72
        lo = floor(p - span)
        total = mass = 0.
        for i in range(lo, lo + 15):
            u = abs(p - i) / span
            if u < 1.:
                w = 1. + cos(pi * u)
                total += w * drive((i + .5) / 120.)
                mass += w
        a = S(t, 106.002, 106.039) * (1. - S(t, 106.453, 106.497))
        return drive(t) * (1. - a) + total / mass * a

    jar.scale = scale
    jar._conch47_after = True
