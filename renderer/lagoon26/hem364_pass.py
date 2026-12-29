"""Take M. Soften only the daylight reflected beneath the three low skirt folds.

Append to the daytime pier stack, after shortpile38 and any 207/293 treatment.
The opening exposure and the change to close light keep their own envelopes.
"""
from contextvars import ContextVar
from functools import lru_cache, wraps
import numpy as np


def _ease(x, a, b):
    u = np.clip((x - a) / (b - a), 0., 1.)
    return u * u * (3. - 2. * u)


@lru_cache(1)
def _falloff():
    # Original 1024-pixel pier cel, before the camera moves. The bottom of
    # the palm is at 957. These folds hang down across the wooden apron.
    y, x = np.ogrid[965.:1080., 104.:658.]

    def fold(center, radius):
        return np.exp(-((x - center) / radius) ** 2)

    # The shadow is deepest in a turned-in pleat. The raised central
    # scallop and the two outside turns keep a little of the ocean.
    low = _ease(y, 970., 1065.)
    recess = .40 * fold(273., 23.) + .37 * fold(346., 26.) + .44 * fold(458., 21.)
    lifted = .195 * fold(411., 35.) + .065 * fold(193., 20.) + .036 * fold(552., 26.)
    keep = np.minimum(1., (.82 - .728 * low) * (1. - recess) + lifted)
    band = _ease(y, 965., 995.) * (1. - _ease(y, 1064., 1068.))
    band = band * _ease(x, 161., 197.) * (1. - _ease(x, 590., 646.))
    return (1. + (keep - 1.) * band).astype('f')


def _hem(alpha):
    # Alter only the reflected strip from shortpile38, which starts at y=758.
    # Feather the outside of the blue wash while keeping the navy ink intact.
    result = alpha.copy()
    strip = result[965-758:1080-758, 104:658]
    # Leave the opaque lining alone, including the two ivory braids.
    lower = alpha[974-758:1089-758, 104:658]
    coverage = 1. - (1. - _falloff()) * np.clip((248. - lower.astype('f')) / 244., 0., 1.)
    fringe = (1. - strip / 255.).astype('f')
    strip[:] = np.rint(strip * (coverage * (1. - .82 * (1. - coverage) * fringe)))
    return result


def install():
    # Resolve these only after seagrass26 has fitted the daytime tail.
    import shortpile38 as bounce
    import wakeglint as light
    previous, original = light.details, bounce.skin
    if getattr(original, '_hem364', False):
        return
    active = ContextVar('hem364_day', default=False)

    @wraps(previous)
    def details(v, *args, **kwargs):
        if not 3320.0 < v.t * 60. < 3436.0:
            return previous(v, *args, **kwargs)
        token = active.set(True)
        try:
            return previous(v, *args, **kwargs)
        finally:
            active.reset(token)

    @wraps(original)
    def reflected(alpha):
        # Only this module's own daylight wash uses the 442-row alpha plane.
        if active.get() and alpha.shape == (442, 1024):
            alpha = _hem(alpha)
        return original(alpha)

    reflected._hem364 = True
    light.details, bounce.skin = details, reflected
