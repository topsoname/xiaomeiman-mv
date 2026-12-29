"""Carry the close-up of the sea in her eye into the viewfinder portrait.

Append after iris147_penumbra on Afloat65_01 and Afloat65_02 only.
Keep the existing blink, iris, ferry projection, hand performance,
camera pivot and sung text. The moving iris supplies the lens scale.
"""
from functools import wraps

import irisfield28 as field
import noon71_viewfinder as pose
import viewline as eye
from paper import N, S, lerp, res, sk


_IN, _OUT = 3093.2, 3117.7


def _fade(v, start, stop, colours, positions=None):
    paint = sk.Paint(AntiAlias=True, BlendMode=sk.BlendMode.kDstIn)
    paint.setShader(sk.GradientShader.MakeLinear([start, stop], colours, positions))
    v.c.drawPaint(paint)


class _Cheek:
    """Let the coral warm up with the face, after it leaves the large eye."""
    def __init__(self, v, n):
        self.v = v
        self.light = 1. - .284*S(n, 3099., 3105.4)*(1. - S(n, 3107.2, 3113.9))

    def poly(self, pts, ink, sw=0., a=1., close=False):
        return self.v.poly(pts, ink, sw, a*self.light, close)


class _Register:
    """Bring the eyebrow and the three cheek strokes onto their final pins."""
    def __init__(self, v, t, d):
        self.v = v
        n = self.n = t*60.
        self.amount = S(n, 3095.6, 3105.2)
        # Reuse the same three drawn marks and their landing coordinates.
        # Only the interpolation into these marks precedes the old reveal.
        self.marks = pose.Portrait(_Cheek(v, n), t, d)
        self.marks.n = 3108.6 + 6.5*max(0., min(1., (n-3097.25)/(3108.04-3097.25)))

    def __getattr__(self, name):
        return getattr(self.v, name)

    def poly(self, pts, c, sw=0., a=1., close=False):
        if c == eye.R and len(pts) == 52:
            a *= 1. - .338*S(self.n, 3097.3, 3105.7)*(1. - S(self.n, 3108.2, 3114.))
            return self.marks.poly(pts, c, sw, a, close)
        return self.v.poly(pts, c, sw, a, close)

    def _arc(self, start, end):
        out = []
        for x, y, u, v in zip(start[::2], start[1::2], end[::2], end[1::2]):
            out.extend((lerp(x, self.marks.scale*(u-697.), self.amount),
                        lerp(y, self.marks.scale*(v-444.), self.amount)))
        return tuple(out)

    def curve(self, path, ink, sw=0., a=1.):
        # The lash tips are also four curves, but on the opposite side.
        if self.n < 3110.7 and ink == N and len(path) == 5 and path[0][0] < -240.:
            path = [self._arc(p, q) for p, q in zip(path, pose.BROW)]
            a *= 1. - .208*S(self.n, 3096.4, 3103.5)*(1. - S(self.n, 3106.1, 3111.))
        return self.v.curve(path, ink, sw, a)


def _portrait_alpha(n, original):
    # Soft maximum between the early light and the existing portrait reveal.
    light = .822*S(n, _IN, 3112.11)
    band = max(0., .168 - abs(light-original))
    ease = S(n, 3105., 3109.)*(1. - S(n, 3114., 3117.))
    return round(255*(max(light, original) + band*band/(4.*.168)*ease))


def _feather(v, n, bx, by, w, target, soft):
    share = S(n, 3105.1, _OUT)
    dx = lerp(-39. - 872.*.142*w, -216. + 76.*soft, share)
    dy = lerp(-68. - 33.*w, -142. + 82.*soft, share)
    sx = lerp(.924, .853, share)
    sy = lerp(.89, 1.18, share)
    radius = lerp(248. + 141.*w, target-211., share)
    span = lerp(270. + 142.*w, 316. + 14.*soft, share)
    with v.at(bx+dx, by+dy, sx, 0., sy):
        eye.brush(v, 0., 0., radius, span)

    # Hold the upper hand back until her fringe and cheek are visible.
    # At the right, feather the wrist before it can reach the lyrics.
    end = S(n, 3109.1, _OUT)
    if end < .9999:
        _fade(v, (1145.+226.*end, 0.), (1396.+78.*end, 0.),
              [0xffffffff, 0xdbffffff, 0x23ffffff, 0x00ffffff], [0., .23, .80, 1.])
    if n < 3111.2:
        strength = 1. - .58*(1. - S(n, 3102.4, 3111.2))
        tone = round(255.*strength)*0x1000000 + 0xffffff
        _fade(v, (0., by-1.011*872.*w), (0., by-.602*872.*w), [tone, 0xffffffff])


def install():
    original, optical, cel = eye.planes, field.lens, eye.makesmile
    if getattr(original, '_coach214', False):
        return

    @wraps(optical)
    def lens(t, d, z, w, q):
        before = optical(t, d, z, w, q)
        n = 60.*t
        if not _IN < n < _OUT:
            return before
        # Portrait eye width and macro width are 872*z and 872*w.
        # Start in the same projection, then join the original close pose.
        return lerp(before, w/z, 1. - S(n, 3108.2, _OUT))

    @wraps(original)
    def planes(v, t, d, bx, by, w):
        n = 60.*t
        if not _IN < n < _OUT:
            return original(v, t, d, bx, by, w)
        x, y, z, _ = eye.case(t)
        q = pose.LENS
        delta = q.breath*(1. - S(t, 51.947, 52.237))
        prior = optical(t, d, z, w, q)
        k = S(t, 51.749, 51.887)*(1. - S(t, 51.935, 52.282))
        opacity = d.breath(t+delta)*(1. - k*(.43+.24*q.parallax)*S(w/z/prior, 1.071, 1.979))
        alpha = _portrait_alpha(n, opacity)
        if alpha < 1:
            return
        soft = S(t, 51.713, 51.856)*(1. - S(t, 51.924, 52.283))
        radius = d.radial(t+.947*delta)*lerp(1., q.shoulder, soft)
        with v.at():
            v.c.saveLayerAlpha(None, alpha)
            try:
                with v.at(bx, by, lens(t, d, z, w, q)):
                    v.c.translate(-x, -y)
                    eye.stage.framegirl(v, res(t, eye.WINK, eye.WINK+eye.DURATION))
                _feather(v, n, bx, by, w, radius, soft)
                # Hide the underlying brow until the live arc has landed.
                s = S(t, q.draw, d.delay[1]-.182*q.breath)
                tuck = 1. - S(n, 3105.2-3.26, 3105.2+2.04)
                if s < 1.:
                    with v.at(bx, by-w*126.*tuck, w, 0., w*(.733+.361*tuck)):
                        eye.brush(v, 0., 19., d.guard*552.*(1.-s)-s*176., 177., True)
            finally:
                v.c.restore()

    @wraps(cel)
    def draw(v, t, d):
        if 3095.6 < t*60. < 3115.11:
            v = _Register(v, t, d)
        return cel(v, t, d)

    planes._coach214 = True
    eye.planes, field.lens, eye.makesmile = planes, lens, draw
