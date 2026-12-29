"""Give the loose corner time to spend the last wave while the sheet folds.

Optional after the V21 LightSail01, LightSail02 and LightSail03 specs.
Use install(False) to compare unaltered poses. No cached poses or global
changes to the fabric used in the daylight shot.
"""
from functools import wraps

import numpy as np

import canvasail as sail
from skiff import SHEET

_START, _STOP = 9446.30, 9473.58
_enabled = True


def _ramp(x, lo, hi):
    q = np.clip((x-lo)/(hi-lo), 0., 1.)
    return q*q*(3.-2.*q)


def _take_up(sheet, n):
    # Work in the original roll's diagonal material coordinate. The
    # leading panel becomes taut at the first fold. The upper corner
    # loses pressure later, with the flower side already by the mast.
    b = sail.Bolt(sheet.t)
    step = b.base[1]-b.base[0]
    s = (b.base[:-1]+.5*step)/b.W
    fold = _ramp(n, _START, 9457.52)
    free = _ramp(n, 9448.70, _STOP)
    b.psi *= 1.-fold+(fold-free)*_ramp(s, .199, .394)

    # Integrating unit tangents keeps every thread at its cut length.
    # Recenter using the same support as Bolt.grid and carry the change
    # to the original pivot without altering the turn or the boat.
    spine = np.r_[0., np.cumsum(np.exp(1j*b.psi))*step]
    b.xyz = spine-spine[np.abs(b.base)<.5*b.W].mean()
    anchor = .5*b.W
    shift = b.grid(anchor, 0.)-sheet.base.grid(anchor, 0.)
    sheet.pivot += (1.-sheet.lock)*shift
    sheet.base = b
    # Applying a displacement to the folded coordinates keeps the
    # cloth continuous through the switch from Bolt.grid to Sheet.shape.
    excess = b.xyz-b.base
    sheet._shore85_wave = excess, np.interp(anchor*b.ca, b.base, excess)


def install(enabled=True):
    global _enabled
    _enabled = bool(enabled)
    init, shape, edge = sail.Sheet.__init__, sail.Sheet.shape, sail.polyline
    if not _enabled or getattr(init, '_shore85', False):
        return

    @wraps(init)
    def start(sheet, u, *args, **kwargs):
        init(sheet, u, *args, **kwargs)
        n = (u+SHEET)*60.
        if _enabled and _START < n < _STOP:
            _take_up(sheet, n)

    @wraps(shape)
    def surface(sheet, f, k, face):
        xyz = shape(sheet, f, k, face)
        if not hasattr(sheet, '_shore85_wave'):
            return xyz
        b = sheet.base
        profile, rim = sheet._shore85_wave
        coord = b.ca*(xyz[..., 0]-.5*b.W)+b.sa*(xyz[..., 1]-.5*b.H)
        # The last moving hinge ends at s=.174, clear of s=.199.
        # Its two sides receive precisely the same rigid offset.
        delta = np.interp(coord, b.base, profile)-rim
        xyz[..., 0] += b.ca*delta.real
        xyz[..., 1] += b.sa*delta.real
        xyz[..., 2] += delta.imag
        return xyz

    @wraps(edge)
    def silhouette(panel, face, knots, n=11):
        if face == 4 and hasattr(panel, '_shore85_wave') and len(knots) > 2:
            # The upper rim is no longer a straight segment. Retain
            # the original sampling on the other three cloth edges.
            return edge(panel, face, knots[:2], max(n, 64)) + edge(panel, face, knots[1:], n)
        return edge(panel, face, knots, n)

    start._shore85 = True
    sail.Sheet.__init__, sail.Sheet.shape = start, surface
    sail.polyline = silhouette
