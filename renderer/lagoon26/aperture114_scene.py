"""Steady the moving metal just before the reflected star finds its track.

After redglass52 on SnowLens52_03 only. Preserve the photographed scene,
inner aperture, click, actor, reading time, and each shutter sample.
The two calls that need the same rim are the housing and reflected arc.
"""
from dataclasses import replace
from types import FunctionType, SimpleNamespace


def _local(draw, **overrides):
    # A private set of bearings for this view, not a change to the shared
    # timing helpers or any other camera that reads the current rail.
    return FunctionType(draw.__code__, {**draw.__globals__, **overrides},
                        draw.__name__, draw.__defaults__, draw.__closure__)


def install():
    import aureole as iris
    import relief36 as lens
    import steadicam29 as rail
    import sandglass29
    import polarglass29
    from paper import S

    if getattr(iris, '_aperture114', False):
        return
    original, light = iris.housing, iris.beacon
    assert original is lens.engrave and lens.after is sandglass29.barrel
    assert light is polarglass29.beacon and getattr(rail, '_redglass52', False)
    p = rail.settings
    assert p.cut == 89. and p.starboard is lens.control.path.starboard

    def extension(x, a=0., b=1.):
        # The moving lip already brakes at the stop. A second ease at
        # this end used to bring it nearly to rest, then rush inward.
        if a == p.cut and b == 337.:
            return rail.glide(x, a, b, 61., 0.)
        return S(x, a, b)

    # Bring up the long and short strokes separately. Hold focus on the
    # kitten while the engraved metal passes, resolving it at the stop.
    a, b, c, d = p.gleam
    timing = (a+1.72/60., b+1.68/60., c+2.16/60., d+1.92/60.)
    local = SimpleNamespace(settings=replace(p, gleam=timing))
    metal = _local(lens.after, motion=local, S=extension)
    reflection = _local(light, S=extension)
    optic = lens.control

    def plane(t, a=0., b=1.):
        if a == optic.clear and b == 186.231:
            return S(t*60.-11100., 70.87, 74.51)
        if a == 185.911 and b == 186.045:
            return S(t, a, b)*(1.+.38*S(t*60.-11100., 62., 68.)/optic.focus)
        return S(t, a, b)

    engrave = _local(original, after=metal, S=plane)

    def housing(v, t, r):
        if 11154.2 < t*60. < 11174.72:
            return engrave(v, t, r)
        return original(v, t, r)

    def beacon(v, t, *args, **kw):
        if 11154.2 < t*60. < 11174.72:
            return reflection(v, t, *args, **kw)
        return light(v, t, *args, **kw)

    iris.housing, iris.beacon = housing, beacon
    iris._aperture114 = True
