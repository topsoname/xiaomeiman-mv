"""A single lunar reflection as the shooting star crosses to the dog's raised paw.

Last on Twinkle69_02/03/04. Only the existing crescent's paint and its own
halo change while the star is passing. Keep the dog's still constellation,
wind, typography and meteor path exactly as drawn in the current shot.
"""
from copy import copy
from functools import wraps


def install():
    import nightreader as nr
    import ns_sky as sky
    from paper import S, C, P, WH, sk, pm, shape, mix
    from indicate import turn, xy

    original, halo = nr.crescent, nr.haze
    if getattr(original, '_firefly209', False):
        return

    def bell(f, a, b, c):
        return S(f, a, b) * (1. - S(f, b, c))

    def light(f, lit):
        # Use the existing moon beat once, earlier. The next beat belongs
        # to the glint on the paw. Rejoin the old curve before the leaves.
        fade = S(f, 8634.6, 8639.66)
        b = .796 * bell(f, 8569.24, 8589.41, 8655.79)
        return b * (1. - fade) + lit * fade

    def reflection(v, z):
        # Correspond to the animated head of the streak, with a short lag.
        return sky.stream.place(v.t - 1.83 / 60.) - z

    @wraps(original)
    def lunar(v, z, r, lit=0.):
        f = v.t * 60.
        if z != nr.MOON or r != 58. or not 8569.24 < f < 8639.66:
            return original(v, z, r, lit)
        b = light(f, lit)
        if f >= 8604.33:
            return original(v, z, r, b)
        # Inverse of the existing crescent's transform. Keep its path intact.
        scale = 100. / r
        origin = reflection(v, z) * turn(14.) * scale
        length = 157.6 * scale
        top = .863 * S(f, 8569.24, 8578.52) * (1. - S(f, 8596., 8604.33))
        view = copy(v)

        def curve(ops, c, sw=0., a=1.):
            if sw:
                return v.curve(ops, c, sw, a)
            p = sk.Paint(pm(WH, a))
            ramp = [mix(c, WH, top), mix(c, WH, .91 * top), mix(c, C, .57 * top), c]
            p.setShader(sk.GradientShader.MakeRadial(xy(origin), length, ramp, [0., .26, .6, 1.]))
            v.c.drawPath(shape(*ops), p)

        view.curve = curve
        return original(view, z, r, b)

    @wraps(halo)
    def haze(v, z, r, hue, a):
        f = v.t * 60.
        if z == nr.MOON and hue == P and 148. <= r <= 163.01 and 8569.24 < f < 8639.66:
            b = light(f, (r - 148.) / 15.)
            delta = reflection(v, z)
            distance = 49.47 * b * bell(f, 8569.24, 8584.9, 8613.61)
            center = z + delta * distance / max(.1, abs(delta))
            return halo(v, center, 148. + 15. * b - distance * .78, hue, .142 + .13 * b)
        return halo(v, z, r, hue, a)

    lunar._firefly209 = True
    nr.crescent, nr.haze = lunar, haze
