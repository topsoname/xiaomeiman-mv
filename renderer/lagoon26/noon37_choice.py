"""The kitten sees the red bow before reaching for it.  Layer after stitch_cut.

Use the existing face, lash paths, eye sockets and blink.  The two irises
converge within the moving sockets until the already drawn smile closes
them.  The bow, the silhouette and both ends of the hand-off are unaltered.
"""


class _Reflection:
    """Restrict projection to the three ellipses of one eye's ink pass."""

    def __init__(self, paper, h, side, weight, opening):
        self.paper = paper
        self.h = h
        self.side = side
        self.weight = weight
        self.opening = opening
        self.centre = None

    def __getattr__(self, key):
        return getattr(self.paper, key)

    def oval(self, x, y, w, height, c, a=1., sw=0):
        h, s, d = self.h, self.side, self.weight
        # Centre of the near red knot stays at x=1045 throughout the reach.
        # Set separate targets for the two eyes, accounting for mirrored ink.
        px, py = -4.28 - .73*s, 1.13 - .31*s
        if c == h.INK:
            self.centre = x
            height += 1.05*d
        elif c == h.GLOW and self.centre is not None:
            if (x - self.centre)*s > 0.:
                # Large catchlight travels with the eye.
                px += 3.49
                py -= 2.75
                k = h.S(self.opening, .324, .735)
            else:
                # The small, lower reflection stays inside the lid as it tilts.
                px -= 4.08
                py = 1.42 - .12*s - .61*h.S(self.opening, .74, .53)
                k = (1. - .06*d)*h.S(self.opening, .38, .735)
            # No stray bright pinprick on the last exposed sliver of iris.
            if k < .118:
                return
            w *= k
            height *= k
        else:
            return self.paper.oval(x, y, w, height, c, a, sw)
        x = h.lerp(x, s*px, .95*d)
        y = h.lerp(y, py, d)
        return self.paper.oval(x, y, w, height, c, a, sw)


def install():
    import stitch_palm
    h = stitch_palm.h
    if getattr(h.Head, '_choice37', False):
        return

    class Watching(h.Head):
        _choice37 = True

        def eye(self, v, s, level):
            f = v.t*60.
            if 7245. < f < 7326.:
                # One short glance, lids follow two frames later. Release
                # under the existing blink, before looking up at the flower.
                hold = h.S(f, 7245., 7251.5)*h.S(f, 7326., 7324.)
                lids = h.S(f, 7247., 7256.)*h.S(f, 7324., 7316.)
                level *= 1. - .041*lids
                v = _Reflection(v, h, s, hold, level)
            return super().eye(v, s, level)

    h.Head = Watching
