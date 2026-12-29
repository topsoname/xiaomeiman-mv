"""The little sun sees the approaching cloud, then squeezes its eyes shut.

Final acting layer on the two V73 weather rolls, split at 1800. Design
coordinates are those of the original 200-unit disk. Only the facial ink
is redirected. The light source, rays, cloud, reflection and cast shadow
keep their own timing and geometry.
"""
from math import asin, cos, sin
from types import FunctionType

from acting_curves import Curve
from paper import C, N, R, S, lerp
import thunderhead as th


# Absolute source frames at 60 Hz. Ease, check the pressure, then give in.
_LOOK = Curve(1780., 0., 1784., .078, 1793., .978, 1797., 1.,
              1806., 1., 1812., .637, 1822., 0.)
_TOUCH = Curve(1809., 0., 1812., .127, 1819., 1., 1825., .48, 1836., 0.)
_LIFT = Curve(1819., 0., 1826., .305, 1836., 1., 1844., 1., 1853., .28, 1858., 0.)
_PRESS = Curve(1841., 0., 1849., .061, 1854., .29, 1862., .747,
               1871., 1., 1878., 1., 1881.5, 0.)


class _Face:
    """Local drawing adapter for the face immediately following the red disk."""

    def __init__(self, pen, frame):
        self.pen = pen
        self.frame = frame
        self.look = _LOOK(frame)
        self.touch = _TOUCH(frame)
        self.lift = _LIFT(frame)
        self.press = _PRESS(frame)
        self.yaw = .319 * self.look
        self.face_next = False
        self.offset = 0.

    def __getattr__(self, name):
        return getattr(self.pen, name)

    def dot(self, x, y, radius, color, *args, **kw):
        if (x, y, radius, color) == (0., 0., 200., R):
            self.face_next = True
        return self.pen.dot(x, y, radius, color, *args, **kw)

    def at(self, x=0., y=0., s=1., r=0., v=None):
        if not self.face_next:
            return self.pen.at(x, y, s, r, v)
        self.face_next = False
        k, t, w, p = self.look, self.touch, self.lift, self.press
        self.offset = x * k
        return self.pen.at(x - 5.*t, y - 22.*k + 17.*t - 8.*w + 21.*p,
                           1. + .036*t + .082*p, r - 3.7*k + 1.9*t - 1.1*w + .78*p,
                           1. - .038*k - .109*t - .185*p)

    def around(self, x):
        # The far cheek foreshortens as it approaches the rim.
        a = asin(x / 191.)
        b = a + self.yaw
        return 191.*sin(b) - self.offset, cos(b) / cos(a)

    def line(self, x, y, X, Y, color, width, *args, **kw):
        if color == C and width == 5.:
            u, h = self.around(x)
            U, H = self.around(X)
            dx = (6.5 if x > 0 else -6.5) * S(self.frame, 1850., 1857.)
            dy = 7.*self.press
            return self.pen.line(u + dx, y + dy, U + dx, Y + dy, color,
                                 width*(.765 + .1175*(h+H)), *args, **kw)
        return self.pen.line(x, y, X, Y, color, width, *args, **kw)


def _blink(t, on, *args):
    # Keep eye contact at first touch. Preserve the original second closure.
    return 0. if on == 30.006 else th.close(t, on, *args)


def _eye(face, x, y, lid, height, solar=False, a=1.):
    n = face.frame
    side = 1. if x > 0 else -1.
    X, z = face.around(x)
    y -= 2.6*face.look + 3.*face.lift
    X -= 2.*side*face.lift
    height += 8.*face.look + 4.*face.lift
    close = S(n, 1851.65, 1858.1)
    X += side*5.3*close
    y -= 5.9*close
    pen = face.pen
    with pen.at(X, y, z, -side*83.*close, 1.):
        if n <= 1854.54:
            return th.lid(pen, 0., 0., lid, height, solar, a)
        # Begin at the source's fully closed parabola. Ease the centre
        # into a rounded corner and hold until the cloud has covered it.
        p = S(n, 1854.54, 1859.7)
        d, y0 = lerp(22., 23., p), lerp(3., 7., p)
        u, v = lerp(11., 6.1, p), lerp(-14., -12.2, p)
        pen.curve([(-d, y0), (-u, v, 0., -14.), (u, v, d, y0)],
                  N, 10. + 1.4*p, a)


def _mouth(face, smile, x, y, solar=False, squeeze=0., w=36., a=1.):
    n = face.frame
    X, h = face.around(x)
    smile = 1. - S(n, 1799., 1809.8)
    gasp = S(n, 1804., 1811.) * (1. - S(n, 1826., 1847.))
    k = 1. + .208*gasp + .127*face.lift
    y += 1.85*face.touch + face.press
    p = S(n, 1840., 1858.)
    with face.pen.at(X, y, k*h*(1. - .141*p), 0., k*(1. + .58*p)):
        th.whistle(face.pen, smile, 0., 0., solar, squeeze, w, a)


def install():
    original = th.red
    if getattr(original, '_aftercloud447', False):
        return
    # Only the red sun sees these helpers. The cloud shares lid and whistle.
    local = dict(original.__globals__, close=_blink, lid=_eye, whistle=_mouth)
    ink = FunctionType(original.__code__, local, original.__name__,
                       original.__defaults__, original.__closure__)

    def red(pen, t):
        frame = 60.*t
        if 1780. < frame < 1881.5:
            return ink(_Face(pen, frame), t)
        return original(pen, t)

    red._aftercloud447 = True
    th.red = red
