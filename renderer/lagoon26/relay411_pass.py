"""#411. The cat's ear, a weighted enamel pin and the glance before the wink.

Append after the existing V67 blocks. Camera, shutter, titles, timing and
gate stay on the original track. No new plates or secondary image files.
"""
from dataclasses import replace
from functools import lru_cache, wraps
from math import cos, sin, radians
import numpy as np
from indicate import keys, turn
from paper import S, sk

# Three independent beats. The reply can be left out without re-baking the pin.
THROW = True
PIN = True
REPLY = True

_EAR = ((-4.7, 0., 0.), (2.55, -8.15, 0.), (8.48, 7.45, 0.),
        (14.35, -1.12, 0.), (20.48, 0., 0.))
# An additive Hermite path in screen units, against the original lens axis.
# Both position and velocity are zero at detachment and at the last key.
_PATH = ((2.46, 0., 0., 0., 0.), (6.1, -10., 4., -3.8, 1.7),
         (8.1, -15.4, 9.1, 0., 2.2), (11.3, -11., 9., 3.8, -1.9),
         (15., 4., 1., 2.3, -1.8), (19.6, 8., -8., 0., -1.),
         (24., 5., -6., -1.58, 1.3), (29., -2., 1., 0., 0.),
         (40., 0., 0., 0., 0.))
_X = tuple((t, x, u) for t, x, y, u, v in _PATH)
_Y = tuple((t, y, v) for t, x, y, u, v in _PATH)
_SPIN = ((2.46, 0., 0.), (8.15, -5.4, 0.), (15.8, 9.7, 0.),
         (27.3, 2.8, -.8), (35.8, 0., 0.))
_BANK = ((2.46, 0., 0.), (7.8, 10., 0.), (13.5, -4., 0.), (23.4, 0., 0.))


def _throw(h, paper):
    import cabinet
    import kitlook
    import sorrel
    if getattr(h, '_throw411', False):
        return
    old_tilt, old_seat = kitlook.tilt, sorrel.socket
    old_pose, old_path, old_paint = cabinet.portrait, h.blossom, sorrel.paint
    release = h.PIN * 60.
    clock = old_pose(h.PIN)[2].age

    def frame(age):
        # Cabinet's ear clock advances at .871 seconds per screen second.
        return release + (age-clock)*(60./.871)

    @wraps(old_tilt)
    def tilt(s, t):
        a = old_tilt(s, t)
        n = frame(t)
        if s < 0. and 11170.3 < n < 11195.48:
            return a + keys(n-11175., _EAR)
        return a

    @wraps(old_seat)
    def seat(yaw, pitch, age, style=None):
        z = old_seat(yaw, pitch, age, style)
        n = frame(age)
        if 11170.3 < n < 11190.:
            # Slide the mount up the ear in its local plane as the cat
            # springs up. Leave a little fur between petal and eyelid.
            k = S(n, 11170.3, 11177.9)*(1.-S(n, 11181., 11190.))
            z += (-1.65-6.63j)*k*turn(.72*keys(n-11175., _EAR))
        return z

    @wraps(old_pose)
    def portrait(t):
        f, r, p = old_pose(t)
        n = t*60.
        if 11175.15 < n < 11193.:
            k = S(n, 11175.15, 11183.7)*(1.-S(n, 11189.1, 11193.))
            p.eye += (-.365-.322j)*k
        return f, r, p

    @wraps(old_path)
    def flight(t):
        z, r, a = old_path(t)
        n = t*60.
        if release < n < 11215.:
            u = n - 11175.
            z += .73*complex(keys(u, _X), keys(u, _Y))
            a += .77*keys(u, _SPIN)
        return z, r, a

    @wraps(old_paint)
    def pin(v, c, r, axes, f=None, wear=1., border=0.):
        n = v.t*60.
        if release < n < 11198.4 and not border:
            bank, lean, roll = axes
            da = .77*keys(n-11175., _BANK)
            axes = bank-.43*da, lean+da, roll
        return old_paint(v, c, r, axes, f, wear, border)

    kitlook.tilt, sorrel.socket = tilt, seat
    cabinet.portrait, sorrel.paint = portrait, pin
    h.blossom = paper.blossom = flight
    h.detachment.cache_clear()
    h._throw411 = True


def _phase(n):
    # The tilt opens before the pin stops. The outer petals keep their
    # spin for another beat, with a single critically damped-looking rest.
    def rise(a, b):
        u = max(0., min(1., (n-a)/(b-a)))
        return u**3 * (10.-u*(15.-6.*u))

    def settle(a, b):
        u = max(0., min(1., (n-a)/(b-a)))
        return (1.-u)**2.4 * (1.+2.4*u)

    tilt = -13.85*rise(11263.5, 11272.93)*settle(11272.93, 11278.96)
    roll = (-2.9*rise(11264.52, 11269.13) + 8.7*rise(11269.13, 11274.25))
    roll *= settle(11274.25, 11279.25)
    bend = 5.*rise(11267.25, 11274.25)*settle(11274.25, 11278.97)
    return tilt, roll, bend


def _rotate(axis, a):
    x, y, z = axis
    s, c = sin(radians(a)), cos(radians(a))
    cross = np.array([[0., -z, y], [z, 0., -x], [-y, x, 0.]])
    return c*np.eye(3) + (1.-c)*np.outer(axis, axis) + s*cross


