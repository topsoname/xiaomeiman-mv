"""Attach the short scarlet fold beneath the sailor collar during the turn.

Append after the regular wardrobe and acting layers. Work on the original
dress mesh in chest coordinates, before its ink, contact shadow and lens.
"""
from functools import wraps
import numpy as np
import blouse
from pivot import Dance, WA, delta
from stagebody import AX, AY, FOCAL, smooth


def _fold(actor, hem, band, facing):
    # This is the short fold on the viewer's left when facing the camera.
    # Follow its own navy edge, which is monotonic from shoulder to knot.
    local = (band - WA) @ actor.chest
    if local[0, 0, 0] >= 0.:
        return band
    edge = (hem[-22:, -1] - WA) @ actor.chest
    x = local[:, 0, 0]
    seam = np.column_stack([x] + [np.interp(x, edge[:, 0], edge[:, j]) for j in (1, 2)])
    # A small overlap under the weave keeps the shirt from peeking through.
    # Leave the part wrapped by the knot in its original position.
    seam[:, 1] -= 1.6
    seam[:, 2] -= .976
    grip = facing * smooth(-x, 8., 42.)
    shift = (seam - local[:, 0]) * grip[:, None]

    # Move both lips of the point together. Let the free edge retain more
    # of its old arc as the cloth widens, with no cut across the grain.
    along = np.linspace(0., 1., band.shape[0])[:, None]
    u = np.linspace(0., 1., band.shape[1])[None, :]
    hold = 1. - .65 * (.81 * u + .19 * u**2) * smooth(along, 0., .41)
    folded = band + (shift[:, None, :] * hold[..., None]) @ actor.chest.T

    # In the approaching profile keep the turned-under corner near its
    # support. Otherwise the depth contour alternates between a one-sided
    # and a two-sided line partway down the edge. Move only along the ray,
    # so that the shape in the image and the path of the tip stay fixed.
    yaw = delta(actor.torso)
    seat = smooth(yaw, 32., 69.) * smooth(yaw, 89., 79.)
    if seat > 0.:
        rows = np.arange(band.shape[0])[:, None]
        draw = 29. * seat * smooth(rows, 8.8, 0.)
        lens = np.array([AX, AY, FOCAL])
        folded += (folded - lens) * (draw / (FOCAL - folded[..., 2]))[..., None]
    return folded


class _Collar:
    def __init__(self, world, facing):
        self.world, self.s = world, world.s
        self.facing, self.hem = facing, None

    def __getattr__(self, name):
        return getattr(self.world, name)

    def fabric(self, points, color, group=0, pen=3., *args, **kwargs):
        if group == 47 and points.shape[0] == 50:
            self.hem = points
        elif group == 48 and self.hem is not None:
            points = _fold(self.s, self.hem, points, self.facing)
        return self.world.fabric(points, color, group, pen, *args, **kwargs)


def install():
    previous = blouse.collar
    if getattr(previous, '_collar273', False):
        return

    @wraps(previous)
    def collar(world):
        s = world.s
        if isinstance(s, Dance) and 10770. < (s.t + 179.52) * 60. < 10944.:
            # At grazing angles the original ink already meets, and the
            # reverse view needs its own unmodified profile at the clasp.
            facing = smooth(abs(delta(s.torso)), 89., 67.)
            if facing > 0.:
                world = _Collar(world, facing)
        return previous(world)

    collar._collar273 = True
    blouse.collar = collar
