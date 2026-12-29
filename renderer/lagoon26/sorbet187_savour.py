"""Keep a single line during the press. Let her enjoy the taste just before
opening her eyes. Append to the two SugarSeam66 stacks after confection156.
"""
from functools import wraps
import acting_ink as ink
from paper import S, sk


class _Nib:
    def __init__(self, canvas, frame):
        self.canvas = canvas
        self.press = S(frame, 2281.18, 2291.47)*(1.-S(frame, 2293.58, 2301.35))
        self.smile = S(frame, 2293.34, 2301.19)*(1.-S(frame, 2304.37, 2314.18))

    def __getattr__(self, key):
        return getattr(self.canvas, key)

    def drawPath(self, p, paint, *args):
        # All coordinates are still in the local lip space of acting_ink.
        # Preserve the cheek clearance and final rotation of confection156.
        ops = list(p)
        if len(ops) != 8 or ops[0][0] != sk.Path.kMove_Verb:
            return self.canvas.drawPath(p, paint, *args)
        r = abs(ops[0][1][0].x())
        if r < 3.:
            return self.canvas.drawPath(p, paint, *args)
        pinch = .193*self.press - .177*self.smile

        def move(q):
            u = q.x()/r
            x = q.x()+(.904-u)*pinch*r
            y = q.y()*(1.+.323*self.press)
            # The corner nearest the sugar stays nearly still. The other
            # carries the change of expression on the unbroken tapered line.
            y += 5.64*self.smile*(.11+u*.296-(1.-.296*.33)*u*u)
            return x, y

        line = sk.Path()
        for verb, pts in ops:
            if verb == sk.Path.kMove_Verb:
                line.moveTo(*move(pts[0]))
            elif verb == sk.Path.kCubic_Verb:
                line.cubicTo(*[z for q in pts[1:] for z in move(q)])
            elif verb == sk.Path.kClose_Verb:
                line.close()
            else:
                return self.canvas.drawPath(p, paint, *args)
        return self.canvas.drawPath(line, paint, *args)


def install():
    base = ink.gentle
    if getattr(base, '_sorbet187', False):
        return

    @wraps(base)
    def taste(canvas, n, t):
        frame = t*60.
        if n == 'floss' and 2281.18 < frame < 2314.18:
            canvas = _Nib(canvas, frame)
        return base(canvas, n, t)

    taste._sorbet187 = True
    ink.gentle = taste