def _spring(p, tilt, roll, bend):
    # Unproject CamelliaSailA back to Blender space. The last three
    # vertices are the mount, face and normal guide. Never translate the mount.
    d = radians(-69.)
    shaft = (cos(d), -sin(d), 0.)
    side = np.array([shaft[1], -shaft[0]])
    rotate = _rotate(shaft, tilt) @ _rotate((0., 0., -1.), roll)
    origin = np.array([960., 540.])
    focal = np.array([2220., -2220.])
    world = np.empty_like(p)
    world[:, 2] = -p[:, 2]
    world[:, :2] = (p[:, :2]-origin)*p[:, 2:]/focal
    joint = world[-3].copy()
    world -= joint
    if abs(bend) > .0001:
        # Bend along a shallow cylinder, keeping the petal arc lengths.
        k = radians(bend)
        u = world[:, :2] @ side
        world[:, :2] += (np.sin(k*u)/k-u)[:, None]*side
        world[:, 2] += (1.-np.cos(k*u))/k
    world = world @ rotate.T + joint
    world[:, 2] *= -1.
    world[:, :2] = world[:, :2]/world[:, 2:]*focal + origin
    return world, rotate


def _mount(h, paper, g):
    import enamel58 as en
    if getattr(h, '_mount411', False):
        return
    sample0, under0, replace0 = en.sample, en.under, en.replace
    glint0 = g.roundel
    begin, fade, end = 11263.5, 11278.3, 11279.685

    @lru_cache(maxsize=6)
    def project(t):
        p, q, key, normal, pin = sample0(t)
        bank, roll, bend = _phase(60.*t)
        p, rotate = _spring(p, bank, roll, bend)
        q = q.copy()
        q[0] += bank
        q[2] += roll
        return p, q, key, rotate @ normal, pin

    def sample(t):
        return project(t) if begin < t*60. < end else sample0(t)

    def under(v, t):
        # Keep the original ink covered until the projected rim has come
        # to rest. Use exactly the same cut and navy as the existing plate.
        n = 60.*t
        if n < 11275.5 or n >= end:
            return under0(v, t)
        k = 1.-S(n, fade, end)
        z = paper.brooch(t)[0]
        with v.at(z.real, z.imag, 1., 353.31):
            if k < 1.:
                v.c.saveLayerAlpha(None, round(k*255.))
            v.path(en.section(), 0xff172848)
            v.path(en.section(), 0xff172848, 5.35)
            if k < 1.:
                v.end()

    def transfer(v, t, old):
        n = 60.*t
        if not 11270.2 < n < end:
            return replace0(v, t, old)
        if n < fade:
            return en.cameo(v, t)
        a = round(255.*(1.-S(n, fade, end)))
        if a < 1:
            return old(v, t)
        x, y, r = sample(t)[4][:3]
        with v.at():
            v.clip(x-2.39*r, y-2.39*r, 4.78*r, 4.78*r)
            v.c.saveLayer(None, None)
            v.c.saveLayerAlpha(None, 255-a)
            old(v, t)
            v.end()
            mix = sk.Paint(BlendMode=sk.BlendMode.kPlus)
            mix.setAlpha(a)
            v.c.saveLayer(None, mix)
            en.cameo(v, t)
            v.end()
            v.end()

    def glint(v, t):
        n = 60.*t
        if not 11265.52 < n < end:
            return glint0(v, t)
        # The lamp tracks the projected tips, not the drawing behind them.
        p, _, _, _, pin = sample(t)
        x, y, r, a = pin
        u = 73./r
        rim = p[:1440].reshape(9, 160, 3)[-2]
        z = (rim[16::32, :2]-[x, y]) @ np.array([1., 1j])
        tips = np.stack((u*abs(z), np.degrees(np.angle(z))-a), axis=-1).ravel()
        hub = p[1440:-3].reshape(7, 72, 3)[-2, :, :2]
        size = np.ptp(hub, axis=0)*u
        lamps = g.enamel.at(t, g.initial, 11256) if n < 11276. else g.enamel.data(t)
        weight = S(t, 187.759, 187.869)*S(t, 188.087, 188.001)
        with v.at():
            v.clipshape(en.ring(rim))
            with v.at(x, y, 1./u, a):
                g.enamel.facet(v, t, lamps, tips, size, weight*.883)

    en.sample, en.under, en.replace, g.roundel = sample, under, transfer, glint
    h._mount411 = True


def _reply():
    import acting_eyes as eyes
    import sunwink
    if getattr(eyes, '_reply411', False):
        return

    def adjust(draw):
        @wraps(draw)
        def aperture(c, n, t, side, E, model, q, lower, close):
            f = t*60.
            if n == 'peace' and 11265.7 < f < 11285.35:
                # Look at the approaching pin then back to the shutter.
                # Hold the main reflection near the cornea, clear of the lash.
                x, y, w, h, a = model.pupil
                u = S(f, 11265.7, 11271.36)*(1.-S(f, 11278.55, 11285.35))*w/36.
                dx, dy = -7.64*u, -6.9*u
                factors = (0., .54, .815)
                spots = tuple((cx+dx*k, cy+dy*k, *s)
                              for (cx, cy, *s), k in zip(model.spots, factors))
                model = replace(model, pupil=(x+dx, y+dy, w, h, a), spots=spots)
            return draw(c, n, t, side, E, model, q, lower, close)
        return aperture

    eyes.aperture = adjust(eyes.aperture)
    sunwink.aperture = adjust(sunwink.aperture)
    eyes._reply411 = True


def install():
    import aureole as h
    import heliograph as paper
    if not getattr(paper, '_gilt27', False):
        if THROW:
            _throw(h, paper)
        return
    if PIN and getattr(h, '_cameo58', False):
        import gilt27h as g
        _mount(h, paper, g)
    if REPLY:
        _reply()
