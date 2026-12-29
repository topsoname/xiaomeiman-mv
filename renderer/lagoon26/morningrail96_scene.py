"""Let the existing gulls recede into the glint as the window becomes an eye.

Append after openbay47 on ShoreView03 and ShoreView04. The reflections on the
sea, the foreground, and the flight leading up to the match cut stay intact.
"""
from copy import copy
from functools import wraps

from paper import S, lerp, sk
from relay import tint
import reflection

_ENTRY = 2963.48
_CLEAR = 2989.34


def _glide(lens, frame):
    """Map the moving sky into the disc before the eyelid overtakes it."""
    dt = frame - _ENTRY
    carry = dt / (1. + dt / 4.1)
    depth = .373 * S(frame, _ENTRY, 2977.08)
    u, v, r = lens.q.disc
    radial = lens.r / r

    # Offset and initial speed of the old flight plane relative to the sun at
    # the handoff, in window coordinates. Let the extra speed gradually decay.
    x = lens.sunx + radial * (2.341 + 2.831 * carry + 48. * depth)
    y = lens.suny + radial * (-.026 - .094 * carry - 60. * depth)
    # Undo only Lens.land's separate exit pan. The carriage camera, cant,
    # leader's leading-edge movement and each bird's wingbeat run unaltered.
    pan = 316. * S(lens.s, .075, .728)
    mag = lerp(1., .625, lens.trip)
    scale = radial * (1. - depth) / mag
    dx = 1490. + (x - 1490. - pan) / mag - u * scale
    dy = 310. + (y - 310.) / mag - v * scale
    enter = S(dt, 0., .4)
    return dx * enter, dy * enter, lerp(1., scale, enter)


def _falloff(v, lens, frame, draw, args, kwargs):
    # The far pair loses contrast before the leader. Grade only the existing
    # silhouettes. Both blends are parked in clear air between the three wings.
    def alpha(delay):
        return 1. - S(frame + delay, 2973.03, 2987.12)

    if alpha(5.86) >= 1.:
        return draw(v, *args, **kwargs)
    bounds = sk.Rect.MakeLTRB(940., 134., 1635., 405.)
    anchor = 911. + 163. * lens.q.u
    stops = [tint(0xffffff, alpha(delay)) for delay in (5.86, 2.93, 2.93, 0.)]
    mask = sk.GradientShader.MakeLinear([(anchor - 237., 0.), (anchor - 100., 0.)],
                                        stops, [0., .154, .919, 1.])
    brush = sk.Paint(Shader=mask)
    brush.setBlendMode(sk.BlendMode.kDstIn)
    v.c.saveLayer(bounds, None)
    try:
        draw(v, *args, **kwargs)
        v.c.drawRect(bounds, brush)
    finally:
        v.c.restore()


def install(enabled=True):
    land, draw = reflection.Lens.land, reflection.passage
    if getattr(land, '_morningrail96', False):
        if not enabled:
            reflection.Lens.land = land.__wrapped__
            reflection.passage = draw.__wrapped__
        return
    if not enabled:
        return

    @wraps(land)
    def view(lens, v):
        if _ENTRY < 60. * v.t < _CLEAR:
            v = copy(v)
            v._morningrail96_lens = lens
        return land(lens, v)

    @wraps(draw)
    def flight(v, *args, **kwargs):
        lens = getattr(v, '_morningrail96_lens', None)
        if lens is None:
            return draw(v, *args, **kwargs)
        frame = 60. * lens.t
        if frame >= 2987.12:
            return
        with v.at(*_glide(lens, frame)):
            return _falloff(v, lens, frame, draw, args, kwargs)

    view._morningrail96 = True
    reflection.Lens.land = view
    reflection.passage = flight
