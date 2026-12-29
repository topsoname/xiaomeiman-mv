"""Moonlit first leaf, study 16. Append after the current layers in Chime04,
Buttercup01 and Buttercup02. No new geometry, marks or backdrop.
"""
from math import hypot

# Pale reflected sky, warm paper at the meeting of the two colours.
# The last colour is still the existing golden leaf's own palette.
PALETTE = (('face', 0xffc4daf2, 0xffffdab5),
           ('dark', 0xff82abe6, 0xffdea68b),
           ('vein', 0xff5274bf, 0xffea8353))
STOPS = tuple(i/24. for i in range(25))


def install():
    from copy import copy
    from dataclasses import dataclass, replace
    from paper import mix, S, op, sk
    from indicate import turn
    import laurel, prismdog as stage, ns_sky, forthestar as star
    import lead6_vein as brush

    previous = stage.dye
    if getattr(previous, '_nightarc118', False):
        return
    ornament0 = laurel.ornament

    @dataclass(frozen=True)
    class Wash(laurel.Enamel):
        focus: tuple = ()
        radius: float = 0.
        palette: tuple = ()

    def dye(q, t, j):
        a, b = previous(q, t, j)
        f = t*60.
        if j != 0 or not 8628.55 < f < 8679.4:
            return a, b

        sky = {key: mix(getattr(stage.BUD, key), col, b)
               for key, col, _ in PALETTE}
        if f < 8644.5:
            q.col = replace(q.col, **sky)
            return a, b

        # Project the existing falling light into the local blade. While
        # the branch is still rising, its camera offset counts too.
        m = ns_sky.CAST
        height = 1j*m.low*(1.-S(t, m.rise, m.height))
        ray = star.place(t) - height
        near = .80*S(abs(ray-q.end), 137., 28.)
        p = (ray-q.p) / (turn(q.th)*q.sz)
        focus = (p.real, p.imag/q.yaw)
        radius = hypot(*focus)

        def tint(key, mid, r):
            # Only the tip can catch a little spill ahead of contact.
            # It takes another eight frames to reach the root. The
            # folded lower edge stays cool a fraction longer.
            start = brush.CONTACT*60.-.14 + 8.10*r + (.37 if key=='dark' else 0.)
            edge = .61*(S(r*radius, 192., 0.)*near)
            u = edge + (1.-edge)*S(f, start, start+9.57)
            c = mix(sky[key], getattr(stage.tree.SUNNY, key), u)
            c = mix(c, mid, .62*4.*u*(1.-u))
            if key == 'vein':
                # Carry the old vein accent with the same light.
                h = brush.CONTACT + .203*r
                pulse = brush.GLOW*S(r, .32, .22)*S(t, h, h+.063)*(1.-S(t, h+.063, h+.147))
                c = mix(c, 0xfffff8cc, pulse)
            return c

        bands = tuple(tuple(tint(key, mid, r) for r in STOPS)
                      for key, _, mid in PALETTE)
        # The stalk uses the last colour of the wash, exactly where the
        # blade joins it. Face animation and the second leaf are untouched.
        colors = vars(q.col).copy()
        for (key, _, _), band in zip(PALETTE, bands):
            colors[key] = band[-1]
        q.col = Wash(**colors, focus=focus, radius=radius, palette=bands)
        return a, b

    def ornament(v, g, *args, **kwargs):
        if not isinstance(g, Wash):
            return ornament0(v, g, *args, **kwargs)
        q = copy(v)
        fills = {band[-1]: band for band in g.palette}

        def draw(path, col, sw=0., a=1.):
            if sw or col not in fills:
                return v.path(path, col, sw, a)
            row = [op(c, a) for c in fills[col]]
            if min(row) == max(row):
                return v.path(path, row[0])
            ink = sk.Paint(AntiAlias=True)
            ink.setShader(sk.GradientShader.MakeRadial(g.focus, g.radius, row, STOPS))
            v.c.drawPath(path, ink)

        q.path = draw
        return ornament0(q, g, *args, **kwargs)

    dye._nightarc118 = True
    stage.dye = dye
    laurel.ornament = ornament
