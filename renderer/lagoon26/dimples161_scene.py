"""The kitten settles into her hair as the hand supports its back."""
from functools import lru_cache, wraps

import numpy as np
import motion
from acting_body import ramp
from acting_curves import Curve
from paper import Paper, sk


# Her middle fingers find the haunch first. The kitten closes its eyes
# near f6008 and its back lifts through f6022. Relax once between those beats.
_REST = Curve(5998.6, 0., 6002.85, .072, 6007.67, .411, 6013.18, .862,
              6019.8, 1., 6024.7, .921, 6030.32, .637, 6036.58, .279,
              6044., .062, 6052.48, 0.)


def _foot(t):
    return _REST(t * 60.)


def _cheek(t):
    return _REST(t * 60. - 1.33)


def _tips(t):
    return _REST(t * 60. - 2.18) - _cheek(t)


def _bind(r):
    # Join the existing shoulder field. The eyes and linework are sampled
    # once, with the original performance and the new weight shift combined.
    f = next(k for k in r.fields if k.rect[:2] == (290, -56))
    x, y = f.x, f.y
    pad = (ramp(548., 594., x) * ramp(725., 663., x)
           * ramp(213., 281., y) * ramp(412., 340., y))
    toes = ramp(304., 342., y) * pad
    # The paw broadens a little at the tips as it accepts weight.
    f.pose(_foot, 9. * (-.30 * pad + .010 * (x - 624.) * toes),
           9. * (pad - .258 * toes))

    # Keep the flower and hand contacts on their original tracks.
    across = ramp(323., 390., x) * ramp(785., 688., x)
    base = ramp(312., 219., y)
    base *= 1. - ramp(216., 283., y) * ramp(540., 464., x)
    soft = across * base
    f.pose(_cheek, (-1.4 + .032 * (y - 227.)) * soft,
           (10.7 - .032 * (x - 572.)) * soft)
    # Preserve both existing ear arcs with a slight delay at their tips.
    ends = soft * ramp(148., 34., y)
    f.pose(_tips, 2. * .032 * (y - 227.) * ends, .57 * 10.7 * ends)


@lru_cache(None)
def _pads():
    sf = sk.Surface(94, 78)
    c = sf.getCanvas()
    c.clear(0)
    c.translate(-580., -294.)
    v = Paper(c)
    # The three curves are drawn in the source paw's coordinates.
    for part in ([(592., 318.), (593., 327., 598., 333., 607., 334.),
                  (607., 339.), (601., 341., 593., 336., 592., 318.), ()],
                 [(610., 331.), (612., 340., 623., 345., 635., 339.),
                  (636., 344.), (629., 351., 612., 352., 610., 331.), ()],
                 [(639., 334.), (644., 340., 655., 334., 660., 319.),
                  (659., 334., 643., 354., 639., 334.), ()]):
        v.curve(part, 0xffffffff)
    return sf.makeImageSnapshot().toarray()[:, :, 3].astype('f') / 255.


def _shade(out, t):
    amount = .361 * _foot(t)
    if amount < .00001:
        return
    roi = out[294:372, 580:674, :3]
    # Warm reflected colour stays inside the cream fur.
    w = (amount * _pads() * ramp(163., 227., roi[:, :, 2].astype('f')))[:, :, None]
    peach = np.array([133., 160., 235.], 'f')
    roi[:] = np.clip(roi + (peach - roi) * w + .5, 0., 255.).astype('uint8')


def install():
    perform = motion.perform
    if getattr(perform, '_dimples161', False):
        return
    face = motion.animate_face

    @wraps(perform)
    def gesture(r, n):
        perform(r, n)
        if n == 'crown':
            _bind(r)

    @wraps(face)
    def shade(name, t, out, *a, **kw):
        res = face(name, t, out, *a, **kw)
        if name == 'crown':
            _shade(out, t)
        return res

    gesture._dimples161 = True
    motion.perform = gesture
    motion.animate_face = shade
    motion._rig.cache_clear()
