"""Leave a small white point where the dog's nearest catchlight will be.

Append after the V64 stacks for Inlet88_13 and ViaLuna01. No timing
change to a contour, the four-point glint, face exposure or meteors.
"""
from copy import copy

import ns_sky
from paper import C, S, mix, op, sk
from shore21_scene import Lantern


# One soft core in sky coordinates. It has no flare or twinkle of its own.
_RADIUS = 6.08
_STOPS = (0., .2, .475, .65, .825, 1.)
_MILK = ns_sky.MILK
_COLORS = (op(C, .745), op(C, .683), op(mix(C, _MILK, .4), .568),
           op(_MILK, .281), op(_MILK, .056), op(_MILK, 0.))


class FirstStar(Lantern):
    def part(self, v, u):
        f = v.t * 60.
        if 8450.3 < f < 8481.65:
            # The original pattern locates the highlight inside the near eye.
            # Its centre is different from the centre of the eyeball.
            z = self.pattern.curves[1]
            rise = S(f, 8450.3, 8465.8) * (.845 + .155 * S(f, 8465., 8478.))
            level = rise * (1. - S(f, 8478.15, 8481.65))
            tint = sk.GradientShader.MakeRadial((z.real, z.imag), _RADIUS,
                                                 _COLORS, _STOPS)
            v.c.drawCircle(z.real, z.imag, _RADIUS,
                           sk.Paint(Shader=tint, AntiAlias=True, Alphaf=level))
        return super().part(v, u)


def install():
    previous = ns_sky.CAST
    if getattr(previous, '_firststar363', False):
        return
    if not getattr(previous, '_shore21', False):
        raise RuntimeError('firststar363_pass requires shore21_scene')
    # Only this reading of the chart owns the change. The other sky and
    # the star model used later in the film retain their original painters.
    view = copy(previous)
    read = copy(view.reading)
    sky = copy(read.sky)
    object.__setattr__(sky, 'bear', FirstStar(sky.bear.pattern))
    object.__setattr__(read, 'sky', sky)
    object.__setattr__(view, 'reading', read)
    object.__setattr__(view, '_firststar363', True)
    ns_sky.CAST = view
