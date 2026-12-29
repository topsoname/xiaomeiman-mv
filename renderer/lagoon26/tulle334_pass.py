"""S6P. A held turn and a late release of the pleated hem, on the g88 rig.

Append to Tuck82_02/03 and Tuck82_04/05. The only modified property is
the existing cloth grid. Its lining samples that same grid via Dance.skirt.
The profile, camera, actor's skeleton and pose clock never change here.
"""
from functools import cached_property

import numpy as np
import pivot


def _rise(x, lo, hi):
    v = np.clip((x - lo) / (hi - lo), 0., 1.)
    return v**3 * (10. + v * (-15. + 6. * v))


def _hold(x, a, b, c, d):
    return _rise(x, a, b) * (1. - _rise(x, c, d))


def _arc(x, a, apex, b):
    return _hold(x, a, apex, apex, b)


def _active(n):
    return 10780.33 < n < 10820.67 or 10862.35 < n < 10899.67


def _hem(actor, mesh):
    n = (179.52 + actor.t) * 60.
    if not _active(n):
        return mesh

    # Distance down a pleat. A change of pressure takes 5.5 frames to
    # travel from the pinned band to the hem. Twist follows the pelvis.
    u = np.linspace(0., 1., len(mesh))[:, None]
    phase = n - 5.5 * (u - .56)
    drag = pivot.degree(actor.t - .073) - actor.spin
    if n < 10830.:
        # As she leans into the turn, let the edge finish gathering left.
        envelope = _hold(n, 10780.33, 10790., 10813., 10820.67)
        side = -.2451 * _arc(phase, 10782., 10804.9, 10820.7) * envelope
        spread = .058 * _arc(phase, 10786., 10804., 10821.4) * envelope
        lag = (.45 * drag - 1.14 * _arc(n, 10798., 10812., 10821.))
        lag *= _hold(n, 10780.33, 10795., 10810., 10820.67)
        lift = None
    else:
        # As the hip slows, the outer folds continue past its reversal.
        # The shorter side opens over the bending knee just a little sooner.
        envelope = _hold(n, 10862.35, 10870., 10894., 10899.67)
        left = .137 * _hold(phase, 10862., 10878., 10885., 10899.) * envelope
        right = .186 * _arc(phase, 10867., 10883., 10899.) * envelope
        side = (right - left) * .4325
        spread = (right + left) * .4325
        lag = drag * (.45 + .762 * _rise(n, 10875., 10889.))
        lag *= _hold(n, 10862.35, 10878., 10889., 10899.67)
        lift = .072 * _arc(phase, 10869., 10882.75, 10898.) * envelope

    # Turn the rings about their own centers. Do not count the doubled
    # seam twice. The top three rings keep their exact authored coordinates.
    angle = np.deg2rad(lag) * np.clip((u - .046) / .954, 0., 1.)**1.5
    center = mesh[:, :-1].mean(axis=1, keepdims=True)
    dx, dy, dz = np.moveaxis(mesh - center, -1, 0)
    c, s = np.cos(angle), np.sin(angle)
    q = np.stack((c * dx + s * dz, dy, c * dz - s * dx), axis=-1)

    # Each meridian is an inextensible chain. Restore its individual
    # segment lengths before rotating the links in their local planes.
    rods = np.diff(q + center, axis=0)
    lengths = np.linalg.norm(np.diff(mesh, axis=0), axis=-1, keepdims=True)
    rods *= lengths / np.linalg.norm(rods, axis=-1, keepdims=True)
    x, y, z = np.moveaxis(rods, -1, 0)
    axis = q[1:] + q[:-1]
    radius = np.hypot(axis[..., 0], axis[..., 2])
    rx, rz = axis[..., 0] / radius, axis[..., 2] / radius

    # Split the pull between a directional swing and the flare on each side.
    # Give back a little depth in the front and rear panels as they open.
    along = (np.arange(len(x)) + .5) / len(x)
    flex = _rise(along, .068, .92)[:, None]
    pull = .67 * side[1:] * flex
    c, s = np.cos(pull), np.sin(pull)
    x, y = x * c + y * s, y * c - x * s
    width = spread[1:] * (1. - 1.36 * rz**2)
    if lift is not None:
        knee = (actor.legs[0].joint - pivot.WA)[[0, 2]]
        kx, kz = knee / max(1e-8, np.linalg.norm(knee))
        width += _rise(rx * kx + rz * kz, .245, .98) * lift[1:]
    # The same front panel settles over the bend of the knee on both
    # sides of the turn. This leaves the outer hem free to sail up without
    # exposing a notch between the underside of the thigh and the calf.
    panel = _rise(np.sqrt(.75) * rz - .5 * rx, -.326, .99)
    if lift is None:
        relax = .212 * _hold(phase[1:], 10791., 10804.6, 10812.7, 10820.)
    else:
        relax = .154 * _hold(phase[1:], 10875.75, 10884.35, 10891.5, 10899.67)
    settle = panel * relax * envelope * flex
    c, s = np.cos(settle), np.sin(settle)
    axis = .185
    forward = np.sqrt(1. - axis**2)
    component = axis * x - forward * z
    change = component * (c - 1.) + y * s
    x, y, z = x + axis * change, y * c - component * s, z - forward * change

    tilt = (rx * .33 * side[1:] + width) * flex
    c, s = np.cos(tilt), np.sin(tilt)
    radial = x * rx + z * rz
    change = radial * (c - 1.) + y * s
    links = np.stack((x + change * rx, y * c - radial * s, z + change * rz), axis=-1)
    result = mesh.copy()
    result[3:] = mesh[2] + np.cumsum(links[2:], axis=0)
    return result


def install():
    # At f10886.1 the main stage hands off to frontglass.sight. The two
    # actors subclass or alias pivot.Dance. Share the cloth descriptor so
    # the same fold continues through the reflection, with both cameras
    # and all the rig's original class identities intact.
    original = pivot.Dance.cloth
    if getattr(original, '_tulle334', False):
        return

    @cached_property
    def cloth(self):
        return _hem(self, original.func(self))

    cloth.__set_name__(pivot.Dance, 'cloth')
    cloth._tulle334 = True
    pivot.Dance.cloth = cloth
