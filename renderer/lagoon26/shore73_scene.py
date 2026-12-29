"""Separate the far bank, the travelling cloud and the rising kitten.

Install last in RainWink01 and RainWink02. Keep the covered sun, lightning,
eye keys, lettering, ear contact and drop timing on the existing exposure.
"""
from functools import wraps
import weather as sky
import wx_rain as rain
import wx_solar as sunlight
from paper import S, lerp, mix


def _sheet(t):
    # Redistribute the tilt across the existing paper wipe. Zero displacement
    # and velocity at both ends. The near sheet clears the eye line before
    # the tip of the ear meets the cloud.
    if not 32.508 < t < 33.111:
        return 0.
    u = (t - 32.508) / .67
    return (134.*(2.*u-1.)-8.)*(4.*u*(1.-u))**2*(1.-S(t, 33.027, 33.111))


def _track(path):
    # Join the original screen-space keys with their actual incoming and
    # outgoing velocities. Use only a portion of that curve, retaining the
    # existing upward bank and the tilt timed to the kitten's look.
    a, b = 32.511, 33.054

    def key(t):
        h = .0001
        slope = (path(t+h)[:2] - path(t-h)[:2]) / (2.*h)
        return path(t)[:2], slope*(b-a)

    start, leave = key(a)
    stop, arrive = key(b)

    @wraps(path)
    def crossing(t):
        p = path(t)
        if not a < t < b:
            return p
        u = (t-a)/(b-a)
        through = lerp(start, stop, S(u)) + u*(1.-u)*((1.-u)*leave-u*arrive)
        f = max(0., (t-32.554)/.50)
        drift = (2.*f-1.)*(4.*f*(1.-f))**2
        out = p.copy()
        out[0] = lerp(p[0]+38.*drift, through[0]+7.*(4.*u*(1.-u))**2, .59)
        out[1] = lerp(p[1]+29.*drift, through[1], .208)
        return out

    return crossing


def install():
    if getattr(sky, '_shore73_scene', False):
        return
    coast, paper, field, wall = sunlight.coastclouds, rain.down, sky.blue, rain.wall

    @wraps(coast)
    def far(v, t):
        if 32.508 < t < 33.178:
            # Distant puffs lag behind the pan. The unmodified wave-shaped
            # paper edge occludes them before they could cross the two faces.
            with v.at(0., 1247.*.649*S(t, 32.508, 33.178)):
                return coast(v, t)
        return coast(v, t)

    @wraps(paper)
    def front(v, t):
        offset = _sheet(t)
        if offset:
            with v.at(0., offset):
                return paper(v, t)
        return paper(v, t)

    @wraps(field)
    def hold(v, t):
        # Cancel the shift on the outgoing sky, particularly the typography.
        offset = _sheet(t)
        if offset:
            with v.at(0., -offset):
                return field(v, t)
        return field(v, t)

    @wraps(wall)
    def air(v, l, t, r, b, colors, stops):
        if 32.532 < v.t < 33.111 and colors[0] == rain.SKY:
            weight = .272*S(v.t, 32.532, 32.742)*(1.-S(v.t, 32.937, 33.111))
            colors = [mix(colors[0], 0xff6a96df, weight), *colors[1:]]
        return wall(v, l, t, r, b, colors, stops)

    sky.path = _track(sky.path)
    sunlight.coastclouds = far
    sky.blue = hold
    rain.down = front
    rain.wall = air
    sky._shore73_scene = True
