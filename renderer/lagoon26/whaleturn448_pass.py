"""Moonlit breach. One quiet smile carries the breath up to the red flower.

Append to WhiteWake89_01, WhiteWake89_02 and PearlMoon77_04. The live
swimmer keeps its own skin, camera, palette, timing and three blush strokes.
"""
from functools import wraps
from math import atan2, degrees, hypot, sin
from paper import S, shape
from voyage_whale import Whale


def _lid(q, breath):
    # The four cubics start on the original 22 by 24 oval. The lifted
    # cheek takes the lower lid farther, as on the daytime calf.
    span = 14.9875*1.11*(1.+.028*breath)
    height = 1.145*(1.+.05*breath)
    r = 11.+(span-11.)*q
    tip = 3.66316*height*q
    top = -12.+(12.-8.71579*height)*q
    lower = 12.-(12.+2.56421*height)*q
    high = -6.62742+(6.62742-.82105*height)*q
    low = 6.62742+(2.14737*height-6.62742)*q
    shoulder = 6.07513+(.51*span-6.07513)*q
    outer = r-.03716*span*q
    inner = r-.22477*span*q
    return shape(
        (-r, tip),
        (-outer, high, -shoulder, top, 0., top),
        (shoulder, top, outer, high, r, tip),
        (inner, low, shoulder, lower, 0., lower),
        (-shoulder, lower, -inner, low, -r, tip), ())


def _answer(d, f):
    # Hold the glance through the ascent, then replace the single blink.
    close, crest, ease, clear = 10029.16, 10035.64, 10049.57, 10056.84
    q = S(f, close, crest)*(1.-S(f, ease, clear))
    cheek = .99*S(f, close-1.28, crest-.68)*(1.-S(f, ease+.83, clear+1.18))
    breath = S(f, crest-1.32, crest+4.69)*(1.-S(f, crest+4.69, ease+1.12))
    v = d.v
    x, y = d.skin(-251., .19)
    dx, dy = d.skin(-222., .19)-[x, y]
    z = hypot(dx, dy)/29.
    with v.at(x, y, z, degrees(atan2(dy, dx))):
        if q < .00001:
            v.oval(0., 0., 22., 24., d.ink)
        else:
            lens = _lid(q, breath)
            v.path(lens, d.ink)
        if q < .79:
            with v.at():
                if q >= .00001:
                    v.clipshape(lens)
                glint = (1.-.37*q)*(1.-S(q, .35, .79))
                v.dot(-3., -3.-1.56*q, 3.9*glint, d.bright)
                # oa_crown's bead and moonlight at this point in the breach.
                # Both follow the lid and return to their original positions.
                blue = 1.-S(q, 0., .555)
                if blue > .0001:
                    with v.at(0., -1.35*q, 1., 0., 1.-q):
                        v.oval(3.1+.33*sin(d.clock*3.), 4.72,
                               7.50, 4.77, 0xff537cbd, .614*blue)
                        v.dot(4.46, 3.89, 1.73, 0xffffe4ac, .961*blue)
        rise = 4.05*cheek+.70*breath
        for j in range(3):
            v.line(13.+7.*j, 16.-rise, 9.+7.*j, 23.-rise, d.accent, 3.8)


def install():
    original = Whale.eye
    if getattr(original, '_whaleturn448', False):
        return

    @wraps(original)
    def eye(d):
        f = d.v.t*60.
        if 10024.10 < f < 10058.03:
            return _answer(d, f)
        return original(d)

    eye._whaleturn448 = True
    Whale.eye = eye
