"""The last star in the jar crosses the enamel lintel and finds the keyhole.

MoonShutter01 / 02, after shore59_scene, in the two original V34 stacks.
Only the light received by the shut frame changes. The projected leaf,
incoming star, fine thread, lettering and lock's own light keep their marks.
"""
from functools import wraps

from indicate import turn, xy
from paper import S, mix, op, sk
import rooflight as roof
import shore59_scene as trim
import windowkey as key

_HONEY = 0xffffd07f
_BRASS = 0xfffaa269
_EDGE = 0xffffcd81
_RETURN = 0xfff48b4d
_SHADE = mix(0xff101c3e, 0xff403750, .459)


def _pool(v, box, x, y, rx, ry, ink, alpha, shade=False):
    if alpha < .001:
        return
    left, top, right, bottom = box
    left, right = max(left, x-rx), min(right, x+rx)
    top, bottom = max(top, y-ry), min(bottom, y+ry)
    if right <= left or bottom <= top:
        return
    mode = sk.BlendMode.kDarken if shade else sk.BlendMode.kSrcOver
    p = sk.Paint(AntiAlias=True, BlendMode=mode)
    stops = [0., .117, .313, .508, .721, .87, 1.]
    colors = [op(ink, alpha*w) for w in (1., .948, .707, .405, .188, .053, 0.)]
    p.setShader(sk.GradientShader.MakeRadial((0., 0.), 1., colors, stops))
    with v.at(x, y, rx, 0., ry):
        v.c.drawRect(sk.Rect.MakeLTRB((left-x)/rx, (top-y)/ry,
                                      (right-x)/rx, (bottom-y)/ry), p)


def _glance(v, t, f):
    lens = roof.Lens(t)
    level = S(f, 7990., 7999.8) * (1. - S(f, 8019.72, 8024.67))
    level *= S(t, 132.985, 133.43)  # the room is still coming up

    def local(when):
        return (key.flight(when)-lens.center) / (lens.size*turn(lens.bank))

    def row(y, depth):
        _, h, w = lens.on(0., y, depth)
        return h/w

    # The transverse edges remain level in the unbanked window projection.
    k = trim.HOOD
    top, lip, front = row(-402., 53.*k), row(-396., 57.*k), row(-382., 57.*k)
    rear, stile = row(-375., 12.), row(-348., roof.ZA+roof.THICK)
    source = local(t)
    trace = local(t - 2.98/60.)

    def mark(y0, y1, tint, strength, width, depth, end):
        # Run out softly before reaching the end grain.
        rx = min(226.*width, max(1., end-abs(trace.real)))
        a = min(.938, strength*.87*1.4) * level
        _pool(v, (-end, y0, end, y1), trace.real, trace.imag, rx, 102.*depth, tint, a)

    with v.at(*xy(lens.center), lens.size, lens.bank):
        mark(top-1.485, lip, _HONEY, .971, 1.04, 1., 438.)
        mark(lip, front, _BRASS, .697, 1., 1.07, 438.)
        mark(front-1.61, front+1.34, _EDGE, .869, .961, .927, 438.)
        # The recess under the cap stays blue. Only its rail faces the star.
        mark(rear, stile, _RETURN, .401, .97, .936, 377.)
        mark(stile-2.14, stile+2.31, _HONEY, .868, .95, .968, 344.)

        # A short return on the meeting stiles leads into the older golden
        # light inside the lock. Finish before the shutter leaves separate.
        h = local(t + .816/60.).imag
        a = .879*level*S(h, -407., -286.)*(1. - S(h, -238., -117.))
        y = -274. + 17.*S(h, -364., -152.)
        _pool(v, (-101., -347., 101., -168.), 0., y, 71., 64., _RETURN, .312*a*.31)
        _pool(v, (-12., -347., 12., -168.), 0., y, 10.78, 65., _EDGE, a)

        # Hold the crossing clear of the pale lines. Darken affects only
        # brighter paint, and the foreground star is drawn afterwards.
        _pool(v, (-495., -666., 388., 132.), source.real, source.imag,
              114.*1.049, 112.*1.049, _SHADE, .935*level, True)


def install(enabled=True):
    old = key.paint
    if getattr(old, '_moonwake126', False):
        if not enabled:
            key.paint = old.__wrapped__
        return
    if not enabled:
        return

    @wraps(old)
    def paint(v, t):
        f = t*60.
        if 7990. < f < 8024.67:
            _glance(v, t, f)
        return old(v, t)

    paint._moonwake126 = True
    key.paint = paint
