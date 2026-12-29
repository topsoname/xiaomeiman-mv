"""A leaf on the breath. Append to Shorewind89_01 and Shorewind89_02.

Only the leading red leaf changes course. Its original blade, rib, stem,
ink and place behind the portrait all remain in gossamer56.
"""
from functools import wraps


# Uniform cubic B-spline controls every four frames, beginning at 3892.
# Each pose uses gossamer56's x, y, width, heading, bank, trailing bend.
# Keep the blade broad above the type. The stem settles a beat later
# than the point at the nose, then turns up well clear of the fringe.
_FLIGHT = (
    (-220,  127,  98,  19,  37,  .026),
    (-102,  154,  99,  15,  18,  .025),
    (  15,  178, 101,   7,  -6,  .019),
    ( 145,  180, 103,  -6, -36, -.011),
    ( 273,  154, 104, -17, -49, -.031),
    ( 400,  123, 105, -16, -29, -.045),
    ( 528,  111, 107,  -3,  -3, -.030),
    ( 646,  140, 111,  20,  23, -.012),
    ( 747,  232, 115,  38,  10,  .003),
    ( 832,  351, 120,  19,  -4,  .008),
    ( 881,  395, 125, -17,  23,  .006),
    ( 906,  387, 129, -24,  34,  .018),
    ( 910,  398, 132, -29,   8,  .017),
    ( 891,  429, 124, -84, -40, -.005),
    ( 886,  345, 109, -95, -69, -.033),
    ( 882,  233,  99, -86, -50, -.041),
    ( 906,  140,  94, -60, -11, -.039),
    ( 961,   83,  86, -38,  17, -.026),
    (1035,   53,  78, -23,  30, -.002),
    (1123,   29,  70, -18,  10,  .014),
    (1204,   -7,  63, -34, -17,  .021),
    (1284,  -56,  58, -47, -40,  .012),
    (1351, -114,  53, -53, -57, -.002),
    (1418, -168,  50, -45, -67, -.021),
    (1477, -218,  47, -33, -72, -.034),
)


def _flight(n):
    phase = (n - 3892.) / 4.
    i = int(phase)
    t = phase - i
    a = (1. - t)**3
    b = 4. - 6.*t*t + 3.*t**3
    c = 1. + 3.*t + 3.*t*t - 3.*t**3
    d = t**3
    return tuple((a*x + b*y + c*z + d*w)/6.
                 for x, y, z, w in zip(*_FLIGHT[i-1:i+3]))


def install():
    import gossamer56 as leaves
    prior = leaves.drift
    if getattr(prior, '_seabreeze433', False):
        return

    @wraps(prior)
    def drift(n, j, i):
        # Both the old and new leading leaf are off screen at both ends.
        if j == 0 and i == 7 and 3897. <= n < 3984.:
            return _flight(n)
        return prior(n, j, i)

    drift._seabreeze433 = True
    leaves.drift = drift
