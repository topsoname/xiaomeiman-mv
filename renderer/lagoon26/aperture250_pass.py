"""A single shift of attention, from the wink to the camera in her hands.

Install after Finder70_06..10. Keep the hand, shutter and reflected shore
on the original exposure. Transfer to the harbour lens under its own blur.
"""
from contextvars import ContextVar
from copy import copy
from functools import wraps
from math import asin, pi, sqrt
import sys

from paper import C, S, lerp, op, sk
from stagebody import FOCAL, local
from daylight import SCOPE
import daybox
import daywind
import sunfinder
import sunhands


_CARDS = ContextVar('aperture250', default=None)
_TAKE = ContextVar('finder250', default=False)
_START, _END = 789.8, 925.6
_REAR = 68.5


def _inverse(z):
    return 1. / (FOCAL - float(z))


def _fall(f):
    # The original nodal move takes over as the old lens rolls out of focus.
    return 1. - S(f, 910.3, _END)


def _travel(f):
    # Wait until the open eye is covered. The rear plane is quiet when
    # the focusing glint crosses the glass, before the tip bears down.
    return S(f, 820.8, 847.5)


def _planes(q):
    # The projected pupil diameter in the drawing plane is F * D *
    # abs(1/z - 1/s). A uniform disk of that diameter has sigma = d/4
    # on either axis. The existing projection supplies the framing scale.
    f = q.t * 60.
    eye = _inverse(q.socket[2])
    cap = _inverse(q.box(local(538.24, 649.18 + q.drop, 409.))[2])
    front = lerp(cap, _inverse(q.box(SCOPE)[2]), .29)
    if f < 820.5:
        # The approaching rim is just outside the depth of field at the
        # wink. Settle it as the viewfinder and the pupil coincide.
        d = 118. * S(f, _START, 801.4) * (1. - S(f, 802.9, 820.5))
        return 0., .25 * FOCAL * d * abs(front - eye)
    k = _travel(f)
    if not k:
        return 0., 0.
    hair = _inverse(daywind.site(daywind.PIN).place(q)[2])
    focus = lerp(eye, front, k)
    # Treat the rear drawing as one cel at the flower, rather than making
    # its travelling outer strands as soft as the distant white backdrop.
    return .25 * FOCAL * _REAR * k * _fall(f) * abs(focus - hair), 0.


def _sigma(n):
    # Variance of the three box passes for odd and even kernel widths.
    return sqrt((n*n - 1.) * .25 if n % 2 else (3.*n*n + 2.*n - 2.) / 12.)


def _filter(s, scale):
    # Native box kernels above 2px advance in integer steps. Interpolate
    # adjacent variances so a fine strand cannot pop during a slow pull.
    def blur(x):
        return sk.ImageFilters.Blur(x / scale, x / scale, sk.TileMode.kClamp)
    if s < 1.9:
        return blur(s)
    n = max(4, int(2. * s) - 1)
    while _sigma(n) < s:
        n += 1
    hi = _sigma(n)
    lo = 1.9 if n == 4 else _sigma(n - 1)
    a = (s*s - lo*lo) / (hi*hi - lo*lo)
    return sk.ImageFilters.Arithmetic(0., a, 1. - a, 0., True,
                                      blur(1.9 if n == 4 else (n - 1) / 1.88),
                                      blur(n / 1.88))


def _layer(c, sigma):
    if sigma < .085:
        return False
    scale = c.getTotalMatrix().getScaleX()
    p = sk.Paint()
    p.setImageFilter(_filter(sigma * scale, scale))
    c.saveLayer(None, p)
    return True


def _arc(v, x, y, r, stop):
    # Integrate a circular aperture over the disc edge. The art behind
    # the hair lives at Z=-430 in the original moving shot. No glow.
    half = .5 * _REAR * FOCAL * sunfinder.FRAME(v.t) * (_inverse(344.) - _inverse(-430.)) * stop
    colors, knots = [], []
    for i in range(-12, 13):
        h = i / 12.
        coverage = .5 - (h * sqrt(1. - h*h) + asin(h)) / pi
        colors.append(op(C, coverage))
        knots.append((r + half * h) / (r + half))
    shade = sk.GradientShader.MakeRadial((x, y), r + half, colors, knots)
    v.c.drawCircle(x, y, r + half, sk.Paint(AntiAlias=True, Shader=shade))


def _world(v):
    f = v.t * 60.
    stop = _travel(f) * _fall(f)
    if stop < .019:
        return v
    back = copy(v)
    def dot(x, y, r, c, a=1, sw=0):
        if c == C and 507. < r < 690. and 830. < x < 1140. and 505. < y < 580. and sw == 0 and a == 1:
            return _arc(v, x, y, r, stop)
        return v.dot(x, y, r, c, a, sw)
    back.dot = dot
    return back


def install():
    old = sunfinder.opening
    if getattr(old, '_aperture250', False):
        return
    # The first two stocks use an inner cel camera for the lit pin.
    gate = sys.modules.get('saltprint')
    owner, method = ((gate, 'actor') if gate and sunhands.act is gate.act
                     else (sunhands, 'act'))
    actor = getattr(owner, method)
    camera = daybox.camera

    @wraps(old)
    def opening(v):
        if not _START < v.t * 60. < _END:
            return old(v)
        token = _TAKE.set(True)
        try:
            return old(_world(v))
        finally:
            _TAKE.reset(token)

    @wraps(actor)
    def act(v, q, *args, **kw):
        if not _TAKE.get():
            return actor(v, q, *args, **kw)
        far, near = _planes(q)
        if max(far, near) < .085:
            return actor(v, q, *args, **kw)
        depth = v.c.getSaveCount()
        token = _CARDS.set((q, _layer(v.c, far), near))
        try:
            return actor(v, q, *args, **kw)
        finally:
            v.c.restoreToCount(depth)
            _CARDS.reset(token)

    @wraps(camera)
    def body(v, q, *args, **kw):
        cards = _CARDS.get()
        if cards and q is cards[0]:
            if cards[1]:
                v.end()
            _layer(v.c, cards[2])
        return camera(v, q, *args, **kw)

    opening._aperture250 = True
    sunfinder.opening = opening
    setattr(owner, method, act)
    daybox.camera = body
