"""N · Ease the far fingers as the palms settle in the closing dolly.

Append to HomeStretch01 after stormpetrel34.  The unmodified wrist,
thumb and index carry the initial reach.  Use the hand's own roll
for the response in the other three joint chains.  Never animate the
camera or the projected fingertip positions independently.
"""
import numpy as np
import handlight as pen
import palmrim
import whitesail
from suncurve import TWIST, FREE
from paper import S, sk


def _relax(a):
    if not 207.30 < a.g.t < 214.2:
        return None
    rise = S(a.g.t + .043*a.s, 207.365, 207.71)
    if rise <= 0.:
        return None
    side = .5 * (1. + a.s)
    t = a.t
    # Read the original wrist at a very small delay, in the arm's
    # own time. Each digit follows once. No repeated flex on a clock.
    bias = (a.turn - TWIST(t)) / a.free

    def bend(spread, curl, delay, start, amount, rest):
        q = t - delay
        turn = TWIST(q) + FREE(q)*bias
        r = max(0., (start - turn) / (start - 124.94))
        u = (r*r/.36 if r < .18 else r-.09) / .91
        k = rise * (rest + amount*u)
        return k*spread, k*np.array(curl)

    return (
        bend(-1.84, (-1.36, -1.91, -.55), .035, 133.48, .898 + .531*side, .0),
        bend(-1.03, (-.59, -1.39, -1.18), .063, 136.88, .82 + .31*side, .062),
        bend(-2.21, (-2.86, -7.13, -6.98), .092, 136.98, .882 + .238*side, .171),
    )


def _joints(a, q, controls):
    # Replay the existing 3D phalanges in the local basis. No
    # screen-space stretching. The three knuckles remain registered.
    basis = np.stack([a.long, a.rad, a.palm]) * a.mirror[None, :]
    lengths = np.diff(q, axis=1)
    x, y, z = np.moveaxis(lengths @ basis.T, -1, 0)
    yaw, curl = zip(*controls)
    az = np.arctan2(y, x) + np.deg2rad(yaw)[:, None]
    el = np.arctan2(z, np.hypot(x, y)) + np.deg2rad(curl)
    unit = np.stack((np.cos(el)*np.cos(az), np.cos(el)*np.sin(az), np.sin(el)), axis=-1)
    delta = (unit @ basis) * np.linalg.norm(lengths, axis=-1, keepdims=True)
    return np.concatenate((q[:, :1], q[:, :1] + np.cumsum(delta, axis=1)), axis=1)


def _edge(path, start, end):
    """Return the short arc from the index pad to the heel of the palm."""
    n = path.countPoints()
    if n < 4 or path.countVerbs() != n+1 or not path.isLastContourClosed():
        return None
    p = np.array([complex(v.x(), v.y()) for v in path.getPoints(n)])
    a, b = np.argmin(abs(p-start)), np.argmin(abs(p-end))
    sign = 1 if (b-a) % n < (a-b) % n else -1
    size = (sign*(b-a)) % n + 1
    if size < 5:
        return None
    order = p[(a + sign*np.arange(n)) % n]
    arc = order[:size]
    dist = np.r_[0., np.cumsum(abs(np.diff(arc)))]
    return arc, dist, order[size:], sign


def _join(old, fresh):
    # A global resampling would also change the elbow and thumb by a
    # fraction of a pixel. Preserve their exact old projected vertices.
    a, arc, rest, sign = old
    b, dist, _, _ = fresh
    w = np.clip(np.minimum(dist, dist[-1]-dist) / 14., 0., 1.)
    w *= w * (3.-2.*w)
    p = np.interp(dist/dist[-1], arc/arc[-1], a)
    p += w*(b-p)
    points = np.r_[p, rest][::sign]
    return sk.Path().addPoly([sk.Point(v.real, v.imag) for v in points], True)


def _settle(ink, controls):
    a = ink.a
    joint = _joints(a, np.array([z.raw for z in ink.d[2:]]), controls)
    fingers = ink.d[:2] + [pen.Phalanx(q, j, a) for j, q in enumerate(joint, 2)]
    pieces = ink.pieces[:3] + [f.path for f in fingers]
    contour = palmrim.contour(pieces)
    new = palmrim.loop(contour, pen.camera(a.wrist), np.array([f.tip for f in fingers]), 5.53)
    k = fingers[1].low
    start = k[2] + .21*(k[3] - k[2])
    end = pen.camera(a.at(38., -33., 4.))
    front, full, part = [_edge(x, start, end) for x in (ink.front, ink.full, new)]
    if front is None or full is None or part is None:
        return
    ink.front = _join(front, part)
    ink.full = _join(full, part)
    ink.d, ink.pieces = fingers, pieces


def install():
    if getattr(whitesail.Eased, '_open47', False):
        return

    class Open(whitesail.Eased):
        _open47 = True

        def __init__(self, a):
            super().__init__(a)
            controls = _relax(a)
            if controls is not None:
                _settle(self, controls)

    whitesail.Eased = Open
