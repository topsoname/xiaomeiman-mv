"""Let the glass, and only the glass, carry the first two small impacts.
Install after bay7_scene, frames [6265, 6315). Reads the existing bottle
scale with symmetric positive weights. The scene clock never changes.
"""
from math import cos, floor, pi
from paper import S


def install():
    import bottlesong as scene
    if getattr(scene, '_conch43_settle', False):
        return
    drive = scene.scale

    def average(t, span):
        # Compensate the old half-sample hold and keep both phase and DC.
        p = 120.0 * t - 0.5
        lo = floor(p - span)
        total = mass = 0.0
        for i in range(lo, lo + 2 * int(span) + 3):
            u = abs(p - i) / span
            if u < 1.0:
                w = 1.0 + cos(pi * u)
                total += w * drive((i + 0.5) / 120.0)
                mass += w
        return total / mass

    def scale(t):
        if not 104.428 < t < 105.205:
            return drive(t)
        strength = S(t, 104.428, 104.48) * (1.0 - S(t, 105.156, 105.205))
        # Lighter response at the mouth than at the floor of the jar.
        lip = S(t, 104.837, 104.919) * (1.0 - S(t, 104.974, 105.049))
        y = ((1.0 - lip) * average(t, 6.72) + lip * average(t, 10.8))
        return drive(t) * (1.0 - strength) + strength * y

    scene.scale = scale
    scene._conch43_settle = True
