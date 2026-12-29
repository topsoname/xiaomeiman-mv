"""Borrow the transparent neck's cool light on the far side of the ink only."""
from paper import S, mix, sk, shape


class _Pane:
    def __init__(self, v, y, radius, tint, weight):
        self.v = v
        self.top = (-202. - y) / radius
        self.height = 131. / radius
        self.tint = tint
        self.weight = weight

    def __getattr__(self, name):
        return getattr(self.v, name)

    def curve(self, ops, c, sw=0., a=1.):
        if c != self.tint or sw or a != 1.:
            return self.v.curve(ops, c, sw, a)
        # Paint the original outline once. The highlight within the drop,
        # both cord contours and the foreground lip keep their own layers.
        stops = [0., .113, .275, .315, .341, .400, .478, .544, .583, .787, 1.]
        strengths = (0., .19, .27, .42, .42, .243, .222, .129, .194, .085, 0.)
        colors = [mix(c, 0xffcaf5ff, k * self.weight) for k in strengths]
        brush = sk.Paint(AntiAlias=True)
        brush.setShader(sk.GradientShader.MakeLinear(
            [(0., self.top), (.439, self.top + self.height)], colors, stops))
        self.v.c.drawPath(shape(*ops), brush)


def install():
    import seaglass as jar
    if getattr(jar, '_conch47_lustre', False):
        return
    original = jar.charm

    def through(v, m, t, i):
        if i == 5 and 106.002 < t < 106.084:
            _, y, phase = jar.approach(i, t - jar.CONTACT[i])
            w = .9 * S(t, 106.002, 106.021) * (1. - S(t, 106.053, 106.084))
            v = _Pane(v, y, 32. + 5. * phase, jar.U, w)
        return original(v, m, t, i)

    jar.charm = through
    jar._conch47_lustre = True
