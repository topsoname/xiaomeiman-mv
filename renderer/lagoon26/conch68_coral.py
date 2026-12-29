"""Keep the puppy's final accent red as the day print gives way to amber.
Add after LookingLeaf01, use [3735,3765). No new movement or timing cues.
"""
from copy import copy
import singalong
from paper import S, mix

_RED = 0xfff14934       # current singalong.words accent
_CINNABAR = 0xffd62d23  # the following sunbranch.lyrics accent


def _color(t, fixed=False):
    n = 60. * t
    if n <= 3734.5 or n >= 3764.5:
        return _RED
    # Mirror turnleaf.background's cream-to-yellow curve. Ease in and out
    # inside the existing near-transparent exposures at the reel boundaries.
    yellow = 1. if fixed else S(t, 62.049, 62.818)
    gain = S(n, 3734.5, 3737.5) * (1. - S(n, 3761., 3764.5))
    return mix(_RED, _CINNABAR, yellow * gain)


def _install(fixed):
    old = singalong.words
    if hasattr(old, '_conch68'):
        if old._conch68 == fixed:
            return
        raise RuntimeError('Select one accent at a time')
    def words(v, u):
        ink = _color(v.t, fixed)
        if ink == _RED:
            return old(v, u)
        proxy = copy(v)
        def sing(key, x, y, size, color, *layout, **timing):
            if key == 'pup' and color == _RED:
                color = ink
            return v.sing(key, x, y, size, color, *layout, **timing)
        proxy.sing = sing
        return old(proxy, u)
    words._conch68 = fixed
    singalong.words = words


def install():
    _install(False)
