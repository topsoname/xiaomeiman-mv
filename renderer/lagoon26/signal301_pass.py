"""V61. Keep the three original signal beats on one plane of red glass.

The lens is already clipped by wx_signal.brilliance. Its authored sky coat,
glints, silhouette, halo, lettering and both dormant lenses stay independent.
"""
from functools import wraps

from paper import B, S, T0, pulse, sk
from relay import tint
import lantern
import wx_signal

ENTRY = 1433.25
RELEASE = 1594.04
LAST = 60. * (T0 + 33. * B)


def _wash(v, x, y, rx, ry, stops):
    brush = sk.Paint(AntiAlias=True)
    brush.setShader(sk.GradientShader.MakeRadial(
        (0., 0.), 1., [tint(c, a) for _, c, a in stops],
        [q for q, _, _ in stops]))
    with v.at(x, y, rx, 0., ry):
        v.c.drawCircle(0., 0., 1., brush)


def _rim(v, k, hot):
    if k < .001:
        return
    # Soft bow of the metal visor. A concentric dark band reads as a target.
    shader = sk.GradientShader.MakeRadial((0., 25.), 111., [
        tint(0xff571633, 0.), tint(0xff561636, 0.),
        tint(0xff4a1432, .244*k), tint(0xff301b3a, .611*k)
    ], [0., .64, .86, 1.])
    brush = sk.Paint(AntiAlias=True)
    brush.setShader(shader)
    v.c.drawCircle(0., 0., 85., brush)

    # One soft return in the lower facet. Fall off toward both ends.
    g = k * (.215 + .785*hot) * .541
    internal = sk.GradientShader.MakeRadial((0., -18.), 104., [
        tint(0xffff8253, 0.), tint(0xffff7247, 0.),
        tint(0xffffac5f, .267*g), tint(0xffffbf72, .561*g),
        tint(0xffff9156, .036*g), tint(0xffff7348, 0.)
    ], [0., .679, .79, .853, .927, 1.])
    low = sk.GradientShader.MakeLinear(
        [(0., -8.), (0., 71.)], [0x00ffffff, 0xbbffffff, 0xffffffff],
        [0., .63, 1.])
    brush.setShader(sk.Shaders.Blend(sk.BlendMode.kDstIn, internal, low))
    v.c.drawCircle(0., 0., 85., brush)


def _light(v, t):
    f = 60. * t
    enter = S(f, ENTRY, 1445.23)
    lift = S(f, LAST, RELEASE)
    # Track the same scale as lantern.fixture. The last pulse diffuses
    # into the sun while the lamp pulls out of its shrinking socket.
    _, r, _ = lantern.sign(t)
    scale = lantern.Z * (1. - .621*S(t, 26.133, 26.791))
    k = enter * (1. - S(r/scale, 85.6, 137.))
    p = pulse(t)**.563857 if f < LAST else (1. - S(f, LAST+2.71, RELEASE))**.763

    # Keep the outer glass red during a pulse. Move the light inward
    # rather than raising the brightness of the entire lens.
    _wash(v, 0., 0., 85., 85., [
        (0.,   0xff78172a, .077*k*(1.-p)), (.338, 0xff791328, .089*k),
        (.602, 0xff801724, (.158+.223*p)*k), (.74, 0xff651127, (.219+.077*p)*k),
        (.846, 0xff941d24, .207*k), (.924, 0xff941628, .272*k),
        (1.,   0xff51182e, .492*k)])
    _rim(v, k, p)
    u = p * enter
    radius = 59. + 13.*p + 56.*lift
    _wash(v, -6.-24.*lift, 1.-7.*p-31.*lift, radius, radius*.96, [
        (0.,   0xffffe0a9, .587*u), (.245, 0xffffbc7a, .465*u),
        (.426, 0xffffaa62, .42*u),  (.686, 0xffff8549, .172*u),
        (.859, 0xffff6f32, .066*u), (1.,   0xffff6430, 0.)])


class _Lens:
    def __init__(self, v, t):
        self.pen = v
        self.time = t
        self.ready = True

    def __getattr__(self, name):
        return getattr(self.pen, name)

    def curve(self, path, *args, **kwargs):
        # wx_signal.brilliance is inside the live lens, on its original
        # 85-unit glass plane. Start immediately under the drawn sky.
        if self.ready and path[0] == (-86., 8.):
            self.ready = False
            _light(self.pen, self.time)
        return self.pen.curve(path, *args, **kwargs)


def install():
    previous = wx_signal.brilliance
    if getattr(previous, '_signal301', False):
        return

    @wraps(previous)
    def shine(v, t):
        if ENTRY < t*60. < RELEASE:
            v = _Lens(v, t)
        return previous(v, t)

    shine._signal301 = True
    wx_signal.brilliance = shine
