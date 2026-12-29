"""Follow the white kitten's tail into the little finger, 56.85 to 57.57 s.

Append after handhold207_scene on Pledge72_01, _02, _03. The original
poses, exposure times and subsequent touch are all evaluated in place.
"""
from contextlib import contextmanager
from contextvars import ContextVar
from functools import wraps
from math import exp, log, pi

import numpy as np

import handhold207_scene as bench
import purring
import summer
import wakeglint
from paper import C, L, N, R, S, lerp, sk
from reflection import density


def _camera(n, p):
    # Dolly about the little finger. Let the pan lead slightly so the
    # dark tuft has room to turn upwards while the white body grows.
    bx, by = bench._anchor(p)
    start = bench._ease(n, 3401., 3451.1)
    end = bench._ease(n, 3438., 3504.)
    arc = S(n, 3412., 3454.)
    lift = .82*S(n, 3411., 3441.) + .18*arc
    z = exp(lerp(log(1. + .154*start), log(2.975 + .389*end), arc))
    x = lerp(bx + 7.*start, 1046. - 73.*end, arc)
    y = lerp(by - 4.*start, 642. + 41.*end, lift)
    return (z, x, y), .6*arc + .4*lift


def _coast(v, n, u, progress):
    # The far sea travels less than the seat. The horizon, lighthouse
    # and ferry stay on one plane all the way into the existing close-up.
    t = bench._ease(n, 3438., 3514.)
    h = lerp(409., -39. + 27.*t, progress)
    eye = lerp(959., 976. + 63.*t, progress)
    z = exp(progress*log(1.884 + .122*t))
    sigma = 1.16*S(n, 3413., 3425.)*(1. - S(n, 3439., 3454.))
    with bench._focus(v, sigma), v.at(959., h, z):
        v.c.translate(-eye, -409.)
        v.all(L)
        v.dot(918., 302. + 82.*(1. - summer.bay.rising(u))*(1. - progress), 158., R)
        summer.bay.sky(v, u, 1.)
        summer.bay.air(v, u)
        summer.bay.water(v, u, 1.)


def _border(v, n, cy, r, pose):
    if n >= 3436.:
        v.dot(959., cy, r + 12., N, 1., 3.36)
        return
    # Close the lower arc behind the seat, only once the ankles clear it.
    opening = S(n, 3414., 3425.)
    deck = pose[2] - 17.*pose[0] + lerp(24., -18., opening)
    top = lerp(deck, cy + r + 31., S(n, 3428., 3436.))
    end = top + lerp(11., 52., opening)
    tint = sk.GradientShader.MakeLinear([(0., top), (0., end)], [N, N & 0xffffff])
    pen = sk.Paint(AntiAlias=True, Style=sk.Paint.kStroke_Style, StrokeWidth=3.36, Shader=tint)
    v.c.drawCircle(959., cy, r + 12., pen)


@contextmanager
def _aperture(v, n, cy, r):
    # Bring the feet and the two outside posts into the existing paper
    # opening. Keep the hair neatly inside its top and leave both lyrics free.
    a = S(n, 3415., 3434.)
    if a <= 0.:
        yield
        return
    if a >= 1.:
        with v.at():
            v.disc(959., cy, r)
            yield
        return
    with v.at():
        contour = sk.Path()
        contour.addCircle(959., cy, r)
        contour.addRect(sk.Rect.MakeLTRB(-20., cy, 1940., 1300.))
        v.c.clipPath(contour, sk.ClipOp.kIntersect, True)
        v.c.saveLayer(None, None)
        try:
            yield
            inner = r + 315.*(1. - a)**1.64
            outer = inner + 256.*(1. - a)**.98
            scale = outer + 1.
            fade = sk.GradientShader.MakeRadial(
                (959., cy), scale,
                [0, 0, sk.ColorSetA(0, int(255.*.51*a*a)), 0xff000000, 0xff000000],
                [0., r/scale, inner/scale, outer/scale, 1.])
            v.c.drawPaint(sk.Paint(Shader=fade, BlendMode=sk.BlendMode.kDstOut))
        finally:
            v.c.restore()


def _waterlight(v):
    # Carry just the navy tip across the dark apron. Follow its actual
    # moving spine, with the return light strongest on the lower left.
    n = v.t*60.
    k = S(n, 3421., 3429.)*(1. - S(n, 3438., 3449.))
    if k <= 0.:
        return
    p, side, width = purring.spine(purring.wrap(v.t - 55.034, 'day'))
    head = 54
    ramp = np.linspace(0., 1., len(p) - head)[:, None]
    axis = side[head:]
    bounce = np.array([-.76, .65])[:, None]
    shift = 1.36*(axis @ bounce)*ramp
    radius = width[head:, None] + 2.18*ramp**.63
    left = p[head:] + axis*(radius + shift)
    right = p[head:] - axis*(radius - shift)
    tangent = np.array([side[-1, 1], -side[-1, 0]])
    a = np.linspace(0., pi, 36)[1:-1, None]
    arc = np.cos(a)*side[-1] + np.sin(a)*tangent
    tip = p[-1] + arc*(radius[-1] + 1.36*(arc @ bounce))
    with v.at():
        v.clip(586., 967., 418., 206.)
        v.poly([tuple(x) for x in np.concatenate([left, tip, right[::-1]])],
               0xff94c6f1, 0., .581*k)


def install():
    place, direct = summer.at_the_pier, wakeglint.details
    if getattr(place, '_tailwind293', False):
        return
    light = ContextVar('tailwind293', default=0.)

    @wraps(direct)
    def rim(v, surface, pix, night, mode):
        k = light.get()
        if not k or night or mode != 6:
            return direct(v, surface, pix, night, mode)
        _waterlight(v)
        if k >= 1.:
            return bench._sunward(v, surface, pix)
        # Two lights on a single pose. Use complementary premultiplied
        # weights so the edge changes without a second face or hand.
        v.c.saveLayer(None, None)
        try:
            with density(v, 1. - k):
                direct(v, surface, pix, night, mode)
            add = sk.Paint(BlendMode=sk.BlendMode.kPlus)
            add.setAlpha(round(255.*k))
            v.c.saveLayer(None, add)
            try:
                bench._sunward(v, surface, pix)
            finally:
                v.c.restore()
        finally:
            v.c.restore()

    @wraps(place)
    def scene(v, u, p):
        n = 60.*v.t
        if not 3411.00001 < n < 3453.99999:
            return place(v, u, p)
        pose, progress = _camera(n, p)
        room = S(n, 3411., 3428.)*(1. - S(n, 3430., 3454.))
        cy, r = 461. + 13.44*room, 375. + 42.*p + 22.4*room
        v.all(C)
        with v.at():
            v.disc(959., cy, r)
            _coast(v, n, u, progress)
            v.box(372., pose[2] + 33.*pose[0], 1226., 340., 0xff101f42)
        _border(v, n, cy, r, pose)
        token = light.set(S(n, 3419., 3436.))
        try:
            with _aperture(v, n, cy, r):
                bench._compose(v, u, p, *pose, summer.pair)
        finally:
            light.reset(token)
        summer.words(v)

    scene._tailwind293 = True
    summer.at_the_pier, wakeglint.details = scene, rim
