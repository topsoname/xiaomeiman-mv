"""V61 #304. The paw touch stays on print 06 while the pin settles into her hair.

Append to the existing Nap75_01 through Nap75_05 specs after encore226_pass.
Use the existing shutter of the living print to release the flower when it
wakes. The original jump, printed negative, pillow and album are unmodified.
"""
from functools import lru_cache, wraps

import cv2
import numpy as np
import paper
from paper import Paper, sk, S, lerp
from indicate import turn, xy
import petalcatch as cat
import encore226_pass as card
import flutter6_pose as pose
import flutter6_hand as paw
import flutter6_sky as sky
from flutter6_lids import blink
import motion
import rose171_scene as rose


def _wake(n):
    # #226 hands the bed a print with an eased, normalised wake parameter.
    # The flower lifts first, then the paw relaxes back to its album pose.
    u = max(0., min(1., (n - 4397.) / 31.))
    return u, u * (.64 + .36 * u)


def _toe(t):
    anchor, side, roll = pose.pounce(t)
    outer = paw.Arm(t).joint(56.7, 302.) - (627. + 627.j)
    return anchor - outer.conjugate() * (side / 1254.) * turn(roll)


@lru_cache(1)
def _rig():
    """One mesh from the outgoing performance into contact and back to #06."""
    def bind(rig):
        pose.follow(rig)
        card.face.mount(rig)

    rig = motion._Rig('jump', bind)
    rig.name = 'flutter6_reach'
    for field in rig.fields:
        evaluate = field.evaluate
        strike = evaluate(cat.ACT, field.buf).copy()
        rest = evaluate(cat.SNAP, field.buf).copy()

        def at(t, work, evaluate=evaluate, strike=strike, rest=rest):
            n = t * 60.
            weight = card.window(n)
            if weight < 1.:
                dst = evaluate(card.cap(n), work)
                if weight > 0.:
                    cv2.addWeighted(dst, 1. - weight, strike, weight, 0., dst=dst)
                return dst
            dst = work[:strike.shape[0] * strike.shape[1]].reshape(strike.shape)
            _, release = _wake(n)
            if release > 0.:
                cv2.addWeighted(strike, 1. - release, rest, release, 0., dst=dst)
            else:
                np.copyto(dst, strike)
            return dst

        field.evaluate = at
    return rig


def _kitten(v, n, frame, weight, clock, u, release):
    if weight == 1. and u == 0.:
        # This is the actual in-between, including the compressed pad and lids.
        return pose.live(v, cat.ACT)

    def joint(a, b, c):
        return lerp(a, lerp(b, c, release), weight)

    arm, touch, rest = [paw.Arm(t) for t in (frame, cat.ACT, cat.SNAP)]
    for key in ('length', 'rotation', 'curl', 'press', 'elbow', 'xs', 'ys'):
        value = joint(getattr(arm, key), getattr(touch, key), getattr(rest, key))
        setattr(arm, key, value)
    arm.rotation2 = arm.rotation + arm.curl
    arm.pivot = paw.ROOT + (paw.WRIST - paw.ROOT) * arm.length * turn(arm.rotation)
    arm.B = turn(arm.rotation2)
    src = paper.imagefile('jump')
    data = np.array(src)
    surface = pose.motion_eyes._surface(data)
    cel = Paper(surface.getCanvas(), clock)
    arm.draw(cel)
    cel.c.drawImage(pose.light(), 0., 0.)
    del cel, surface
    motion.animate_face('jump', clock, data, lambda *args: False, True)
    closing = min(cat.ACT, 71.487 + .182 * S(n, 4332.1, 4347.7))
    blink(data, lerp(closing, 71.707 + .197 * u, S(u, 0., .067)))
    ink = sk.Image.fromarray(data, src.colorType(), src.alphaType(), copy=True)
    states = [pose.pounce(t) for t in (frame, cat.ACT, cat.SNAP)]
    z, side, angle = [joint(*values) for values in zip(*states)]
    with v.at(*xy(z), -1., angle, 1.):
        v.c.translate(-.5 * side, -.5 * side)
        _rig().render(v.c, n / 60., ink, side, side, sk.Paint(AntiAlias=True),
                      paper.sampler('linear'), True)


