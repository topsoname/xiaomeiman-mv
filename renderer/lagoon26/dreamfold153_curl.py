"""One sleeping smile on the moon. Append after the active oa_scene reel.

Leave the daylight wake-up, rocking cradle, breathing track and free paw
untouched. All fields live on the original mooncat cel, before its single
sample, moon occlusion and gold tint. No new art or exposure overrides.
"""
from functools import lru_cache
from math import radians

import numpy as np
import motion
import oa_cradle as cradle

S = cradle.S
E = motion._ease


def _sleep(frame):
    # Drowsy at reveal. The smile catches the inhalation, arrives just
    # before the ear, then softens a little as the cheek settles.
    k = S(frame, 9148.5, 9177.46)
    k = .648*k + .352*S(k, .124, .866)
    hold = S(frame, 9171., 9185.)*(1.-S(frame, 9186., 9205.))
    soften = S(frame, 9183., 9209.54)*(1.-.13*S(frame, 9210., 9223.83))
    return 1.-k-.039*hold+.133*soften


def _lid(r, a, b, far):
    f = r.patch((501, 394, 717, 612) if far else (302, 517, 542, 693), 3)
    axis = (b-a)/abs(b-a)
    u = ((f.x-a.real)*axis.real + (f.y-a.imag)*axis.imag)/abs(b-a)
    v = -(f.x-a.real)*axis.imag + (f.y-a.imag)*axis.real

    # Independent fits of the two original ink lines in local chord
    # coordinates. Let the tangent run through each tapered end.
    z = np.clip(u, 0., 1.)
    s = 2.*(z+.0315*np.tanh((u-z)/.0315))-1.
    h = 1.-s*s
    if far:
        arc = .60+h*(28.644+.216*s-h*(15.086+.731*s-5.757*h))
    else:
        arc = .826+h*(24.935+3.559*s-h*(7.934+2.083*s-2.335*h))
    keep = E(-.242, -.046, u)*E(1.22, 1.041, u)
    # The first whisker lies just under the lower edge of the far
    # field. Keep all six whiskers out of the eyelid performance.
    clamp = E(25.-6.6*h, -21.+25.5*h, v)*E(-95., -34., v)
    down = (arc+16.28*h-21.95)*.999
    weight = .964 if far else 1.
    bend = down*keep*clamp*weight

    def pose(t):
        return _sleep(t*60.-(1.56 if far else 0.))

    f.pose(pose, -axis.imag*bend, axis.real*bend)

    # Turn each ink tip's local normal as it curls. This retains the
    # narrow ends of the original brush stroke, avoiding a sheared hook.
    def slope(line):
        dy, dx = np.gradient(line)
        return (dx*(f.x.shape[1]/f.rect[2])*axis.real +
                dy*(f.y.shape[0]/f.rect[3])*axis.imag)
    rest = -arc
    target = rest+down*weight
    A, B = slope(rest), slope(target)
    ra, rb = np.sqrt(1.+A*A), np.sqrt(1.+B*B)
    k = B/(1.+B*B)-A/(ra*rb)
    gap = v-target
    band = gap/(1.+(gap/10.2)**4)*keep*clamp*.784
    du, dv = k*band, (A*k+ra/rb-1.)*band
    f.pose(lambda t: pose(t)**2, -axis.real*du+axis.imag*dv,
           -axis.imag*du-axis.real*dv)
    # Let the pressure travel in from the cheek. Both lines should never
    # become two straight bars together, even on the in-between drawings.
    wave = 2.6*h*s*keep*clamp*1.66*(1 if far else -1)
    def crossing(t):
        k = pose(t)
        return 4.*k*(1.-k)
    f.pose(crossing, -axis.imag*wave, axis.real*wave)


def _rest(r):
    f = r.patch((81, 130, 741, 831), 6)
    x, y = f.x, f.y
    # Pin the bridge of the tucked paw. The near cheek is slightly
    # compressed on the exhale. The top of the head follows 55 ms later.
    ledge = 744.-56.*np.exp(-((x-466.)/123.)**2)
    taper = E(ledge+2., ledge-94., y)
    face = E(125., 227., x)*E(722., 595., x)*E(139., 238., y)
    h = .765*face*taper
    far = E(501., 321., y)
    yaw = radians(-1.35*.92)
    dx, dy = -(y-690.)*yaw-3.94, (x-463.)*yaw+10.83
    def weight(n):
        inhale = S(n, 9151.2, 9173.9)*(1.-S(n, 9176.4, 9192.7))
        nest = S(n, 9178.52, 9207.8)*(1.-.199*S(n, 9208.6, 9223.71))
        return nest-.219*inhale
    f.pose(lambda t: weight(t*60.), dx*h*(1.-far), dy*h*(1.-far))
    f.pose(lambda t: weight(t*60.-3.3), dx*h*far, dy*h*far)


def _bind(r):
    cradle.bind(r)
    _rest(r)
    _lid(r, 368.+649.j, 480.+606.j, False)
    _lid(r, 560.+554.j, 651.+480.j, True)


@lru_cache(1)
def actor():
    return motion._Rig('mooncat', _bind)


def install():
    old = cradle.kit
    if getattr(old, '_dreamfold153', False):
        return
    if not getattr(cradle.dream, '_oa_cradle', False):
        raise RuntimeError('Install dreamfold153_curl after oa_scene')
    class Sleeper:
        def render(self, canvas, t, *args, **kw):
            kit = actor if 9120.81 < t*60. < 9233.92 else old
            return kit().render(canvas, t, *args, **kw)
    cat = Sleeper()
    def sleep():
        return cat
    sleep._dreamfold153 = True
    cradle.kit = sleep
