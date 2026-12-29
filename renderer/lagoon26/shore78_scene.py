"""Paper sail, 156.5–161.6 s. Let the warm water move as the ship comes past.

Install last, after oa_scene and the scene-specific boat and lantern treatments.
The old cool ripples, the boat, both lamp reflections and all exposure keys are
left to their original painters.
"""
from functools import lru_cache, wraps
from math import sin, cos, tau

from paper import C, P, S, rseed
import night
import oa_dawn


@lru_cache(maxsize=1)
def _slopes():
    # Sample the same stream as the original glints after its cool wavelets.
    rng = rseed(101)
    for _ in range(110):
        rng.random()
        rng.random()
    return tuple((i, rng.random()**1.6, rng.uniform(-1., 1.)) for i in range(39))


def _facet(v, x, y, w, h, ink, alpha, tilt):
    if alpha <= .002:
        return
    skew = .11*w*tilt
    v.curve([
        (x-w, y),
        (x-.42*w, y-.07*h, x-.43*w+skew, y-.48*h, x+skew, y-.49*h),
        (x+.42*w+skew, y-.49*h, x+.55*w, y-.11*h, x+w, y),
        (x+.51*w, y+.11*h, x+.30*w-skew, y+.37*h, x-.67*skew, y+.41*h),
        (x-.34*w, y+.446*h, x-.47*w, y+.096*h, x-w, y), ()
    ], ink, a=alpha)


def _sunpath(v, u, horizon, strength):
    f = v.t*60.
    near = S(f, 9451., 9513.)*(1.-S(f, 9586., 9638.))
    recede = S(f, 9581., 9639.)
    # Keep the glints low while the cat looks across to the left lantern.
    turn = S(f, 9561., 9586.)*(1.-S(f, 9618., 9651.))
    beam = oa_dawn.pose(v.t).beam
    for i, k, s in _slopes():
        z = ((i+.49+.23*s)/39.)**1.26
        # Each facet drifts downwind. Hide the return beyond both soft shoulders.
        lateral = (.526*i+1.264+.08*s-(.209+.185*z)*u+1.) % 2.-1.
        halfspan = (112.+185.*z)*(.936+.21*near-.131*recede)
        x = beam+halfspan*lateral
        # Use the opposing swells of h_sail.sea_line at this projected depth.
        crest = tau*(x+91.*u)/1570.
        phase = i*4.131+1.911*k+u*(3.406+.74*s-.517*z)+.724*sin(1.479*crest)
        catch = .5+.5*sin(phase)
        drift = 7.63*sin(crest)+2.53*sin((x-91.*u)*tau/910.+1.6)
        y = horizon+6.+(1094.-horizon)*z+(1.6+5.7*z)*cos(.772*phase+2.197*i)+z*drift
        light = S(1078.-y, 5.8, 32.)*(1.-S(abs(lateral), .46, .972))*strength
        if light <= .002:
            continue
        w = (29.+75.*z)*(.40+.93*catch)*(1.-.112*recede)
        h = (3.93+12.35*z)*(.78+.38*catch)
        _facet(v, x, y, w, h, P if i%3 == 1 else C, (.225+.765*catch)*light,
               sin(i*2.29+u*.74))
        if i in (6, 17, 24, 28, 34):
            r = (7.05+10.84*z)*S(catch, .081, .925)
            a = light*S(catch, .266, .831)*(1.-.622*turn)
            if r >= .4 and a >= .003:
                v.star(x, y, r, C, a*S(1079.-y-1.36*r, 0., 15.), 0, 1.36)


def install():
    original = night.glittering
    if getattr(original, '_shore78_water', False):
        return

    @wraps(original)
    def glittering(v, u, y, x, seed, top, shine=1.):
        f = v.t*60.
        if seed != 101 or not 9390.52 < f < 9695. or shine < .001:
            return original(v, u, y, x, seed, top, shine)
        take = S(f, 9390.52, 9424.)
        original(v, u, y, x, seed, top, shine*(1.-take))
        _sunpath(v, u, y, shine*take)

    glittering._shore78_water = True
    night.glittering = glittering
