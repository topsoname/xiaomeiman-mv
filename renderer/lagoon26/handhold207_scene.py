"""Where the girl and the cat finally touch, 56.68 to 59.30 s.

Append to Leeward01 (from 3396), Leeward02 and Pinky59_01.
Use the original animation in two framings. Match the sea through
the opening until the existing scene takes it back onto the paper.
"""
from contextlib import contextmanager
from contextvars import ContextVar
from functools import wraps
from math import pi

import numpy as np

import firstshore
import floatlight
import purring
import summer
import wakeglint
from paper import C, N, S, lerp, sk, sampler
from reflection import density


def _ease(n, a, b):
    d = max(0., min(1., (n - a) / (b - a)))
    return d*d*d*(10. + d*(-15. + 6.*d))


@contextmanager
def _focus(v, sigma):
    if sigma < .38:
        yield
        return
    pen = sk.Paint()
    pen.setImageFilter(sk.ImageFilters.Blur(sigma, sigma, sk.TileMode.kDecal))
    v.c.saveLayer(sk.Rect.MakeLTRB(245., -88., 1655., 1160.), pen)
    try:
        yield
    finally:
        v.c.restore()


def _anchor(p):
    # The little finger in the existing bench drawing, in stage coordinates.
    return 1002. + (726.-512.)*(619.+27.*p)/1536., 819.+7.*p


def _compose(v, u, p, z, x, y, draw):
    bx, by = _anchor(p)
    with v.at(x, y, z):
        v.c.translate(-bx, -by)
        draw(v, u, p)


def _reflected(v):
    # Only the navy tip needs reflected light against the bench apron.
    # Follow the actual spline, taper at both the root and the hand.
    contact = _ease(60.*v.t, 3452., 3473.)
    p, s, w = purring.spine(purring.wrap(v.t - 55.034, 'day'))
    i = 52
    extra = 2.32*(1. - .67*contact)
    r = w[i:] + extra*np.linspace(0., 1., len(p)-i)**.7
    a = p[i:] + s[i:]*r[:, None]
    b = p[i:] - s[i:]*r[:, None]
    tangent = np.array([s[-1, 1], -s[-1, 0]])
    angles = np.linspace(0., pi, 25)[1:-1, None]
    cap = p[-1] + r[-1]*(np.cos(angles)*s[-1] + np.sin(angles)*tangent)
    curve = np.concatenate([a, cap, b[::-1]])
    with v.at():
        v.clip(596., 955., 377., 223.)
        v.poly([tuple(x) for x in curve], 0xff98b9e0, 0., .708*(1. - .58*contact))


def _sunward(v, surface, pix):
    # Keep the inherited interior light. Narrow the silhouette to its
    # sun-facing edge so it stays feathered even in close-up.
    im = surface.makeImageSnapshot()
    _reflected(v)
    col = 0xfffbeac8
    rim = wakeglint.shift(pix[:852, :, 3], -.74, -1.41)
    tint = sk.GradientShader.MakeLinear(
        [(0., 600.), (0., 852.)],
        colors=[col, col, col & 0xffffff], positions=[0., .41, 1.])
    paint = sk.Paint(AntiAlias=True, Shader=tint)
    paint.setAlphaf(.398)
    v.c.drawImage(wakeglint.skin(wakeglint.soft(rim, .53)), 0., 0., sampler('best'), paint)
    v.c.drawImage(im, 0., 0., sampler('best'))
    floatlight.rim(v, pix, False)


class _RoundExit:
    """Let the original aperture clear the old horizontal bench mask."""
    def __init__(self, v):
        self.v = v

    def __getattr__(self, name):
        return getattr(self.v, name)

    def clip(self, x, y, w, h, *args):
        if x == -1500. and y == -700. and w == 3000.:
            h = max(h, 1220.)
        return self.v.clip(x, y, w, h, *args)


