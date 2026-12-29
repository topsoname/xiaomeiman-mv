"""White cat.  Follow the receding hand with a curl, then pass the same glint to the note.

Append after the original Pillow67_01 or CozyBrush06 spec. The hand still draws
over the tail. The optical wipe, score, note and black cat retain their own timing.
"""
from functools import wraps
from math import cos, sin, radians, degrees, atan2

import numpy as np
import crownhand
import dazzle
import motion
import pickup
from acting_curves import Curve
from paper import C, S, sk, lerp

FUR, HAIR, INK = 0xfffcf1e2, 0xff172647, 0xff162545
START, END = 6033.8, 6066.4
GLINT, PAGE = 6043.3, 100.895
HIP = Curve(6036., 0., 6039., .035, 6044., .41, 6049., .963, 6051., 1.,
            6055., .787, 6059.5, .253, 6062., .031, 6063.4, 0.)
RAY = Curve(GLINT, 0., 6048.4, .152, 6054.2, .611, 6059.84, .945,
            6062.36, 1., 6065.4, .965, 6066.9, .923)


def _curl(n):
    # The last two joints follow the release. Unwind at the old note's angle.
    p = (n - 6066.) * 1.039 + 6066.
    a, b, d = HIP(p), HIP(p - 1.7), HIP(p - 2.65)
    tip = np.array([804.05 + 38. * (.28*a + .72*b),
                    359.26 + 6.*b - 10.*(d-b) - 15.*d])
    return tip, radians(-44.65 - 19.5*d)


def _follow(points):
    # Invert the renderer's local sampling field only for the new drawing's
    # control points. Read the field of this sub-exposure after the body draws.
    field = next(k for k in motion._rig('crown').fields if k.rect[:2] == (632, 147))
    i, j, w, h = field.rect
    uv = field.buf.reshape(h, w, 2)
    src = np.asarray(points, dtype='f')
    p = src.copy()
    for _ in range(4):
        x = (p[:, 0] - i).clip(0, w - 1.01)
        y = (p[:, 1] - j).clip(0, h - 1.01)
        xx, yy = x.astype('i'), y.astype('i')
        dx, dy = (x-xx)[:, None], (y-yy)[:, None]
        top = (1.-dx)*uv[yy, xx] + dx*uv[yy, xx+1]
        bottom = (1.-dx)*uv[yy+1, xx] + dx*uv[yy+1, xx+1]
        p += src - ((1.-dy)*top + dy*bottom)
    return p


def _contours(*parts):
    points = [x for part in parts for entry in part for x in entry]
    stream = iter(_follow(np.array(points, dtype='f').reshape(-1, 2)).ravel().tolist())
    for part in parts:
        yield [tuple(next(stream) for _ in entry) for entry in part]


