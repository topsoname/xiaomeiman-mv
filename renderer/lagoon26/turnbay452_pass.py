"""One last near arc of the cotton calf before the bay opens.

Append separately to DayFoam89_04 and Cirrus68_04. Keep the original
spine, flukes, breath, bank shadow and train. Design time is in source
frames at 60 Hz. The posture and the cloud edge stay on their own clocks.
"""
from functools import wraps
from acting_curves import Curve
import kitecalf as air
import upperbay as bay


# The pullback continues through the lift. The face stays readable on the
# approach, then leads the fluke down to the left as the carriage enters.
_NEAR = Curve(2573.4, 0., 2580., .146, 2587., .544, 2593., .856,
              2598.5, 1., 2602., .953, 2608., .687, 2616., .246, 2624.8, 0.)
_RISE = Curve(2573.7, 0., 2580., .34, 2588.7, 1., 2595., .689, 2603., 0.)
_DIVE = Curve(2594.6, 0., 2602., .199, 2607., .746, 2612., 1.,
              2617., .783, 2624.76, 0.)

# First give the pectoral some blue sky. The shoulders then come together
# around the passing body. The original bank also paints the calf's shade.
_FIN = Curve(2586., 0., 2591., .353, 2597., .959, 2599., 1.,
             2604., .841, 2610., .318, 2619., 0.)
# Let the downstream corner close first. Otherwise the fin tip reappears
# on its own over the far side of the scallop just after the dive.
_CORNER = Curve(2586., 0., 2591., .353, 2597., .959, 2599., 1.,
                2603., .54, 2608., -.039, 2613., 0.)
_WAKE = Curve(2586., 0., 2595., .441, 2603., .971, 2606., 1.,
              2614., .654, 2624.8, 0.)
_BOW = Curve(2590., 0., 2595., .124, 2601., .616, 2606.8, 1.,
             2612., .742, 2620., .10, 2624.7, 0.)


def _glide(n, current):
    if not 2573.4 < n < 2624.8:
        return current
    x, y, z, a = current
    k, e, d = _NEAR(n), _RISE(n), _DIVE(n)
    q = .269*k
    return (x + 424.*z*q + 9.*k + 7.*d,
            y + 163.*z*q - 3.2*e + 7.8*d,
            z*(1. + q),
            a + 4.88*e - 11.12*d)


def _opening(n, current):
    # Start after upperbay's wave-to-cloud overlap, preserving the cached
    # outline at u=0. The control points live in the original cloud space.
    if not 2586. < n < 2624.8:
        return current
    nodes = [list(row) for row in current]
    w, f, p = _WAKE(n), _FIN(n), _BOW(n)

    def move(row, pair, x, y):
        nodes[row][pair*2] += x
        nodes[row][pair*2+1] += y

    move(2, 2, -13.*p, 11.*p)
    move(3, 0, -23.*p, 15.*p)
    move(3, 1, -31.*p, 23.*p)
    move(3, 2, -29.*p, 43.*w)
    move(4, 0, 12.*w, 42.*w + 19.*f)
    move(4, 1, 28.*f, 17.*w + 64.*f)
    move(4, 2, 27.*f, 58.*_CORNER(n))
    move(5, 0, 11.*f, 26.*f)
    return tuple(tuple(row) for row in nodes)


def install():
    before, bank = air.posture, bay.mass
    if getattr(before, '_turnbay452', False):
        return

    @wraps(before)
    def posture(t):
        return _glide(t*60., before(t))

    @wraps(bank)
    def mass(u):
        return _opening((bay.U0 + u)*60., bank(u))

    posture._turnbay452 = True
    air.posture = posture
    bay.mass = mass
