"""Two looks before the rain. Add after RainPocket01 and MackerelSky01.

The moving sky, lettering, cloud body, light and first tap keep the old clock.
Only the foreground camera and the two performers' eyelines lead the tap.
"""
from dataclasses import replace
from functools import wraps
from paper import S, lerp
import weather as sky
import drizzlemate as cat


def _hold(t, a, b, c, d):
    return S(t, a, b) * (1. - S(t, c, d))


def _lead(t):
    # The near plane enters below the film gate, then settles before the
    # page behind it. Rejoin the background on its position AND velocity
    # when the lids start to close, well before the ears absorb the tap.
    a, b = 32.59, 33.118
    if t >= b:
        return 0.
    u = (t - a) / (b - a)
    z = (b - 32.486) / .692
    velocity = -1247. * 6. * z * (1. - z) / .692
    y = lerp(730., 1247. + sky.shift(b), S(u))
    y += (b - a) * u * (1. - u) * (-2390. * (1. - u) - velocity * u)
    y -= 58. * _hold(t, 32.655, 32.922, 32.926, 33.114)
    return (y - (1247. + sky.shift(t))) * S(t, 32.551, 32.645)


def _follow(t, p, b):
    if not 32.551 < t < 33.262:
        return p, b
    # Eyes find the cloud before the head catches up. Pitch releases
    # into the old recoil. Reset the gaze inside the existing blink.
    neck = _hold(t, 32.551, 32.645, 32.906, 33.154)
    lift = _hold(t, 32.700, 32.902, 33.018, 33.189)
    aim = _hold(t, 32.692, 32.821, 33.175, 33.262)
    arc = S(t, 32.895, 33.108)
    target = complex(.657 - .77 * arc, -.806 - .183 * arc)
    q = b.pose
    pose = replace(q, yaw=q.yaw + 19.608 * neck,
                   pitch=q.pitch - 17.716 * lift, roll=q.roll - 8.0152 * lift,
                   target=lerp(q.target, target, .973 * aim))
    return p + 1j * _lead(t), replace(b, pose=pose)


def install():
    if getattr(cat.at, '_shore52', False):
        return
    actor, expression = cat.at, sky.cloudface

    @wraps(actor)
    def tracking(t):
        return _follow(t, *actor(t))

    @wraps(expression)
    def glance(v, t):
        if not 32.508 < t < 33.170:
            return expression(v, t)
        # Keep the original keys and drawing. Let the cloud notice the
        # ears on the left before relaxing into a smile and a soft hat.
        delay = .236 * _hold(t, 32.508, 32.900, 32.919, 33.170)
        aim = _hold(t, 32.526, 32.843, 32.871, 33.122)
        with v.at(-27.36 * aim, 22.89 * aim, 1., -4.36 * aim):
            return expression(v, t - delay)

    tracking._shore52 = True
    cat.at = tracking
    cat.ears.cache_clear()
    sky.cloudface = glance