def install():
    wide, actors = summer.at_the_pier, summer.pair
    if getattr(wide, '_handhold207', False):
        return
    coast, original_turn = firstshore.shore, firstshore.turn
    light = wakeglint.details
    close = ContextVar('handhold207_close', default=False)

    @wraps(light)
    def rim(v, surface, pix, d, mode):
        if d or mode != 6 or not close.get():
            return light(v, surface, pix, d, mode)
        return _sunward(v, surface, pix)

    def sea(v, n):
        # The apparent horizon moves less than the hand. Rejoin the exact
        # shore transform before the edges start changing into a photo.
        d = _ease(n, 3438., 3514.)
        q = S(n, 3522., 3557.)
        h = lerp(-52., 113.*767./926., S(v.t, 59.135, 60.079))
        horizon = lerp(-39. + 27.*d, 461. + h, q)
        z = lerp(1.884 + .122*d, 1., q)
        eye = lerp(976. + 63.*d, 959., q)
        with v.at(959., horizon, z):
            v.c.translate(959. - eye, -h)
            coast(v)

    def hand(v, u, p):
        n = v.t*60.
        drift = _ease(n, 3517., 3559.)
        s = _ease(n, 3438., 3504.)
        z = 2.975 + .389*s
        x = 1046. - 73.*s - 42.*drift
        y = 642. + 41.*s + 43.*drift
        token = close.set(True)
        try:
            with _focus(v, 17.4*S(n, 3528., 3556.)):
                # Continue the bench in shadow below its visible front edge.
                v.box(372., y + 33.*z, 1226., 340., 0xff101f42)
                _compose(v, u, p, z, x, y, actors)
        finally:
            close.reset(token)

    @wraps(wide)
    def scene(v, u, p):
        n = v.t*60.
        if not 3401. < n < 3522.4:
            return wide(v, u, p)
        v.all(C)
        # Nearly a cut, on the 57.40 downbeat. Close the space below
        # the aperture first so the bench legs cannot hang in the air.
        start, end = 3440.45, 3445.1
        k = S(n, start, end)
        big = _ease(n, 3401., end + 6.)
        mid = (start + end) * .5
        r = 375. + 42.*p
        if k < 1.:
            with _focus(v, 6.1*S(n, start - 3., mid + .25)):
                summer.vista(v, u, p, 959., 461., r, 1., 1.)
                bx, by = _anchor(p)
                _compose(v, u, p, 1. + .154*big, bx + 7.*big, by - 4.*big, actors)
                w = S(n, 3436.5, 3443.6)
                if w > 0.:
                    with v.at():
                        v.disc(959., 461., r, True)
                        # Keep the opacity blend off both columns of type.
                        v.clip(459., -88., 995., 1248.)
                        v.all(C, w)
                    v.dot(959., 461., r + 12., N, w, 3.36)
        if k > 0.:
            with density(v, k):
                v.all(C)
                with _focus(v, 6.1*(1. - S(n, mid - .41, end + 3.))):
                    with v.at():
                        v.disc(959., 461., r)
                        sea(v, n)
                        hand(v, u, p)
                    v.dot(959., 461., r + 12., N, 1., 3.36)
        summer.words(v)

    @wraps(coast)
    def film(v):
        n = 60.*v.t
        if not 3522.3 < n < 3558.:
            return coast(v)
        with v.at(-959., -461.):
            sea(v, n)

    @wraps(actors)
    def pair(v, u, p):
        n = 60.*v.t
        if not 3522.3 < n < 3558.:
            return actors(v, u, p)
        # firstshore.turn gives actors .293 of the pan. Complete the rest
        # here so the moving frame remains an exact occluder.
        x, y, angle, r, _, _ = firstshore.coastward(v.t)
        with v.at(959. + .707*(x - 959.), 461. + .707*(y - 461.), 1., angle):
            v.c.translate(-959., -461.)
            v.disc(959., 461., r)
            hand(v, u, p)

    @wraps(original_turn)
    def turn(v):
        return original_turn(_RoundExit(v) if 58.706 <= v.t < 59.30 else v)

    scene._handhold207 = True
    summer.at_the_pier, summer.pair = scene, pair
    firstshore.shore, firstshore.turn = film, turn
    wakeglint.details = rim
