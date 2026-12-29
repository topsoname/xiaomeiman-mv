"""A sea beneath the existing enamel chapter ring. Append after duskedge32.
Only the negative carrying the water is treated. The red hand, the cat,
the projected window and all controls of the original photograph stay put.
"""
from functools import wraps
from math import hypot, degrees, atan2, exp, sqrt
from paper import sk, S, op, WH, mix, lerp
import sandthought as day
import dialskin28 as dial
import cyanplate32 as sea
import watchwater32 as plate


def _active(t):
    return 4973.46 < t*60. < 5068.63


def _power(t):
    f = t*60.
    return S(f, 4973.46, 4992.08) * (1.-S(f, 5020.5, 5068.63))


def _develop(t, p):
    k = _power(t)
    # Start with the real, unexposed print. The small extra density at
    # the leading edge is repaid by _glass outside the hand's wake.
    return p.mod(base=lerp(p.base, .348, k)*(1.+.136*k),
                 stop=p.stop-.081*k, start=p.start-.047*k,
                 gap=p.gap-.263*k, feather=p.feather-1.842*k,
                 walk=p.walk-k*p.walk)


def _glass(v, t, p):
    power = _power(t)
    d = p.inner
    # A soft recess follows the same key which casts the needle's
    # shadow. It only touches the water already exposed by the hand.
    shade = .85*power
    if shade > .001:
        shift = dial.lighting(t)['blade']*2.71
        tones = [op(0xff365890, shade*s) for s in (0., .08, .26, .6, .878)]
        pen = sk.Paint(AntiAlias=True)
        pen.setBlendMode(sk.BlendMode.kSrcATop)
        pen.setShader(sk.GradientShader.MakeRadial(
            (shift.real, shift.imag), d+.5, tones,
            [(d-r)/(d+.5) for r in (40., 21., 10., 3., -.5)]))
        v.c.drawPaint(pen)
    if .136*power > .0001:
        base = 1./(1.+.136*power)
        with v.at(.0, .0, 1., day.clock_phase(t)+53.):
            ink = [op(WH, lerp(base, 1., u))
                   for u in (0., 0., 0., 0., .07, .59, .96, 1., .67, 0., 0.)]
            steps = [a/360. for a in (0., 48., 191., 238., 257., 283., 300., 312., 329., 343., 360.)]
            plate.gate(v, sk.GradientShader.MakeSweep(.0, .0, ink, steps))
    # The chapter ring keeps the colour of the enamel from the first
    # stroke, until the original front lip takes over at the kitten.
    f = t*60.
    k = S(f, 4973.46, 4982.1)*(1.-S(f, 5048.83, 5068.63))
    if k > .00001:
        r = d+.42
        values = [1., 1., 1.-.196*k, 1.-.756*k, 1.-k]
        steps = [0., (d-5.)/r, (d-2.65)/r, (d-.785)/r, 1.]
        plate.gate(v, sk.GradientShader.MakeRadial(
            (0., 0.), r, [op(WH, u) for u in values], steps))


def _water(v, t):
    orig = [0xff73cbfc, 0xff589ef6, 0xff447fe7, 0xff567fd8]
    tint = [0xff30daff, 0xff118fff, 0xff1359e1, 0xff1b49df]
    with v.at():
        v.clip(-105., 481., 1210., 566.)
        sea.wash(v, (0., 481.), (0., 991.),
                 [mix(a, b, .73*_power(t)) for a, b in zip(orig, tint)],
                 [0., .21, .664, 1.])


def _light(ink, x, y, n, theta, col, width, alpha):
    # Original sea marks retain their own tide. Read the angle of each
    # mark on the projection, with a short warm catch just after contact.
    v = ink.v
    t = v.t
    k = _power(t)
    p = plate.selected[0]
    # Before the print rises, magnification is fixed at 431/500.
    dx = (x-500.)*.862
    dy = (y-500.)*.862+p.walk*(1.-k)*(1.-S(t, 83.58, 84.59))
    r = hypot(dx, dy)
    delta = (day.clock_phase(t)-degrees(atan2(dy, dx))+180.)%360.-180.
    gap = p.inner-r
    side = lerp(.46, 1., S(dx, -208., 68.))
    envelope = S(r, 108., 217.)*(1.-S(r, 327., 365.))
    u = exp(-((delta-20.)/28.)**2)*envelope*S(gap, 4., 37.)*side
    z = k*1.51*u*lerp(1., .82, S(y, 520., 691.))*.96
    pen = mix(col, 0xffffbc38, .532*k*u)
    w = width*(1.+.38*ink.weight+.878*z)
    length = n*(1.+.225*z)
    a = min(1., alpha*(1.+.212*ink.weight+.704*z))
    a *= 1.-.86*k*(1.-S(gap, -3., 31.))
    a *= 1.-.25*k*(1.-S(delta, 1., 13.))
    # Shorten the end against the curved lip while keeping the other
    # end registered. The print takes its exact proportions back.
    limit = sqrt(max(0., (p.inner-.431*w-5.1)**2-dy*dy))
    inner, outer = abs(dx)-.431*length, abs(dx)+.431*length
    take = min(length*.42, (outer-limit)/.862)
    if take > 0.:
        take *= .96*k*S(limit-inner, 1., 24.)
        x -= take*(.5 if dx > 0. else -.5)
        length -= take
    return v.bar(x, y, length, theta, pen, w, a)


def install(enabled=True):
    """The scene has a local on/off switch for matching checks."""
    base = plate.catch
    layer = getattr(base, '_timeglass162', None)
    if layer is not None:
        if not enabled:
            plate.catch, plate.sweep_mask, sea.Negative = layer
        return
    if not enabled:
        return
    previous = plate.sweep_mask
    original = sea.Negative

    @wraps(base)
    def catch(v, t, p):
        return base(v, t, _develop(t, p) if _active(t) and p is not None else p)

    @wraps(previous)
    def mask(v, t, p):
        previous(v, t, p)
        if _active(t):
            _glass(v, t, p)

    class Negative(original):
        def box(self, x, y, w, h, c, *a, **kw):
            if c == sea.U and _active(self.v.t):
                return _water(self.v, self.v.t)
            return super().box(x, y, w, h, c, *a, **kw)

        def bar(self, x, y, n, theta, c, w, a=1.):
            if _active(self.v.t):
                return _light(self, x, y, n, theta, c, w, a)
            return super().bar(x, y, n, theta, c, w, a)

    catch._timeglass162 = base, previous, original
    plate.catch, plate.sweep_mask, sea.Negative = catch, mask, Negative
