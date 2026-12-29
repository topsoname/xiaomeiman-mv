"""Let the moon kitten's released star wake the next eye.

Append to BlueRim02, BlueRim03, BlueRim04 and Surf81_01 through 05.
Only the departing star changes. The lower glint uses the live eyelid
curves at the current exposure. The iris keeps its existing catchlight.
"""
from functools import wraps
from math import exp, sqrt

import numpy as np

import dawneye as dawn
import eyedream as dream
from paper import C, P, S, mix, op, sk


_LEAVE, _RIM, _CORNER, _REVEAL = 9265.47, 9278.58, 9283.94, 9313.35
_U = np.linspace(.33, 1., 361)
_STOPS = np.array([-.96, -.67, -.47, -.32, -.06, .16, .4, .68, 1., 1.35, 1.69])
_LIGHT = np.array([0., .36, .72, .93, .985, 1., .967, .815, .548, .217, 0.])


def _soft(v, z, rx, ry, ink, weight, angle=0.):
    if weight < .002:
        return
    p = sk.Paint(AntiAlias=True)
    p.setShader(sk.GradientShader.MakeRadial((0., 0.), 1.,
        [op(ink, weight*a) for a in (1., .84, .45, .098, 0.)],
        [0., .22, .48, .78, 1.]))
    with v.at(z.real, z.imag, rx, angle, ry):
        v.c.drawCircle(0., 0., 1., p)


def _approach(v, t, original):
    f = t*60.
    q = f-_RIM
    if q < 3.46:
        # The first word gets to hold its accent. The same drawing then
        # slips *behind* the incoming circle before it could cross skin.
        origin = dream.bead(t)
        rim = 562.91+454.j
        velocity = 11.5+19.5j
        z = (dream.bez(f, _LEAVE, _RIM, origin, rim, 0j, velocity)
             if q < 0. else rim+velocity*q)
        turn = S(q, -3.9, 3.27)
        fade = 1.-.955*turn
        scale, curl = 1.-.3*turn, 1.-.34*turn
        with v.at():
            v.disc(dream.MARK.real, dream.MARK.imag, 742., True)
            with v.at(z.real, z.imag, scale*curl, -12.*turn, scale/curl):
                v.c.translate(-origin.real, -origin.imag)
                if fade < .999:
                    rect = sk.Rect.MakeXYWH(origin.real-112., origin.imag-112., 224., 224.)
                    v.c.saveLayerAlpha(rect, round(255*fade))
                original(v, t)
                if fade < .999:
                    v.end()
    # Reflected light widens toward the outer corner. Its maximum
    # stays on the rim so no isolated dot runs across her face.
    strength = S(q, -4.5, 0.)*(1.-S(f, _RIM+2.78, _CORNER+7.2))
    if strength < .001:
        return
    y = 454.+19.5*q-.7*q*q
    x = 1301.-sqrt(742.**2-(530.-y)**2)
    z = complex(x, y)
    flare = S(f, _RIM-1., _CORNER+1.75)
    with v.at():
        v.disc(1301., 530., 742.)
        _soft(v, z, 128.+292.*flare, 63.+81.*flare, 0xfffff4d4,
              .628*strength, 27.*(1.-.58*flare))
        v.disc(1301., 530., 733.25, True)
        _soft(v, z, 52., 124., C, .95*strength)
    _soft(v, z, 39., 116., P, .414*strength)


def _position(f):
    # Hold the sleepy half look with her. Accelerate a second time only
    # once the lid begins to rise, and match the leftward gaze on reveal.
    if f < 9295.14:
        return dream.bez(f, _CORNER, 9295.14, 781., 969., 18., 4.5)
    if f < 9302.:
        return dream.bez(f, 9295.14, 9302., 969., 998., 4.5, 7.6)
    return dream.bez(f, 9302., 9313.21, 998., 1171.3, 7.6, -2.5)


def _reflection(v, t):
    f = t*60.
    light = .987*S(f, _CORNER-3.27, _CORNER+5.13)*(1.-S(f, _REVEAL-.55, _REVEAL+.425))
    if light < .001:
        return
    lift = S(f, 9307., _REVEAL)
    pause = S(f, 9292., 9296.8)*(1.-S(f, 9301., 9306.))
    light *= 1.-.101*pause
    radius = 127.*(1.-.681*lift)*(1.+.102*pause)

    # Same coordinates, width and normal as the original ink. Sample
    # the whole fold first and retain only the illuminated stretch.
    d = dawn.cues(t)
    upper = dawn.guides(d)[0]
    x, y, scale = dawn.camera(t)
    points, _, normal = upper.points(_U)
    width = dawn.eye.width(_U, d.c)[:, None]
    outer = points+normal*(width*(1.-.465*d.c))
    inner = points-normal*(.55+.465*width*d.c)
    dx = (x-scale*points[:, 0]-_position(f))/radius
    active = abs(dx) < 1.63
    if not np.any(active):
        return
    outer, inner, dx = outer[active], inner[active], dx[active]

    # Carry the reflection on the inside of the existing line. Leave its
    # silhouette untouched even on the narrow tips and the last inbetween.
    depth = .379+.03*S(f, 9305., 9310.)-.162*S(f, 9310.95, 9313.23)
    body = (.307+.693*np.exp(-2.18*dx**2))*(.261*(1.-.22*lift))
    ratio = depth+_STOPS[:, None]*body
    pts = inner[None, :, :]+(outer-inner)[None, :, :]*ratio[:, :, None]
    gains = np.exp(-2.67*abs(dx)**2.19)
    colors = []
    for stop, weight in zip(_STOPS, _LIGHT):
        tint = mix(0xffffb834, C, .071+.482*exp(-14.*(stop-.026)**2)+.442*lift)
        colors.extend(op(tint, light*g*weight) for g in gains)
    n = len(dx)
    faces = (np.arange(n-1)+n*np.arange(len(_STOPS)-1)[:, None]).reshape(-1, 1)
    indices = (faces+np.array([0, 1, n, n, n+1, 1])).ravel().tolist()
    mesh = sk.Vertices.MakeCopy(sk.Vertices.kTriangles_VertexMode,
        list(map(tuple, pts.reshape(-1, 2))), None, colors, indices)
    with v.at(x, y, -scale, 0., scale):
        v.c.drawVertices(mesh, sk.Paint(Color=0xffffffff, AntiAlias=True))


def install():
    original = dream.golden
    if getattr(original, '_lash349', False):
        return

    @wraps(original)
    def pass_light(v, t):
        f = t*60.
        if f < _LEAVE or f > 9369.64:
            return original(v, t)
        if f < _CORNER+7.2:
            _approach(v, t, original)
        if f < _REVEAL+.425:
            _reflection(v, t)
        # Keep the former accent empty until the existing text layer exits.

    pass_light._lash349 = True
    dream.golden = pass_light
