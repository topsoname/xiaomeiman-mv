"""Tapered catch K5. Let a gentle stroke finish the existing catch on the second laugh.

Append after V76 Pillow67_01 and Lilt82_01. Reuse crownhand's palm,
shadows, skin and ink. There is no extra contact mark, tail or animation
of the kitten's face. The shoulder mode shares the existing single sample.
"""
from functools import wraps

import numpy as np
import crownhand
import motion
from acting_body import ramp
from paper import S


BEGIN, END = 5997.26, 6038.25
# Bank, fan, short finger, central clearance, stroke, stagger, preload,
# pad rotation, coat. K5 keeps a light line on the upper knuckle.
CATCH = (2.15, .863, .831, 1.02, 1.22, 1.11, .97, 1.11, .638)


def _turn(links, angle):
    x, y, z = np.moveaxis(links, -1, 0)
    c, s = np.cos(angle), np.sin(angle)
    return np.stack((x*c - y*s, x*s + y*c, z), axis=-1)


def _stroke(t, model, weight):
    n = t*60.
    if not BEGIN < n < END:
        return model
    bank, fan, short, lift, slide, lag, catch, pad, _ = weight

    def hold(a, b, c, d):
        return S(n, a, b) * (1. - S(n, c, d))

    # First the two central pads, then the edge fingers cup the fur.
    rest = hold(BEGIN, 6008.12, 6024.7, 6036.57)
    up = hold(5998.95, 6009.36, 6023.3, 6033.64)
    lower = hold(5999.31, 6009.12, 6025.45, 6036.27) * short
    near = hold(BEGIN, 6007.76, 6025.92, 6036.91)
    touch = hold(5997.84, 6006.28, 6007.55, 6016.07) * catch
    flow = np.array([hold(6003.48+q, 6020.41+q, 6023.5+q, 6036.83+q)
                     for q in (-1.427*lag, -.61*lag, 0., 1.162*lag)]) * slide

    # All four rays are swung from the same original wrist. Rebuild the
    # three phalanges of each from their original vectors, with no stretch.
    origin, old = model[0], model[-2]
    finger = old.copy()
    wrist = bank*rest - .46*flow
    hinge = wrist + np.array((-1.32*up, -.52*lift*near, -.429*near, .958*lower))
    finger[:, 0] = origin + _turn(old[:, 0] - origin, np.radians(hinge))
    flex = np.array([(.551*up, -1.513*up, -3.63*up*fan),
                     (-.24*near, .074*near, -.668*near*pad),
                     (.36*near, -.655*near, -1.27*near),
                     (2.913*lower, -.91*lower, -1.928*lower)])
    flex += flow[:, None] * np.array([(1.074, 2.813, 4.797),
                                      (1.265, 2.385, 5.21),
                                      (1.17, 2.37, 4.91),
                                      (.983, 2.51, 4.49)])
    flex += touch * np.array([(.46, -1.23, -1.52), (.26, -.48, -1.17),
                              (.417, -.71, -1.65), (.412, -.98, -1.33)])
    links = _turn(np.diff(old, axis=1), np.radians(flex + wrist[:, None]))
    finger[:, 1:] = finger[:, :1] + np.cumsum(links, axis=1)
    return (*model[:-2], finger, model[-1])


def _response(rig, depth):
    # Narrow strip at the upper contact only. The adjacent lower pad
    # already compresses the coat in noon35_nuzzle.
    f = next(a for a in rig.fields if a.rect[:2] == (234, -56))
    x, y = f.x, f.y
    across = x - 897. - .32*(y-247.)
    band = ramp(-52., -19., across) * ramp(37., 12., across)
    area = band * ramp(171., 208., y) * ramp(318., 281., y)
    cushion = area * np.exp(-((y-252.)/23.)**2)
    rise = area * np.exp(-((y-217.)/19.)**2)

    def settle(t):
        n = t*60.
        return depth * S(n, 6001.43, 6010.12) * (1. - S(n, 6024.19, 6034.87))

    f.pose(settle, -4.53*cushion + 2.44*rise, 2.17*cushion - .477*rise)


def _mount(weight):
    before, gesture = crownhand.pose, motion.perform
    if getattr(before, '_plume463', False):
        return

    @wraps(before)
    def pose(t, left):
        old = before(t, left)
        return old if left else _stroke(t, old, weight)

    @wraps(gesture)
    def perform(rig, name):
        gesture(rig, name)
        if name == 'crown':
            _response(rig, weight[-1])

    pose._plume463 = True
    crownhand.pose, motion.perform = pose, perform
    motion._rig.cache_clear()


def install():
    _mount(CATCH)
