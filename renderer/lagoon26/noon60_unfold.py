"""Z. Release the curled fingertips, only during the roll of the closing hug.

Install after stormpetrel34 in HomeStretch01. The wrist, thumb, index and
all MCPs / proximal phalanges are the native drawing. The screen-right
hand is already leading. Follow its roll rather than adding a new beat.
"""
import numpy as np
import whitesail
import handlight as pen
import palmrim
from paper import sk
from acting_curves import S


def _release(a):
    f = a.g.t * 60.
    if not 12354.89 < f < 12431.01:
        return None
    gain = []
    for j, weight in enumerate((.236, .302, .387)):
        # The three digits follow in order. Keep a little more bend in the
        # hand that was in front, even when that hand has turned first.
        when = f + 2.84*a.s - .58*j
        k = S(12357.74, 12372.08, when) * (1. - S(12374.5, 12427., when))
        gain.append(weight * (1. - .189*a.s) * k)
    return np.array(gain) if max(gain) > 0. else None


def _extend(a, fingers, amount):
    # Change only the PIP and DIP rotations. Preserve the original
    # joint spacing, local finger spread, knuckle arc, and palm volume.
    basis = np.stack([a.long, a.rad, a.palm]) * a.mirror
    joint = np.stack([p.raw for p in fingers])
    bone = np.diff(joint[:, 1:], axis=1)
    x, y, z = np.moveaxis(bone @ basis.T, -1, 0)
    yaw = np.arctan2(y, x)
    bend = np.arctan2(z, np.hypot(x, y)) * (1. - amount[:, None])
    run = np.cos(bend)
    unit = np.stack((run*np.cos(yaw), run*np.sin(yaw), np.sin(bend)), axis=-1)
    step = (unit @ basis) * np.linalg.norm(bone, axis=-1, keepdims=True)
    joint[:, 2:] = joint[:, 1:2] + np.cumsum(step, axis=1)
    return joint


def _loops(path):
    """Read palmrim's sampled loop. A gap between fingers may be a hole."""
    n = path.countPoints()
    m = path.countVerbs()
    points = path.getPoints(n)
    extra = None
    if m != n + 1:
        ends = [i for i, kind in enumerate(path.getVerbs(m))
                if kind == sk.Path.kClose_Verb]
        extra = sk.Path()
        for i, (a, b) in enumerate(zip(ends, ends[1:])):
            extra.addPoly(points[a-i:b-i-1], True)
        points = points[:ends[0]]
    return np.array([complex(v.x(), v.y()) for v in points]), extra


def _arc(points, a):
    # Follow the side of the loop that does not include the elbow.
    # During the turn the fingertips can be on either side of the
    # thumb. The two sides of the wrist remain distinct throughout.
    wrist = pen.camera(a.wrist)
    elbow = pen.camera(a.elbow)
    u = (points - wrist) / pen.direction(wrist - elbow)
    i = np.argmin(abs(u + 16. - 30j))
    j = np.argmin(abs(u + 16. + 30j))
    k = np.argmin(abs(points - elbow))
    n = len(points)
    backwards = (k-i) % n <= (j-i) % n
    sign = -1 if backwards else 1
    idx = (i + sign * np.arange((sign*(j-i)) % n + 1)) % n
    edge = points[idx]
    distance = np.r_[0., np.cumsum(abs(np.diff(edge)))]
    return idx, distance, edge, backwards


def _sew(path, a, fresh, amount):
    # Re-running smoothing on the entire arm would change the elbow's
    # sampling phase. Replace only the hand, in its native sample order,
    # with a short tangent-matched splice behind the wrist.
    old, _ = _loops(path)
    indices, t, former, flip = _arc(old, a)
    (_, u, new, backwards), extra = fresh
    aligned = np.interp(u/u[-1], t/t[-1], former)
    w = np.clip(np.minimum(u, u[-1]-u)/15., 0., 1.)
    w *= w * (3.-2.*w) * S(.00002, .006, amount)
    part = aligned + (new-aligned)*w
    arc = indices[::-1] if flip else indices
    if flip:
        part = part[::-1]
    if arc[0] < arc[-1]:
        merged = np.r_[old[:arc[0]], part, old[arc[-1]+1:]]
    else:
        merged = np.r_[old[arc[-1]+1:arc[0]], part]
    out = sk.Path().addPoly([sk.Point(p.real, p.imag) for p in merged], True)
    if extra is not None:
        if backwards == flip:
            out.addPath(extra)
        else:
            out.reverseAddPath(extra)
    return out


def _draw(ink, amount):
    a = ink.a
    q = _extend(a, ink.d[2:], amount)
    tips = ink.d[:2] + [pen.Phalanx(p, i, a) for i, p in enumerate(q, 2)]
    pieces = ink.pieces[:3] + [p.path for p in tips]
    edge = palmrim.loop(palmrim.contour(pieces), pen.camera(a.wrist),
                        np.array([p.tip for p in tips]), 5.53)
    outer, gaps = _loops(edge)
    fresh = _arc(outer, a), gaps
    ink.front = _sew(ink.front, a, fresh, amount.max())
    ink.full = _sew(ink.full, a, fresh, amount.max())
    ink.d, ink.pieces = tips, pieces


def install():
    if getattr(whitesail.Eased, '_unfold60', False):
        return

    class FreePalm(whitesail.Eased):
        _unfold60 = True

        def __init__(self, a):
            super().__init__(a)
            gain = _release(a)
            if gain is not None:
                _draw(self, gain)

    whitesail.Eased = FreePalm
