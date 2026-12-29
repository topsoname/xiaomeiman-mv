"""The kitten considers the navy bow, then recognizes the red one.

Append after noon37_choice, including needle295_pass on Needle85_02.
The collar stays on its own pose. Reproject the head in its existing
camera and draw the whiskers from that same pose on the final ink pass.
"""
from dataclasses import replace

_FIRST = 7230.6
_LAST = 7303.9


def _attention(s, f, q):
    # The middle loop shines at 7247.64. The red loop peaks at 7264.02.
    # Eyes move first. The little turn starts 2.75 frames behind them.
    settle = s(f, _FIRST, 7246.2)
    look = settle*s(f, _LAST, 7283.)
    choice = s(f, 7251.6, 7256.8)
    blue = look*(1. - choice)
    red = look*choice
    far = settle*s(f, 7268.75, 7254.35)
    near = s(f, 7254.35, 7268.75)*s(f, 7292.9, 7270.)
    q = replace(q, yaw=q.yaw + .67*near - 1.13*far,
                pitch=q.pitch + 4.25*near - .63*far,
                roll=q.roll - 12.24*far + .93*near,
                left=q.left*(1. - .039*blue), right=q.right*(1. - .039*blue))
    return q, blue, red


class _Look:
    """Place the existing pupil and two highlights inside the drawn lid."""
    def __init__(self, paper, h, side, blue, red):
        self.paper, self.h, self.side = paper, h, side
        self.blue, self.red = blue, red
        self.centre = None

    def __getattr__(self, key):
        return getattr(self.paper, key)

    def oval(self, x, y, w, height, c, a=1., sw=0):
        s, b, r = self.side, self.blue, self.red
        # The closer knot lies lower and farther right in the eye sockets.
        # The two eyes have slightly different angles on it.
        x0, y0 = -5.25 - .23*s, -1.58 + .04*s
        x1, y1 = -2.93 - .74*s, 1.72 - .25*s
        if c == self.h.INK:
            self.centre = x
            d = .061*r
            w *= 1. + d
            height *= 1. + .9*d
        elif c == self.h.GLOW and self.centre is not None:
            if (x - self.centre)*s > 0.:
                x0, y0 = x0 + 3.52, y0 - 2.62
                x1, y1 = x1 + 3.52, y1 - 2.79
            else:
                # Keep the small highlight above the moving lower lid.
                x0, y0 = x0 - 4.14, y0 + 2.
                x1, y1 = x1 - 4.26, 1.42 - .14*s
        else:
            return self.paper.oval(x, y, w, height, c, a, sw)
        x = x*(1. - b - r) + s*(x0*b + x1*r)
        y = y*(1. - b - r) + y0*b + y1*r
        return self.paper.oval(x, y, w, height, c, a, sw)


def install():
    import stitch_palm
    h = stitch_palm.h
    original = h.Head
    if getattr(original, '_pick451', False):
        return

    class Turn(original):
        def __init__(self, q, blue, red):
            super().__init__(q)
            self.blue, self.red = blue, red

        def eye(self, v, side, level):
            lens = _Look(v, h, side, self.blue, self.red)
            return super().eye(lens, side, level*(1. + .012*self.red))

    class Choosing(original):
        _pick451 = True
        _pose = None

        def show(self, v, *args, **kwargs):
            f = v.t*60.
            self._pose = None
            if _FIRST < f < _LAST:
                self._pose = Turn(*_attention(h.S, f, self.q))
                return self._pose.show(v, *args, **kwargs)
            return super().show(v, *args, **kwargs)

        def whiskers(self):
            if self._pose is not None:
                return self._pose.whiskers()
            return super().whiskers()

    h.Head = Choosing
