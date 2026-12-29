"""Hold the seventh portrait for one more glance before the ferry turn.

Append after lifeline177_print. Camera motion and ink lead the original turn.
The live hair, eyes, tear and collar keep their exposure time. No cached picture.
"""
import math
import i_close
import lifeline177_print as portrait
import accordions as card
import straightsea as room
import onecrossing as crossing
from indicate import turn
from paper import N, S, sk

_ORIGIN = 11400.0
_LEAD = 7.25
_IN = 34.14 - _LEAD
_OUT = 58.86


def _clock(f):
    # Drain the lead on the front face. Travel stays forward and reaches
    # unit speed at the seam before the first fraction of a degree of yaw.
    return f + _LEAD * (1.0 - S(f, 43.76, _OUT))


def _mount(f):
    # Allow the long locks to finish curling at their existing point in time.
    # The heavier left lock needs the extra margin later than the lower one.
    u = 1.0 - S(f, 39.65, 53.2)
    z = complex(18.0 * (1.0 - S(f, 45.7, 56.8)), 9.0 * u)
    return 1.0 + 0.060 * u, z


class _Print(portrait._Seventh):
    def frame(self, v, t, j, stamp=True):
        g = _clock(t * 60.0 - _ORIGIN)
        super().frame(v, (_ORIGIN + g) / 60.0, j, stamp)


def _left(t):
    f = t * 60.0 - _ORIGIN
    if not _IN <= f < _OUT:
        return portrait._develop(t)
    a = portrait._develop((_ORIGIN + _clock(f)) / 60.0)
    border, offset = _mount(f)
    # Invert the in-plane correction including the real depth of the bevel.
    # Only the paper widens. The face follows the original camera rail.
    depth = 2.92 * a.ink / card.F
    size = a.size * border / (1.0 + depth * a.size * (border - 1.0))
    k = (1.0 - depth * size) / (1.0 - depth * a.size)
    center = card.EYE + k * (complex(a.x, a.y) - card.EYE)
    center -= size * offset * turn(a.roll)
    # Spread the last part of leftward travel over the landing. This keeps
    # both the eye line and the left edge from turning back for a few pixels.
    center += 12.9 * S(f, 35.6, 45.9) * (1.0 - S(f, 46.6, 57.1))
    return _Print(center.real, center.imag, size, a.yaw, a.tilt, a.roll, a.ink)


def _under(v, x, y, radius):
    # The upper edge lies in the clear gap between the nape and the silk.
    # Keep the blue window and the original wind/iris mattes above it.
    shape = sk.Path()
    shape.addCircle(x, y, radius)
    shape.addCircle(0.0, 0.0, 270.65)
    shape.addRect(sk.Rect.MakeLTRB(-512.0, -520.0, 510.0, 148.0))
    v.c.clipPath(shape, sk.ClipOp.kIntersect, True)


def _face(v, t):
    f = t * 60.0 - _ORIGIN
    if not _IN <= f < _OUT:
        return portrait._portrait(v, t)
    border, offset = _mount(f)
    with v.at(offset.real, offset.imag, 1.0 / border):
        g = _clock(f)
        if g > 34.5 and f < 50.46:
            r = 1.0 - S(g, 36.6, 50.46)
            x, y, radius = -142.0 * r, 67.0 * r, 270.5 + 265.0 * r
            _under(v, x, y, radius)
            # The far end of the ribbon clears first. Move the second arc
            # about the lower centre so no detached sliver survives the tip.
            shift = 106.0 * S(g, 41.0, 46.8) * (1.0 - S(g, 48.0, 50.46))
            if shift:
                p = x - shift
                _under(v, p, y, math.sqrt(radius * radius + p * p - x * x))
        return portrait._portrait(v, t)


def install():
    if room.left is _left:
        return
    assert room.left is card.left is portrait._develop
    assert room.face is card.face is portrait._portrait
    previous = i_close.borderframe

    def finder(v, n, c=N, k=1.0):
        f = v.t * 60.0 - _ORIGIN
        if n == 7 and _IN <= f < _OUT:
            k = min(k, 1.0 - S(_clock(f), 43.02, 50.28))
        return previous(v, n, c, k)

    crossing.START = (_ORIGIN + _IN) / 60.0
    # The blue thread starts extending before the print turns. It reads
    # card.left directly. Leave that separate world-space anchor untouched.
    room.left = _left
    card.face = room.face = _face
    i_close.borderframe = finder
