"""Sun through a turning crease. Append to PierLinen89_02 only on [4530, 4575).

Use the Mistral02 fabric and lamp already installed for this shot. No per-sheet
clocks. The lit side of each crease follows the projection from noon9_linen.
"""
from functools import wraps
import numpy as np
from paper import sk, pm, S, WH
import broadcloth33 as sea
import hn_linen as cotton
import noon9_linen as silk


def _ease(x, a, b):
    q = np.clip((x - a) / (b - a), 0., 1.)
    return q * q * (3. - 2. * q)


def _unit(x):
    return x / np.maximum(1.e-8, np.linalg.norm(x, axis=-1, keepdims=True))


def _soften(value):
    rows = np.pad(value, ((1, 1), (0, 0)), mode='edge')
    q = .25 * (rows[:-2] + 2 * rows[1:-1] + rows[2:])
    cols = np.pad(q, ((0, 0), (1, 1)), mode='edge')
    return .25 * (cols[:, :-2] + 2 * cols[:, 1:-1] + cols[:, 2:])


def _cubic(value):
    # Same clamped Hermite tangents as clothesline.contour. Four segments
    # per row keep the light locked to that contour even at 3840.
    slope = np.empty_like(value)
    slope[0] = value[1] - value[0]
    slope[-1] = value[-1] - value[-2]
    slope[1:-1] = .5 * (value[2:] - value[:-2])
    q = (np.arange(4) / 4.).reshape((1, 4) + (1,) * (value.ndim - 1))
    h = q * q * (3. - 2. * q)
    delta = value[1:] - value[:-1]
    interp = (value[:-1, None] + h * delta[:, None] +
              q * (1. - q)**2 * slope[:-1, None] -
              (1. - q) * q * q * slope[1:, None])
    return np.concatenate((interp.reshape(-1, *value.shape[1:]), value[-1:]))


def _light(sheet, n, xyz, s, r, k):
    f = sheet.t * 60.
    gate = k * S(f, 4530.05, 4539.93) * (1. - S(f, 4564.41, 4574.41))
    if gate <= 1.e-9:
        return

    # s is the projection in the jib's frame. Lift it to the same coordinates
    # as broadcloth33.taking with the depth of the baked lamp.
    z = float(sea.reel()[2][0, 1])
    source = np.array([(s.real - 960.) * (z / 2070.) + 960.,
                       (s.imag - 540.) * (z / 2070.) + 540., z - 2070.])
    lamp = _unit(source - xyz)
    normal = _unit(np.cross(np.gradient(xyz, axis=1), np.gradient(xyz, axis=0)))

    # A broad, stylised angular response. Turn the strip as one face before
    # letting individual rows break the light. The cooler far edge stays pale.
    err = (normal - lamp)[5:11, -3:].mean(axis=(0, 1))
    gap = (s.real - n[8, -2, 0]) / r
    facing = (.648 + .352 * _ease(gap, -1.67, .47)) * (1. - .187 * _ease(gap, 2.74, 5.58))
    gain = gate * _ease(abs(err[1] + .035), .169, .014) * _ease(abs(err[0]), .271, .153) * facing
    if gain < .0004:
        return

    t = np.linspace(0., 1., len(n))
    lit = _soften((normal * lamp).sum(-1))[:, -3:].mean(axis=1)
    opened = _ease(t, .125, .315) * _ease(t, .856, .64)
    warm = gain * opened * (.40 + .60 * _ease(lit, .934, .994))

    # Follow the original gripped fold. Leave the original white ridge,
    # rolled hem, crest highlights, stitches, print and pins in front.
    cloth = n[:, ::-1]
    depth = xyz[:, ::-1, 2]
    d = np.tanh((depth[:, :2].mean(1) - depth[:, 3:6].mean(1)) / 29.)
    lean = -np.tanh((cloth[-1, 6, 0] - cloth[0, 6, 0]) / 102.)
    w = 1.963 * (1. - t)**1.13 + (.369 + .314 * lean + d * .65) * np.sin(np.pi * t)
    # Reserve the anti-aliased cloth silhouette. Keep the tip gently inside
    # the fabric even where the rolled crease pinches down to a single point.
    inset = .092
    width = np.maximum(.0, w - inset)
    pos = (.0, .129, .465, .79, .93, 1.126)
    opacity = np.array([.0, .45, .74, .847, .78, .0])
    p = _cubic(np.stack([silk.plane(cloth, inset + width * j) for j in pos], axis=1))
    a = (255. * _cubic(warm)[:, None] * opacity[None, :]).clip(.0, 255.)
    colors = (np.uint32(np.rint(a)) << 24) + 0x00ffca64
    mesh = sk.Vertices.MakeCopy(sk.Vertices.kTriangles_VertexMode,
                                [tuple(pt) for pt in p.reshape(-1, 2)], None,
                                colors.ravel().tolist(), cotton.topology(*p.shape[:2]))
    sheet.c.drawVertices(mesh, pm(WH))


def install():
    fold = silk.fold
    if getattr(fold, '_warmcloth446', False):
        return

    @wraps(fold)
    def through(sheet, n, xyz, s, r, k):
        _light(sheet, n, xyz, s, r, k)
        return fold(sheet, n, xyz, s, r, k)

    through._warmcloth446 = True
    silk.fold = through
