"""A small bank lets the first gull graze the sun and carry its glint to the pin.

Append to the two V44 harbour specs with shore20_scene. The pose, portrait
exposure, final star peak, timing of the lettering and all other birds stay
on their original marks.
"""
from functools import wraps
from math import radians, sin, cos

import shore20_scene as flight
import windward as bay
from paper import P, S
from relay import pool, ray
from softstop26 import e


def _catch(v, u, course):
    f = 60. * v.t
    x, y, scale, bank, _, _ = course(u, 0)
    _, span, hand = flight.wingpair(u, 0)[1]
    angle = radians(bank)
    tip = complex(x, y) + scale * complex(span, -hand) * complex(cos(angle), sin(angle))
    if f > 423.36:
        # The flock's local frame rises while the portrait is already in
        # screen space. Bring the existing flower centre into that frame.
        shift = S(v.t, 6.888, 7.226) * complex(114., -231.)
        pin = bay.anchor(v.t) - shift
        tip += (pin - tip) * S(f, 423.36, 425.9)
    # Hand the same point of light to the portrait as its own ray opens.
    rise = S(f, 408.4, 419.75)
    alpha = .931 * rise * (1. - S(f, 425.72, 427.25)) * (1. - .08 * S(f, 423., 426.))
    radius = 11.85 * (.27 + .73 * rise) * (1. + .38 * S(f, 422.7, 426.55))
    pool(v, tip.real, tip.imag, 2.6 * radius, 2.28 * radius, P, .208 * alpha)
    ray(v, tip.real, tip.imag, radius, alpha, -11., 1.01)


def install():
    path, blend = flight.course, bay.blend
    if getattr(path, '_zephyr192', False):
        return

    @wraps(path)
    def course(u, i):
        x, y, size, bank, alpha, ink = path(u, i)
        f = (u + 4.388) * 60.
        if not i and 392. < f < 428.45:
            # Leave the flock's group fade in place. Postpone the lead
            # bird's own fade so its outline survives the contact.
            alpha += (1. - alpha) * (1. - S(f, 425., 428.45))
            tilt = e(f, 392., 411., 426.)
            bank -= 11.63 * tilt
            y -= 10. * tilt
            size *= 1. + .1 * tilt
        return x, y, size, bank, alpha, ink

    @wraps(blend)
    def exposed(v, a, fn, *args):
        result = blend(v, a, fn, *args)
        if fn is bay.flock and 408.4 < 60. * v.t < 427.25:
            _catch(v, args[0], course)
        return result

    course._zephyr192 = True
    flight.course, bay.blend = course, exposed
