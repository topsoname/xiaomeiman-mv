"""Keep the window reflections registered during the turn into the carriage.

Append to Packet55_11, Packet55_12 and Packet55_13 after handrail26 and
conch30_enamel. The existing aperture clips the three original strips.
The glare outside this pane, distant view, hand grips and iris are unchanged.
"""
from functools import wraps

import coastline as sea
import rollingglass as glass
from paper import C, S, sk


_CORNERS = ((-780., -371.), (780., -371.), (780., 371.), (-780., 371.))


def _image(frame):
    # Rectify the lip (51 mm in front of the glass) into glass coordinates.
    # Parallel planes on a shared ray differ by a scale about the foot of
    # the camera normal. Read that scale and translation from the original
    # Horizons04 projections, even at subframes of a fast travelling shot.
    rig = glass.rig.sample(frame / 60.)
    inverse = sk.Matrix()
    if not glass.transform(rig['glass']).invert(inverse):
        raise ValueError('Streetcar glass could not be rectified')
    rim = inverse.mapPoints([sk.Point(*p) for p in rig['frame']])
    m = sum(p.x() * x + p.y() * y for p, (x, y) in zip(rim, _CORNERS))
    m /= 4. * (780. ** 2 + 371. ** 2)
    lateral = .25 * sum(p.x() + p.y() / 3. for p in rim)
    # Mirror the light 24 cm behind the pane. Reference the width to the
    # established 2.626 m view. Each diagonal is a line x + y/3 = constant.
    k = .24 / .051
    den = m + k * (m - 1.)
    factor = (1. + .24 / 2.626) * m / den
    offset = -k * lateral / den
    weight = S(frame, 2780.9, 2788.) * (1. - S(frame, 2812., 2819.25))
    return 1. + weight * (factor - 1.), weight * offset


def install():
    prior = sea.varnish
    if getattr(prior, '_carriage197', False):
        return

    @wraps(prior)
    def varnish(v, q, fold=0.):
        f = 60. * v.t
        if fold or not 2780.9 < f < 2819.25:
            return prior(v, q, fold)
        scale, slide = _image(f)
        for base, width in ((184., 65.), (1475., 37.), (1546., 99.)):
            mid = base + .25 * q.drift + 39.
            x = 960. + scale * (mid - 960.) + slide
            u = x + scale * width
            # The enlarged opening reaches y=983 during the push. Run
            # past that edge so the seal itself ends each reflection.
            v.poly([(x + 143., 43.), (u + 143., 43.),
                    (u - 198., 1066.), (x - 198., 1066.)], C, 0., .133)

    varnish._carriage197 = True
    sea.varnish = varnish
