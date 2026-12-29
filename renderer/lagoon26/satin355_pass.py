"""Near-side sailor facing for the V-to-profile turn, Memory84_01 through _03.
Install after cuffed26. The hand, the two braid paths and the camera are original.
"""
import skia as sk
import cuffed26 as cloth


def _facing(v, u):
    # Work in the moving blouse, before either cream band. The front corner
    # follows the near sleeve fold's L402 806 -> L597 901 endpoint. Keep the
    # end inside the facing until that fold turns under the lapel.
    dx, dy = 370. * u, 250. * u
    inset = max(0., 53. - 165. * u)
    tuck = .5 + 13. * cloth.S(u, .382, .408) - inset
    x, y = 402. + 195. * u + tuck, 806. + 95. * u + tuck
    facing = cloth.polygon([(280. + dx, 716. + dy), (300. + dx, 696. + dy),
                            (x + 10., y - 10.), (x - 13., y + 13.)])
    facing.close()
    # A separate ink keeps cached colours intact. Darken preserves the
    # fully inked navy on both sides, including at the antialiased overlap.
    ink = sk.Paint(Color=cloth.PEN, AntiAlias=True, BlendMode=sk.BlendMode.kDarken)
    v.c.drawPath(facing, ink)


def install():
    previous = cloth.tape
    if getattr(previous, '_satin355', False):
        return
    if not getattr(cloth.base, '_silked', False):
        raise RuntimeError('Install satin355_pass after cuffed26')

    def tape(v, u, near):
        # Seat the facing while the V still covers the join. Release it
        # after the two pieces have overlapped again, between exposures.
        if near and 11356.125 < 60. * v.t < 11373.875:
            _facing(v, u)
        return previous(v, u, near)

    tape._satin355 = True
    cloth.tape = tape
