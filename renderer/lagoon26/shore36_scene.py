"""Keep the circle in the same light from the sleeping moon to the distant bay.
Place after the existing eye layers. No change to camera or actor timing.
"""
from paper import S, mix, sk
import eyedream as dream
import daytide as bay


class PaperView:
    def __init__(self, v):
        self.v = v
        self.t = v.t

    def __getattr__(self, k):
        return getattr(self.v, k)


class Daylight(PaperView):
    """Only the colour of the large moon/cheek matte."""
    lit = False

    def disc(self, x, y, r, inv=False):
        self.lit = not inv and r >= 390.
        self.v.disc(x, y, r, inv)

    def all(self, c, a=1.):
        t = self.t
        if not self.lit or c not in (dream.L, dream.daylight(t)):
            return self.v.all(c, a)
        self.lit = False
        # Most of the rise now follows the moving boundary. Finish in
        # the original pale blue before even the first sleepy half-look.
        base = mix(dream.D, 0xff5578c5, S(t, 153.689, 154.065))
        tone = mix(base, dream.L, S(t, 153.91, 154.47))
        r = S(t, 153.79, 154.075)*(1.-S(t, 154.198, 154.423))
        if r < .001:
            return self.v.all(tone, a)
        # Let the cheek near the pendant receive soft light first.
        tint = sk.Paint(AntiAlias=True)
        cold = mix(tone, 0xff335793, .14*r)
        warm = mix(tone, 0xffffe4bf, .18*r)
        tint.setShader(sk.GradientShader.MakeLinear(
            [(1370., -20.), (750., 1110.)], [cold, tone, warm], [.0, .43, 1.]))
        self.v.c.drawPaint(tint)


class Penumbra(PaperView):
    """Unify the shadow outside the iris with the surrounding blue."""
    outside = False

    def clipshape(self, p, inv=False):
        self.outside = inv
        self.v.clipshape(p, inv)

    def all(self, c, a=1.):
        if self.outside and c == self.ink:
            s = self.t-bay.LIFT
            sky = mix(bay.MN, bay.D, S(s, -.331, .108))
            c = mix(bay.U, sky, S(self.t, 155.786, 156.083))
        self.outside = False
        self.v.all(c, a)


class Lines(PaperView):
    """Clear the column in reading order as the fabric rolls in."""
    def sing(self, key, x, y, size, ink, font, gap, first, last, **kw):
        row = first//2
        start = (156.012, 156.033, 156.061)[row]
        end = (156.154, 156.17, 156.177)[row]
        kw['a'] = 1.-S(self.t, start, end)
        self.v.sing(key, x, y, size, ink, font, gap, first, last, **kw)


def install():
    if getattr(dream, '_shore36', False):
        return
    close, field = dream.close, dream.field
    camera, blend = bay.Daybreak.camera, bay.blend

    def transit(v, t):
        return close(Daylight(v) if 153.689 < t < 154.47 else v, t)

    def face(v, t):
        return field(Daylight(v) if 153.689 < t < 154.47 else v, t)

    def aperture(obj, v):
        if not 155.786 < v.t < 156.327:
            return camera(obj, v)
        view = Penumbra(v)
        view.ink = mix(bay.U, bay.D, S(obj.shade, .487, 1.))
        return camera(obj, view)

    def column(v, a, fn, *args):
        if 155.995 < v.t < 156.184:
            if fn is dream.golden:
                a = 1.-S(v.t, 155.997, 156.139)
            if fn is dream.letters:
                return fn(Lines(v), *args)
        return blend(v, a, fn, *args)

    dream.close = transit
    dream.field = face
    bay.Daybreak.camera = aperture
    bay.blend = column
    dream._shore36 = True