def _ink(v, n, frame, weight, u, release):
    """Develop from the pressed lobe after the moving flower clears the paper."""
    progress = S(n, 4335.9, 4347.8)
    if progress < .0001:
        return
    clock = lerp(cat.ACT, cat.SNAP, release)
    offset = (_toe(frame) - _toe(cat.ACT)) * (1. - weight)
    center = sky.blossom(clock)[0]
    if u > 0.:
        launch = sky.blossom(cat.ACT)[0]
        rest = sky.blossom(cat.SNAP)[0]
        path = lerp(launch, rest, u) + u * (1. - u) * (39. - 42.j)
        offset += path - center
    with v.at(*xy(offset)):
        stamp = Paper(v.c, clock, v.k)

        def expose():
            # Reverse #171's enamel-to-flat hand-off on waking. Mix the two
            # coverages once on a clear layer so the rim stays opaque.
            level = round(255. * S(clock * 60., rose.LOW, 4284.87))
            if level == 255:
                return rose.petals(stamp, rose.PAPER)
            if not level:
                return sky.floret(stamp)
            with stamp.at():
                stamp.clip(center.real - 112., center.imag - 112., 224., 224.)
                stamp.c.saveLayerAlpha(None, 255)
                for alpha, shaped in ((255 - level, False), (level, True)):
                    blend = sk.Paint(BlendMode=sk.BlendMode.kPlus)
                    blend.setAlpha(alpha)
                    stamp.c.saveLayer(None, blend)
                    if shaped:
                        rose.petals(stamp, rose.PAPER)
                    else:
                        sky.floret(stamp)
                    stamp.end()
                stamp.end()

        if progress >= 1.:
            return expose()
        x, y = xy(center)
        box = sk.Rect.MakeLTRB(x - 99., y - 97., x + 99., y + 97.)
        v.c.saveLayerAlpha(box, 255)
        expose()
        mask = sk.Paint(BlendMode=sk.BlendMode.kDstIn)
        front = center - 175. + 350. * progress
        mask.setShader(sk.GradientShader.MakeLinear(
            [xy(front - 100. - 38.j), xy(front + 100. + 38.j)],
            [0xffffffff, 0xc0ffffff, 0x34ffffff, 0x00ffffff], [0., .37, .69, 1.]))
        v.c.drawRect(box, mask)
        v.end()


def _develop(v, n):
    frame, weight = card.cap(n), card.window(n)
    u, release = _wake(n)
    clock = lerp(frame, lerp(cat.ACT, cat.SNAP, release), weight)
    sky.air(Paper(v.c, clock, v.k))
    _ink(v, n, frame, weight, u, release)
    _kitten(v, n, frame, weight, clock, u, release)


def _edge(v):
    n = v.t * 60.
    if not 4329.5 < n < 4354.:
        return
    # Advance only the weight of the existing outline and shadow. Preserve the
    # projection, corner curl, viewfinder, registration number and edge light.
    normal = S(n, 4340.9, 4354.)
    delta = S(n, 4329.5, 4342.1) - normal
    if delta < .001:
        return
    x, y, _, _ = card.surface(v.t)
    line = card.outline(x, y)
    with v.at():
        v.clipshape(line, True)
        for offset, spread, strength in [(4.6, 6.2, .193), (1.7, 1.36, .154)]:
            ink = paper.pm(0xff485d8b, strength * delta)
            ink.setMaskFilter(sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle, spread))
            v.c.drawPath(card.outline(x - 1.32 * offset, y + 1.53 * offset), ink)
    v.path(line, 0xff284669, 1.69, .677 * delta / (1. - .677 * normal))


def _ease(n, a, b):
    u = min(1., max(0., (n - a) / (b - a)))
    return u**3 * (10. + u * (-15. + 6. * u))


def flight(n):
    """Small lift with no change of slope or acceleration at either join."""
    lift = _ease(n, 4320.58, 4331.8) * (1. - _ease(n, 4331.8, 4353.3))
    curl = _ease(n, 4328.1, 4342.6) * (1. - _ease(n, 4342.6, 4353.35))
    return (17. - 21.j) * lift - (8. + 2.j) * curl


def install():
    if getattr(card.place, '_posy304', False):
        return
    intro0, negative0, place0, loose0 = card.intro, card.negative, card.place, cat.floret

    @wraps(intro0)
    def intro(v, n):
        if n <= 4325.2:
            return intro0(v, n)
        with v.at(0., -44.):
            extra = 68. * S(n, 4351., 4335.)
            v.clip(-360. - extra, -360., 720. + extra, 720.)
            v.c.scale(720. / 1030., 720. / 1030.)
            v.c.translate(-633., -483.)
            _develop(v, n)

    @wraps(negative0)
    def negative(v, k):
        if k >= 1.:
            return negative0(v, k)
        with v.at():
            cat.snap(v)
            _develop(v, 4397. + 31. * k)

    @wraps(place0)
    def place(v):
        place0(v)
        _edge(v)

    @wraps(loose0)
    def loose(v):
        delta = flight(v.t * 60.)
        if not delta:
            return loose0(v)
        with v.at(*xy(delta)):
            loose0(v)

    place._posy304 = True
    card.intro, card.negative, card.place, cat.floret = intro, negative, place, loose
    card.film.cache_clear()