def _tail(v, n):
    tip, tilt = _curl(n)
    e = np.array([cos(tilt), sin(tilt)])
    k = np.array([-e[1], e[0]])
    bend = HIP(n)
    hi = tip - k * (38.35 + 3.9*bend)
    rim = S(n, 6036.6, 6043.2) * (1.-S(n, 6059.8, 6064.8))
    lo = tip + k * (39.2 + 2.1*rim)
    end = tip - e * (45.45 + 2.7*bend)
    angle = tilt + radians(14.45 * (1.-.5*bend))
    lower = np.array([cos(angle), sin(angle)])
    inner = hi + e * (29.-6.*bend)
    outer = lo + lower * 40.35

    # Re-expose the hair and the underside of the rear paw behind the arc.
    bed = [(710.,312.), (744.,312.), (763.,321.,786.,322.,793.,317.),
           (812.,310.,819.,304.,834.,296.), (854.,297.), (888.,296.), (894.,314.),
           (890.,346.,843.,401.,812.,404.), (761.,405.), (749.,361.,694.,342.,710.,312.), ()]
    streak = [(708.6,316.8), (735.2,327.2,752.6,347.1,768.2,379.1),
              (751.7,358.,724.,335.,708.6,316.8), ()]
    paw = [(731.,296.), (775.,277.), (809.,282.), (829.7,295.),
           (810.,327.,750.,327.,731.,296.), ()]
    shade = [(732.,297.), (750.,314.,799.,318.,829.,294.6),
             (809.,323.75,748.,328.5,732.,297.), ()]
    outline = [(834.2,294.95), (822.,306.,*inner,*hi),
               (*(hi-e*26.45), *(end-k*22.9), *end),
               (*(end+k*21.4), *(lo-lower*25.6), *lo),
               (*outer,901.2,336.15,902.07,293.5), ()]
    seam = [(832.7,292.1), (817.5,306.,*(inner-k*1.45),*hi),
            (*(inner+k*2.05),824.5,309.7,838.95,292.3), ()]
    edge = [lo, (*outer,904.,336.,905.5,293.)]
    # The navy mark is the note head. Keep its rim distinct against dark hair.
    axis = [tip, tip+e*41.64, (833.,290.5)]
    bed, streak, paw, shade, outline, seam, edge, axis = _contours(
        bed, streak, paw, shade, outline, seam, edge, axis)
    v.curve(bed, HAIR)
    v.curve(streak, FUR)
    v.curve(paw, FUR)
    v.curve(shade, 0xfff8cbb4, 0., .7)
    v.curve(edge, INK, 6.8)
    v.curve(outline, FUR)
    v.curve(seam, INK)
    (a,b), (h,g), (_,y) = axis
    with v.at(a, b, 1., degrees(atan2(g-b, h-a))):
        v.oval(0., 0., 83.58, 70.56, INK)

    # Let the original fold run continuously into the changing inner curve.
    fade = sk.GradientShader.MakeLinear([(833., y), (833., y+12.)], [0x00ffffff, 0xffffffff])
    v.c.drawRect(sk.Rect.MakeLTRB(698., 205., 951., y+15.),
                 sk.Paint(Shader=fade, BlendMode=sk.BlendMode.kDstIn))


def _glint(v, t, local):
    n = t * 60.
    tip, _ = _curl(n)
    x, y = _follow([tip])[0]
    ax, ay, z, turn = dazzle.framing(t)
    c, s = cos(radians(turn)), sin(radians(turn))
    dx = lerp(18., 2., S(n, GLINT, 6065.2))
    dy = lerp(5., -3.8, S(n, GLINT, 6063.5))
    r = 18.75 * RAY(n)
    tilt = 39. * (t-101.09)
    if local:
        # Before the page is present this is inside the cat's own coordinates.
        scale = 1254. / z
        v.star(x + (c*dx+s*dy)*scale, y + (c*dy-s*dx)*scale, r*scale, C, 1., tilt-turn, 1.22)
        return
    # Follow the tip in screen space above the moving page. Meet the original
    # reflection's position and radius before the wipe reaches the note.
    x, y = (ax+((x-627.)*c-(y-1254.)*s)*z/1254.,
            ay+((y-1254.)*c+(x-627.)*s)*z/1254.)
    u = S(n, 6062.4, END)
    if u:
        q = S(t, 100.98, 101.219)
        x, y = lerp(x, pickup.TX(t), u), lerp(y, pickup.TY(t), u)
        dx, dy = lerp(dx, -6.+10.*q, u), lerp(dy, -2.-8.*q, u)
        r = lerp(r, 17.4*pickup.event(t, 100.956, .275), S(n, 6064.75, END))
    v.star(x+dx, y+dy, r, C, 1., tilt, 1.22)


def install():
    hands, highlight = crownhand.pair, pickup.glint
    if getattr(highlight, '_tipnote274', False):
        return

    @wraps(hands)
    def release(v):
        n = v.t * 60.
        if START < n < END:
            opacity = S(n, START, 6039.) * (1.-S(n, 6063.4, END))
            if round(opacity*255):
                v.c.saveLayerAlpha(sk.Rect.MakeLTRB(704., 202., 958., 454.), round(opacity*255))
                try:
                    _tail(v, n)
                finally:
                    v.c.restore()
            if GLINT < n and v.t < PAGE:
                _glint(v, v.t, True)
        return hands(v)

    @wraps(highlight)
    def transfer(v, t):
        if PAGE <= t and t * 60. < END:
            return _glint(v, t, False)
        return highlight(v, t)

    transfer._tipnote274 = True
    crownhand.pair, pickup.glint = release, transfer
