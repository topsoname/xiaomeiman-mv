"""Carry the cheek's amber shadow past the moving wrist on the crescent.
Install after the four existing HushedMoon66 stacks through f9229.
Both shapes come from the live arm cel, in its original design units.
"""
from functools import wraps
import moonpaw
import cradlemotion as move
import oa_cradle
from paper import S, op, shape, sk


def _weight(t):
    f = 60.*t
    return S(f, 9124.71, 9137.5)*(1.-S(f, 9215.26, 9224.83))


class _Trace:
    ops = None

    def curve(self, pts, ink, *args):
        if ink == moonpaw.FUR:
            self.ops = pts


def _shade(v, pose, ops, k):
    # The elbow rests against the body. The held paw hangs a little
    # farther above the surface. Keep the shadow stable as the moon rolls.
    reach = (18.17+27.54j)*move.turn(-pose.roll-6.)

    def project(x, y):
        lift = .43+.57*S(y, 761., 959.)
        point = complex(x, y)+reach*lift
        return point.real, point.imag

    curve = [tuple(u for x, y in zip(q[::2], q[1::2]) for u in project(x, y))
             for q in ops]
    p = sk.Paint(AntiAlias=True)
    p.setShader(sk.GradientShader.MakeLinear([(630., 765.), (630., 984.)],
        [op(0xffdc693f, k*.296*h) for h in (0., .95, .862)], [0., .294, 1.]))
    p.setBlendMode(sk.BlendMode.kDarken)
    p.setMaskFilter(sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle, 2.28))
    v.c.drawPath(shape(*curve), p)


class _Return:
    def __init__(self, v, pose, k):
        self.v, self.pose, self.k = v, pose, k

    def curve(self, pts, ink, *args):
        v = self.v
        v.curve(pts, ink, *args)
        if ink != moonpaw.FUR:
            return
        # Reflect a little gold on the lower plane, under the untouched
        # pen strokes. Fade at the shoulder rather than outlining the joint.
        edge = shape(*pts)
        with v.at():
            v.clipshape(edge)
            delta = (10.72+17.75j)*move.turn(-self.pose.roll-6.)
            edge.offset(-delta.real, -delta.imag)
            v.clipshape(edge, True)
            p = sk.Paint(AntiAlias=True)
            p.setShader(sk.GradientShader.MakeLinear([(630., 772.), (630., 954.)],
                [op(0xffffc468, self.k*.298*a) for a in (0., .22, .84, 1.)],
                [0., .21, .839, 1.]))
            v.c.drawRect(sk.Rect.MakeLTRB(423., 771., 776., 1004.), p)


def install():
    cradle, arm = oa_cradle.cradle, moonpaw.arm
    if getattr(cradle, '_telltale183', False):
        return

    @wraps(cradle)
    def ground(v, m, h, r, u):
        cradle(v, m, h, r, u)
        k = _weight(v.t)
        if k < .0001:
            return
        trace = _Trace()
        arm(trace, m)
        with v.at(h.real, h.imag, r/371., m.roll):
            with v.at(move.CAT.real, move.CAT.imag, move.SCALE, 6.):
                v.c.translate(-move.BASE.real, -move.BASE.imag)
                _shade(v, m, trace.ops, k)

    @wraps(arm)
    def paw(v, m):
        k = _weight(v.t)
        return arm(_Return(v, m, k) if k > .0001 else v, m)

    ground._telltale183 = True
    oa_cradle.cradle, moonpaw.arm = ground, paw
