"""Night sail. Let the last cloth fold open into the first arc of the sail.

Append after the V73 Sounding90_01 and Wake94_01 stacks on [9490, 9520).
The pre-existing luff, stitches, red flower, cat and hull keep their cues.
"""
from functools import wraps
from math import pi, sin
import numpy as np

from paper import S
import canvasail as sail
import skiff
import oa_linen as linen
import noon49_bias as turn
from oa_dawn import pose

_ramp = linen.ramp


def _fill(a):
    n = (skiff.SHEET + a.u) * 60.
    if not 9497.82 < n < 9519.51:
        return
    # Use the same 384 material lengths as Sheet.__init__. A small bend
    # starts inside the two fixed eyelets. The free end follows the root.
    axis = np.linspace(0., 1., 385)
    q = axis[1:] - 1. / 768.
    w = np.clip((q - .116) / .847, 0., 1.)
    lift = np.sin(w * 2. * pi) * np.maximum(.0, np.sin(pi * w))**.19
    rise = _ramp(n, 9497.82 + 1.13 * q, 9510.32 + .78 * q)
    added = .341 * rise * (1. - S(n, 9511.05, 9519.51)) * lift
    if np.max(abs(added)) < 1.e-9:
        return

    # Add angles to the old wind, then integrate unit-length tangents.
    # This makes the hem, luff and embroidery share the same projection.
    base = ((.904 + .193 * sin(4.11 * a.u - 1.06)) * np.sin(q * 1.24 * pi + .6)
            - .31 * q + .11)
    tilt = a.air * base + added
    a._nightfold453 = (a.air, tilt)
    # Both Sheet.map and oa_linen.wind use positive air to access the strip.
    a.air = max(1.e-8, a.air)
    a.rr = axis
    a.ribbon = np.r_[0, np.cumsum(np.exp(1j * tilt)) * sail.H / 384.]


def _return(a, xyz):
    # Carry the reverse panel on that strip too. Rotate its remaining
    # depth into the local normal. Before the original pitching motion,
    # cancel the extra skew of the rigid return in Sheet.map.
    prior, tilt = a._nightfold453
    q = (sail.W - xyz[..., 0]) / sail.H
    along = np.interp(q, a.rr, a.ribbon)
    angle = np.interp(q, a.rr[1:] - 1. / 768., tilt)
    z = xyz[..., 2].copy()
    xyz[..., 0] = sail.W - along.real + z * np.sin(angle)
    xyz[..., 2] = along.imag + z * np.cos(angle)
    if prior <= 0.:
        xyz[..., 1] += a.pitch * z
    return xyz


def _last_light(v, p):
    # Pass the moon's existing warm edge from the folded face to the sail.
    # The luff cools first and the warmth ends before the flower glints.
    n = v.t * 60.
    if not 9494.15 < n < 9519.51:
        return
    exposed = S(p.a.d, .266, .54)
    if exposed <= 0.:
        return
    f, h, indices = linen.warp(sail.SIDE, 1., 57, 57)
    points = p.map(f, h)
    u = (1. - f) / (1. - sail.SIDE)
    down = .5 * (h + 1.)
    d = down - u
    moon = pose(v.t)
    distance = np.hypot(points[..., 0] - moon.x, points[..., 1] - moon.y) - moon.r
    opening = (_ramp(distance, 23., -34.) * _ramp(u, .038, .137)
               * _ramp(down, .94, .8))
    warm = opening * exposed * (1. - S(n, 9515., 9519.5))
    band = _ramp(d, .044, .12) * _ramp(d, .38, .152)
    fade = _ramp(n, 9513.52 + 8.1 * u, 9499.78 + 6.2 * u)
    turn._glaze(v, points, indices, [(0xffca64, .319 * warm * band * fade)])


def install():
    initial = sail.Sheet.__init__
    if getattr(initial, '_fold453_installed', False):
        return
    original, light = sail.Sheet.shape, linen.wind

    @wraps(initial)
    def set_sail(a, *args, **kwargs):
        initial(a, *args, **kwargs)
        _fill(a)

    @wraps(original)
    def reverse_face(a, f, k, face):
        xyz = original(a, f, k, face)
        if face == 2 and hasattr(a, '_nightfold453'):
            return _return(a, xyz)
        return xyz

    @wraps(light)
    def wind(v, p):
        result = light(v, p)
        if p.face == 3:
            _last_light(v, p)
        return result

    set_sail._fold453_installed = True
    sail.Sheet.__init__ = set_sail
    sail.Sheet.shape = reverse_face
    linen.wind = wind
