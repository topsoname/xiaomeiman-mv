"""The kitten peeks into the blank seventh print. Take U.

Append after the existing Index80_01 through Index80_04 stacks. Move only
the reflection. The travelling light, physical paw, inscription and motion
of the three sheets all stay on the original exposure.
"""
from functools import wraps
import sys

import rp_album as desk
from paper import S, op, polygon, sk


def _light(f):
    return S(f, 5775.2, 5803.2) * (1. - S(f, 5822.6, 5852.62))


def _flank(previous):
    if getattr(previous, '_peeklight311', False):
        return previous

    @wraps(previous)
    def sheet(v, i, *pose, **kw):
        result = previous(v, i, *pose, **kw)
        if i not in (1, 3) or len(pose) != 6:
            return result
        amount = _light(v.t * 60.)
        if not amount:
            return result

        # Use the same tilted paper as the host. The cool falloff crosses
        # both prints in desk space, leaving their type and edges sharp.
        direction = -1. if i == 1 else 1.
        if pose[0] * direction < 575.:
            return result
        points = desk.perspective(*pose, v.t)[0]
        path = polygon(points)
        path.close()
        colors = [op(0xff203961, (.092 + .072 * u) * amount)
                  for u in (.12, 0., .22, .71, 1.)]
        tone = sk.GradientShader.MakeLinear(
            [(315. * direction, 0.), (1020. * direction, 0.)],
            colors, [0., .149, .417, .738, 1.])
        v.c.drawPath(path, sk.Paint(AntiAlias=True, Shader=tone))
        return result

    sheet._peeklight311 = True
    return sheet


def install():
    desk.slot.sheet3d = _flank(desk.slot.sheet3d)
    desk.sheet3d = _flank(desk.sheet3d)
    # Only the three reels with a reflection need a portrait adjustment.
    glass = sys.modules.get('mackerel33')
    if glass is None or getattr(glass.reflect, '_peeklight311', False):
        return
    expose = glass.reflect
    peek = glass.portrait

    @wraps(expose)
    def silver(v, t, gauge, strength):
        gain = .094 * _light(t * 60.)
        if gain:
            gauge = gauge.mod(strength=gauge.strength + gain)
        return expose(v, t, gauge, strength)

    @wraps(peek)
    def curious(v, gauge, t, *args, **kw):
        f = 60. * t
        # Let the smile clear the lower emulsion edge. Keep the chin behind
        # the margin, then settle as the real forepaw enters from the right.
        lift = 42. * S(f, 5796.84, 5809.62) * (1. - S(f, 5821.67, 5842.05))
        if not lift:
            return peek(v, gauge, t, *args, **kw)
        with v.at(0., -lift):
            return peek(v, gauge, t, *args, **kw)

    silver._peeklight311 = True
    glass.reflect = silver
    glass.portrait = curious
