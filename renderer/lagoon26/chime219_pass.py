"""A glance up at the last red note. BroadJump63_03, after pounce136_scene."""
from contextvars import ContextVar
from copy import copy
from dataclasses import replace
from functools import wraps
from math import cos, radians, sin

import noon13_stride as stride
from paper import S

_glance = ContextVar('chime219', default=None)


def _rise(f, a, b, c, d):
    return S(f, a, b) * S(f, d, c)


def cast(rig, t):
    f = t * 60.
    # The eyes pick up the red head as it grows. A single rising line
    # carries the chin through the dip and onto the upward slope.
    look = _rise(f, 6191.52, 6195.17, 6217.35, 6224.71)
    hinge = _rise(f, 6191.86, 6207.18, 6211.42, 6233.69)
    guide = _rise(f, 6193.72, 6203.66, 6204.18, 6213.25)
    chin = _rise(f, 6196.96, 6214.87, 6216.38, 6230.12)
    turn = -12.2 * hinge - 4.89 * guide
    lift = -6.71 * chin - 1.625 * guide

    # Raise the neck in camera space. The knot follows the neck, while
    # the extra turn happens above the collar. Stay on the existing rig.
    a = radians(rig.theta)
    hx, hy = rig.head
    head = hx + lift * (sin(a) + .34), hy + lift * cos(a)
    raised = replace(rig, turn=rig.turn + turn * .343, head=head)
    return raised, (turn * .657, -look * (.16 + .58 * chin), -look * (1.23 + .715 * chin))


def install():
    ink = stride.ink
    if getattr(ink, '_chime219', False):
        return
    draw = stride.pier.eye

    @wraps(ink)
    def runner(v, rig, phase):
        if not 6191.52 < v.t * 60. < 6233.69:
            return ink(v, rig, phase)
        # The water reflection already uses this same draw call.
        raised, local = cast(rig, v.t)
        token = _glance.set(local)
        try:
            return ink(v, raised, phase)
        finally:
            _glance.reset(token)

    @wraps(draw)
    def eye(v, k, d, pose):
        local = _glance.get()
        if local is None:
            return draw(v, k, d, pose)
        tilt, x, y = local
        # Work in the eye's native lid mask. Its old glint and pupil travel
        # together and the existing blink and ear turn keep their timing.
        view = copy(v)

        def aperture(*args, **kw):
            v.clipshape(*args, **kw)
            v.c.translate(x, y)

        view.clipshape = aperture
        with v.at(0., 0., 1., tilt):
            return draw(view, k, d, pose)

    runner._chime219 = True
    stride.pier.eye = eye
    stride.ink = runner
