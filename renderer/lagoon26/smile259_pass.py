"""Lift the puppy's leaf across the paper and carry its smile through the turn.

Append after the current windturn56 stack. The camera, the exposure of the
puppy and the two independent ink charts remain on their original clocks.
"""
from functools import wraps
from math import exp
import sys

import numpy as np

import windturn56 as wind

S = wind.S


def _cup(projected, controls, pressure):
    """Curl the cross-ribs around the spine in the original camera space."""
    if pressure < 1.e-5:
        return projected
    result = projected.copy()
    # The 65 by 23 Blender cage comes first. Leave the tube that forms the
    # stalk alone. Undo the camera division before moving a single joint.
    sheet = result[:1495].reshape(65, 23, 4)
    points = sheet[:, :, :3].astype('f8')
    points[:, :, :2] *= sheet[:, :, 3:]
    ribs = np.diff(points[:, :, 1:], axis=1)
    rim = (np.arange(22) - 10.5) / 10.5
    span = np.linspace(0., np.pi, 65)
    theta = pressure * (.28 + .72*np.sin(span)**.678)[:, None] * rim
    c, s = np.cos(theta), np.sin(theta)
    y, z = ribs[:, :, 0], ribs[:, :, 1]
    turned = np.stack((y*c-z*s, z*c+y*s), axis=2)
    # Keep every cross-rib link at its authored length and pin row 11.
    curve = np.cumsum(turned, axis=1)
    points[:, 1:, 1:] = curve + (points[:, 11:12, 1:] - curve[:, 10:11])
    points[:, 0, 1:] = points[:, 1, 1:] - turned[:, 0]
    denom = 1. - (.0035+controls[0])*points[:, :, 2]
    sheet[:, :, :2] = points[:, :, :2] / denom[:, :, None]
    sheet[:, :, 2] = points[:, :, 2]
    sheet[:, :, 3] = denom
    return result


def _bank(before, pick, frame):
    source = before(pick, frame)
    if pick != 10 or not 3765.2 < frame < 3791.2:
        return source
    # Accelerate through the side view. The lifted lip then uncurls so
    # both eyes peek out together. Sample the old 240 Hz mesh at that time.
    d = frame - 3775.56
    window = S(frame, 3765.2, 3772.) * (1.-S(frame, 3782., 3791.2))
    turn = frame + window*.67*d*exp(-(d/4.5)**2)
    turn += .90*S(frame, 3776.32, 3778.75)*(1.-S(frame, 3779., 3787.))
    _, chart, mesh, controls = before(pick, turn)
    windward = S(frame, 3768., 3775.) * (1.-S(frame, 3776.1, 3782.8))
    mesh = _cup(mesh, controls, 1.021*windward)
    # The approach to the lens starts a fraction earlier, on the original
    # path. Blend distance back in before the leaf opens its eyes.
    approach = S(frame, 3765.3, 3774.9) * (1.-S(frame, 3775., 3789.))
    placement = source[0].copy()
    if approach > 0.:
        placement[3] = before(pick, frame+2.63*approach)[0][3]
    return placement, chart, mesh, controls


def _puff(plate, v, t):
    frame = t * 60.
    z, width, angle, fold = plate.pose(t)
    up = S(frame, 3756., 3764.5)
    start = plate.apply(726.+352.j, plate.mapping(frame, 7))
    pen = plate.lerp(start, 657.+411.j, up*.69)
    stem = z + plate.turn(angle)*width*(-.73+.1j*fold)
    if frame > 3765.:
        # Follow the actual free end of the cylindrical petiole as it turns.
        placement, _, mesh, _ = wind.pose(10, frame)
        x, y = mesh[-10:, :2].mean(axis=0)
        tip = z + plate.turn(angle)*placement[3]*complex(x, y)
        stem = plate.lerp(stem, tip, S(frame, 3765., 3768.6))
    direction = stem - pen
    span = max(1., abs(direction))
    gap = 12. + 11.*up
    end = stem - gap*direction/span
    pressure = plate.breath(frame, 3749.4, 3757.6, 3777.2)
    head = S(frame, 3748.94, 3756.82)
    tail = S(frame, 3757.2, 3776.6)
    bend = .204*span + .067*span*up
    curve = [pen, pen + direction*.318 + bend*(.835+.11j),
             end - direction*.405 - bend*(.571+.193j), end]
    weight = 7.32*1.32*S((span-gap)*(head-tail), 2., 29.)
    plate.ribbon(v, curve, tail, head, weight, .98*pressure)


def _print(plate):
    old_mask, old_air = plate.screen, plate.airfold
    outgoing = plate.draft.turner
    old_blend = outgoing.blend

    @wraps(old_mask)
    def mask(v, frame, pick):
        if pick == 7 and 3750.5 < frame < 3767.:
            # Keep the muzzle legible while the leaf escapes across the rim.
            hold = S(frame, 3750.5, 3756.7)*(1.-S(frame, 3756.9, 3767.))
            frame -= 2.07*hold
        return old_mask(v, frame, pick)

    @wraps(old_air)
    def air(v, t, pick):
        if pick == 7 and 3749.4 < t*60. < 3777.2:
            return _puff(plate, v, t)
        return old_air(v, t, pick)

    @wraps(old_blend)
    def lettering(v, alpha, fn, *args):
        if fn is plate.draft.leaf.lyrics and 3760. < v.t*60. < 3769.:
            # Only the left-hand reveal shifts, by 1.37 frames. The text,
            # syllable cues and the right-hand phrase are left untouched.
            alpha = S(v.t*60., 3761.93, 3767.39)
        return old_blend(v, alpha, fn, *args)

    plate.screen, plate.airfold, outgoing.blend = mask, air, lettering


def install():
    before = wind.pose
    if getattr(before, '_smile259', False):
        return

    @wraps(before)
    def pose(pick, n):
        return _bank(before, pick, n)

    pose._smile259 = True
    wind.pose = pose
    plate = sys.modules.get('paperlift56')
    if plate is not None and plate.draft.gust is plate.air:
        _print(plate)
