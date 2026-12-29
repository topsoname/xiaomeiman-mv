"""A brass pin and a quiet swing for the daytime dog.

Append after review6_wrist on the entrance and review6_woof on the exit.
The live view and print 2 both drive the tag by the exposed pose age.
There is no extra light after the dog starts to bark.
"""
from math import sin, cos
import breezy as b
import shibainu as dog
from paper import S
from acting_curves import Curve
from indicate import xy, turn

# Frame positions in the pose, before applying saltwind.exposure.
# A lifted paw, the first turn towards the leaf, the intake, the bark.
SWING = Curve(3633.4, -5.33, 3645., 3.87, 3658., -.79, 3673., .89,
              3686., -1.28, 3706., 3., 3717., 1.93, 3737.25, 13.51,
              3752.2, -2.89)
YAW = Curve(3635., .88, 3645., .93, 3656., .968, 3674., .937, 3690., .951,
            3705., .971, 3718., .943, 3735., .849, 3740., .868, 3752., .951)
DROP = Curve(3635., 44., 3645., 44.87, 3656., 43.82, 3672., 44., 3724., 44.,
             3735., 42.7, 3740., 43., 3748., 44.68, 3752., 44.51)
REFLECTION = Curve(3718., 0., 3725., .27, 3734., .84, 3742., 0.)

def pose(u):
    n = 60. * (u + b.T0)
    a, f = SWING(n), YAW(n)
    if n < 3638.:
        # Keep the existing clearance while the first toes round the rail.
        old = 7.7 * sin(5.1*u) * cos(1.45*u) + 2.2 * b.CALL(u-.064)
        if getattr(b, '_review6_wrist', False):
            old -= 10.6 * S(u, .212, .411) * (1. - S(u, .417, .652))
        d = 1. - S(n, 3633., 3638.)
        a += d * (old - a)
        f += d * (.937 + .057 * cos(u*7.23 - .33) - f)
    return a, f, DROP(n), REFLECTION(n)

def badge(u, v, z, coat):
    a, f, y, light = pose(u)
    bevel = -.23*a
    # The upper tip is at -39.4 on a plate of radius 40, drawn at 36.
    apex = turn(bevel) * (-35.46j) + y*1j
    with v.at(*xy(z), 1., a):
        v.line(.0, .0, *xy(apex), coat.line, 8.83)
        b.sparkle(v, .0, y, 36., bevel, f, coat)
        # Pin and link pass in front of the dark border of the plate.
        v.dot(0., 0., 6.49, coat.bead)
        v.line(.0, .24, *xy(apex + 2.17j), coat.bead, 4.63)
        v.curve([(-3.85, .26), (-4.1, -2.8, -1.89, -4.51, 1.25, -3.42),
                 (-1.24, -3., -2.06, -1.07, -3.85, .26)], coat.gleam, 0., .79)
        if light > .003:
            k = S(60. * (u + b.T0), 3720., 3743.)
            with v.at(.0, y, 1., bevel):
                v.star(-8.6 + 11.2*k, -4.8 + 5.52*k, 7.3 + 6.9*light,
                       coat.gleam, .923*light, -8. - .43*a, 1.08)

def install():
    if getattr(b, '_noon29_charm', False):
        return
    previous, almond = b.tag, dog.almond
    def day(u, v, z, c=b.DAY):
        if c is b.DAY and .105 < u < b.CLICK+.00001:
            return badge(u, v, z, c)
        return previous(u, v, z, c)
    def wink(v, s, k, target, style=dog.DAY, size=1.):
        # Close the narrow flash of orange under the far lid. The same
        # aperture, pupil and lash are drawn over this patch of cheek.
        if s > 0 and style is dog.DAY and k < .19 and 60.90 < v.t < 61.019:
            v.curve([(-49., 7.), (-34., -2.4, -12., -4.75, 22., -1.87),
                     (16., 6., -10., 12., -46., 9.), ()],
                    style.face, 0., S(k, .19, .117))
            if k < .13:
                v.curve([(28., -.92), (33., .77, 39., 3.87, 42., 5.8),
                         (46., -7.), (29., -7.), ()],
                        style.back, 0., S(k, .125, .034))
        return almond(v, s, k, target, style, size)
    b.tag, dog.almond = day, wink
    b._noon29_charm = True

    # A newly struck print must see the same stamped medal as the live dog.
    import sys, saltwind, prints, album, voyage_photos
    field = sys.modules.get('reelfield30')
    for fn in (saltwind.negative, prints.printglass, prints.masterpixels,
               prints.print_tile, album.negative, voyage_photos.memory,
               getattr(field, 'material', None)):
        if hasattr(fn, 'cache_clear'):
            fn.cache_clear()
