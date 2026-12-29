"""Night harbor. The window moon leaves six exposures as the star field turns.

Append after tidalchart on the SevenTides01 / Roadstead67_01 pair. The
original water, beacon, lyrics and the late handoff are unmodified.
"""
from functools import wraps

import ns_harbor as h
import tidalchart

_PHASE = (.293, .5, .712, 1., 1.288, 1.5, 1.707)
_RATE = (.207, .209, .244, .288, .244, .209, .207)


def _ramp(t, duration=10.):
    """Integral of a smoothstep velocity, in 60 Hz frames."""
    if t <= 0.:
        return 0.
    if t >= duration:
        return t - .5 * duration
    u = t / duration
    return duration * u**3 * (1. - .5*u)


def _travel(frame):
    # Turn with the lighthouse (8221). Ease through full light at the
    # peak of the existing water reflection (8260), without stopping.
    path = _ramp(frame - 8220.) - _ramp(frame - 8290.)
    held = _ramp(frame - 8248.5) - _ramp(frame - 8261.5)
    return max(0., min(6., (path - .34*held) * 6. / (70. - .34*13.)))


def _phase(j):
    # Use the same seven exposures, with a continuous rate of waxing.
    i = min(5, int(j))
    u = j - i
    a, b = _RATE[i:i+2]
    phase = h.lerp(_PHASE[i], _PHASE[i+1], h.S(u))
    return phase + u*(1.-u)*((1.-u)*a - u*b)


def _light(v, q, j, z, radius, alpha, color, first):
    # Keep the incoming moon's off-axis halo while it turns.
    if first > 0.:
        spot = z + h.turn(22.-34.*q.rotation)*radius*.611
        h.pool(v, *h.xy(spot), radius*2.41, radius*2.21, 0xffffdd9b, .091*alpha*first)
        h.pool(v, *h.xy(spot), radius*1.3, radius*1.51, 0xffffe5c1, .158*alpha*first)
    if first >= 1.:
        return
    level = .55 + .45*h.event(q.u, .269+j*.27, .894)
    for scale, gain in ((2.1, .091), (1.37, .115)):
        h.pool(v, *h.xy(z), scale*radius, scale*radius, color, alpha*gain*level*(1.-first))


def _expose(v, q):
    frame = q.t * 60.
    j = _travel(frame)
    warm = h.S(frame, 8216., 8228.) * (1.-h.S(frame, 8294., 8308.))
    for i in range(6):
        # Wait a little over one diameter, so that bright limbs never fuse.
        if j-i < .473:
            break
        # The trailing half moon has no next transit to finish its fade.
        alpha = h.S(j-i, .473, 1. if i == 5 else 1.084)
        z = q.location(i)
        _light(v, q, i, z, 32., alpha, h.P, 1. if not i else 0.)
        h.crescent(v, z, 32., _PHASE[i], h.P, alpha, (-10.+3.3*i) if i else -12.)

    first = 1. - h.S(j, 0., .96)
    bright = .303 + .697*h.S(j, 0., 2.82)*(1.-h.S(j, 3.12, 6.))
    light = .417 + .420*bright
    color = h.mix(h.mix(h.C, h.P, q.rotation), h.C, light*warm)
    tangent = h.lerp(-10.+j*3.3, h.lerp(22., -12., q.rotation), first)
    phase = _phase(j) + .047*(1.-q.rotation)
    home, radius = q.first_moon
    z = q.location(j) + (home-q.location(0))*first
    radius = 32. + (radius-32.)*first
    _light(v, q, j, z, radius, 1., color, first)
    h.pool(v, *h.xy(z), 3.08*radius, 3.08*radius, color, .168*bright*warm)
    if warm > .001:
        v.dot(*h.xy(z), radius, 0xff7692d1, warm*.083)
    h.crescent(v, z, radius, phase, color, 1., tangent)

    # Carry the original fine gold rule at the same angular speed. Match
    # its inlet tangent, settle the tip, then return it to the old arc.
    d = h.res(frame, 8216., 8232.)
    lead = .32*(1.-h.S(d)) + d*10.4*(1.-d)**2
    length = h.lerp(4.+j*20.+lead, 125.7*h.S(q.u, .093, 2.089), h.S(frame, 8295., 8307.))
    angle = 203. + 6.*q.progress
    v.arc(*h.xy(h.PIN), 345., angle, length, h.P, 1.96, .72)
    if .03 < length < 125.699:
        x, y = h.pt(*h.xy(h.PIN), 345., angle+length)
        v.dot(x, y, 3.1, h.P, .79*(1.-h.S(frame, 8300., 8307.)))


def install():
    old = tidalchart.arc
    if getattr(old, '_arc256', False):
        return

    @wraps(old)
    def arc(v, q):
        if 8216. < q.t*60. < 8309.:
            return _expose(v, q)
        return old(v, q)

    arc._arc256 = True
    tidalchart.arc = arc
