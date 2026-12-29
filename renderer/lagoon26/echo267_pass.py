"""One brushed ear and the reply of an existing red graphic.

Append to Solfeggio73_01 after chime219_pass. The unmodified jump owns the
stride, planted feet, wake, head turn and exposure. Coordinates are in the
existing 1920 artwork space, with the renderer applying the final scale.
"""
from contextvars import ContextVar
from copy import copy
from dataclasses import replace
from functools import wraps
from math import cos, exp, radians, sin

import gait
import melody
import noon13_stride as step
import score6_scene as scene
from paper import R, S

_active = ContextVar('echo267_active', default=None)


def _bow(f, start, peak, end):
    return S(f, start, peak) * S(f, end, peak)


def _stretch(rig, f):
    gather = _bow(f, 6213.90, 6217.10, 6220.63)
    press = _bow(f, 6227.30, 6230.64, 6235.70)
    hip = 17.6 * _bow(f, 6217.52, 6223.90, 6229.05) - 3.2 * gather - 3.3 * press
    chest = hip + 5.96 * _bow(f, 6216.06, 6222.55, 6228.41)
    chin = chest + 6.44 * _bow(f, 6216.55, 6222.62, 6228.44)
    angle = radians(rig.theta)

    def raise_by(p, amount):
        # Stay over the very same point on the moving waterline.
        u = amount / rig.zoom
        return p[0] - u * sin(angle), p[1] - u * cos(angle)

    def solve(p):
        amount = chest if p.front else hip
        free = 0. if p.planted else 1. - exp(-max(0., p.lift - .34) / 5.32)
        offset = amount * free
        root = raise_by(p.root, amount)
        wrist = raise_by(p.wrist, offset)
        links = (40., 43., -1.) if p.front else (39., 48., 1.)
        joint = gait.triangle(root, wrist, *links)
        return replace(p, root=root, wrist=wrist, joint=joint,
                       pad=raise_by(p.pad, offset), lift=p.lift + offset / rig.zoom)

    return replace(rig, rear=raise_by(rig.rear, hip), tip=raise_by(rig.tip, hip),
                   chest=raise_by(rig.chest, chest), head=raise_by(rig.head, chin),
                   paws=tuple(map(solve, rig.paws)))


def _tip(v, f):
    # The inset and outer contour share one falloff. Stop at the ear root.
    dx = (-8.38 * _bow(f, 6222.01, 6223.67, 6226.72)
          + 2.23 * _bow(f, 6225.06, 6227.92, 6231.71))
    dy = (6.13 * _bow(f, 6221.79, 6222.99, 6225.51)
          + 1.91 * _bow(f, 6221.77, 6222.91, 6224.53)
          - 2.29 * _bow(f, 6225.37, 6227.60, 6231.71))

    def move(x, y):
        w = S(x, 7., 33.) * S(y, -31., -62.)
        return x + w * dx, y + w * dy

    def curve(path, *args, **kw):
        if path[0] in ((-47, -3), (19., -41.)):
            path = [tuple(u for x, y in zip(p[::2], p[1::2]) for u in move(x, y))
                    for p in path]
        return v.curve(path, *args, **kw)

    local = copy(v)
    local.curve = curve
    return local


def _reply(f):
    lean = _bow(f, 6214.20, 6223.20, 6227.32)
    drift = _bow(f, 6222.12, 6227.15, 6234.12)
    spring = _bow(f, 6224.03, 6228.09, 6234.37)
    rest = _bow(f, 6230.68, 6234.47, 6238.80)
    x = -.102 * 12.36 * lean + 18. * drift - 4.42 * rest
    y = 12.36 * lean - 14.5 * spring + 14.5 * .167 * rest
    roll = .11 * 12.36 * lean - 15.2 * spring + 15.2 * .29 * rest
    return x, y, roll


def _yielding_edge(v, f):
    dx, dy, _ = _reply(f)

    def lift(x):
        w = S(x, 1363., 1498.) * S(x, 1834., 1730.)
        return .57 * dy * w * exp(-((x - 1571. - dx) / 127.) ** 2)

    def poly(points, color, width=0., *args, **kw):
        if color == R and width == 8.:
            points = [(x, y + lift(x)) for x, y in points]
        return v.poly(points, color, width, *args, **kw)

    local = copy(v)
    local.poly = poly
    return local


def install():
    old_cat = scene.Stage.cat
    if getattr(old_cat, '_echo267', False):
        return
    old_run = step.sprint
    old_eye = step.pier.eye
    old_art = melody.drawnote
    old_lines = scene.Stage.lines

    @wraps(old_cat)
    def cat(m, v):
        f = 60. * m.t
        if not 6213.90 < f < 6235.70:
            return old_cat(m, v)
        token = _active.set((m, f))
        try:
            return old_cat(m, v)
        finally:
            _active.reset(token)

    @wraps(old_run)
    def run(m):
        rig, phase = old_run(m)
        local = _active.get()
        # Skip the separate motion samples used by the flexible tail.
        if local is not None and m is local[0]:
            rig = _stretch(rig, local[1])
        return rig, phase

    @wraps(old_eye)
    def eye(v, k, d, pose):
        local = _active.get()
        if local is not None and 6221.77 < local[1] < 6231.71:
            v = _tip(v, local[1])
        return old_eye(v, k, d, pose)

    @wraps(old_art)
    def touch(v, g, *args, **kw):
        f = 60. * v.t
        if 6214.20 < f < 6238.80 and 1530. < g.x < 1620. and g.ink == R:
            x, y, roll = _reply(f)
            with v.at(g.x + x, g.y + y, 1., roll):
                v.c.translate(-g.x, -g.y)
                return old_art(v, g, *args, **kw)
        return old_art(v, g, *args, **kw)

    @wraps(old_lines)
    def lines(m, v):
        f = 60. * m.t
        if 6214.20 < f < 6238.80:
            v = _yielding_edge(v, f)
        return old_lines(m, v)

    cat._echo267 = True
    scene.Stage.cat = cat
    step.sprint = run
    step.pier.eye = eye
    melody.drawnote = touch
    scene.Stage.lines = lines
