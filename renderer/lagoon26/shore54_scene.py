"""MackerelSky02: let the last gust reach the kitten as the cloud departs.

Append after shore34_glance + shore45_scene. Keep the original eye targets,
camera, cloud trajectory, rainfall and impact entirely on their own clocks.
"""
from dataclasses import replace
import drizzlemate as cat
from paper import S


def _gust(n, a, b, c, d):
    return S(n, a, b) * (1. - S(n, c, d))


def _catch(b, n):
    # The near ear turns first. At full stretch the tips rebound a little,
    # then relax into the existing exit pan. The bases remain on the skull.
    left = _gust(n, 2122.5, 2132., 2132., 2142.) - .169*_gust(n, 2136., 2144., 2144., 2153.)
    right = _gust(n, 2125., 2135., 2135., 2145.) - .19*_gust(n, 2140., 2146., 2146., 2156.)
    air = _gust(n, 2124., 2136.5, 2139., 2150.)

    # A short lean into the breeze, then lift the chin to follow the cloud.
    # Follow the original eye lead. Leave the lower body and tail at rest.
    dip = _gust(n, 2123., 2132., 2132., 2141.)
    lift = _gust(n, 2131., 2144., 2146., 2158.)
    turn = _gust(n, 2126., 2137., 2147., 2158.)
    look = _gust(n, 2135., 2147., 2147., 2158.)
    bank = _gust(n, 2132., 2144., 2146., 2158.)
    q = b.pose
    head = replace(q, near=q.near+6.48*left, far=q.far-6.43*right,
                   yaw=q.yaw+(3.72*turn+8.12*look),
                   pitch=q.pitch+(1.52*dip-6.64*lift),
                   roll=q.roll+(2.25*dip-4.62*bank),
                   wind=q.wind+.373*air, lean=q.lean+.324*air)
    center = b.center + complex(6.2*dip+6.56*bank, 3.56*dip-13.68*lift)

    # Brief slack, then a wave travels down each ribbon. The upper tip
    # stays beneath the low whisker as the face comes round.
    slack = _gust(n, 2120.5, 2128., 2129., 2136.5)
    upper = _gust(n, 2129., 2138., 2139.5, 2148.)
    lower = _gust(n, 2131., 2140., 2141., 2149.)
    return replace(b, pose=head, center=center,
                   angle=b.angle-1.72*air, short=b.short+.101*air,
                   breeze=b.breeze+(.385*slack-.643*upper),
                   slip=b.slip+(.083*slack-.927*lower))


def install():
    original = cat.at
    if getattr(original, '_shore54', False):
        return

    def at(t):
        p, b = original(t)
        n = 60.*t
        if 2120.5 < n < 2158.:
            return p, _catch(b, n)
        return p, b

    at._shore54 = True
    cat.at = at
    cat.ears.cache_clear()
