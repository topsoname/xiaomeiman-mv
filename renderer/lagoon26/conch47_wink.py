"""Let the first type bubble's original recoil breathe out its final 11 ms."""


class _Radii:
    # The ornament centers have their own paths and must not be rescaled.
    def __init__(self, v, k):
        self.v, self.k = v, k

    def __getattr__(self, name):
        return getattr(self.v, name)

    def at(self, x, y, s, *args):
        return self.v.at(x, y, s * self.k, *args)

    def star(self, x, y, r, *args):
        return self.v.star(x, y, r * self.k, *args)

    def flower(self, x, y, r, *args):
        return self.v.flower(x, y, r * self.k, *args)


def install():
    import droplets
    if getattr(droplets, '_conch47_wink', False):
        return
    bubble = droplets.bubble

    def render(v, i):
        if i == 0 and 106.534 <= v.t < 106.545:
            v = _Radii(v, 1. + .039 * droplets.event(v.t, 106.314, .231))
        return bubble(v, i)

    droplets.bubble = render
    droplets._conch47_wink = True
