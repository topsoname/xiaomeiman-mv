"""Airmail01 · the lower leaf turns under the hand (60 fps, f5686..5699).

Append after the existing reel. The photograph, actor and camera exposure
keep their own clocks. Only the wiping matte and its narrow cream edge move.
"""
from functools import wraps

import cut
from paper import C, S, polygon, sat, sc, sk


def _edge(x, n):
    # Follow the original diagonal through the pin. Below the pin, the
    # page catches up under the knuckles. The slope remains negative
    # throughout, even at the fullest curl. The front of the thumb thus
    # arrives whole within a single exposure, after the wrist is readable.
    curl = S(n, 5685.5, 5693.75) * S(n, 5699.5, 5693.25)
    y = 244.
    h = (1150. - y) / 3.
    dx = h * 412. / 1200.
    u = x - (y - 550.) * (412. / 1200.)
    line = sk.Path()
    line.moveTo(x + 206., -50.)
    line.lineTo(u, y)
    line.cubicTo(u - dx, y + h,
                 u - 2. * dx + 167. * curl, y + 2. * h,
                 x - 206. + 225. * curl, 1150.)
    return line


def _turn(v, table, portrait, n):
    from silver import grip

    t = v.t
    phase = sat((t - portrait.start) / portrait.span + portrait.lead)
    edge = _edge(2420. * sc(phase) - 220., n)
    leaf = sk.Path(edge)
    leaf.lineTo(-400., 1150.)
    leaf.lineTo(-400., -50.)
    leaf.close()

    cut.drawshot(v, table)
    with v.at():
        v.c.clipPath(leaf, sk.ClipOp.kIntersect, False)
        cut.drawshot(v, portrait)
    # Both foreground objects are present on both sides of the page.
    # Keep their original holdouts, including the little flower.
    with v.at():
        v.c.clipPath(polygon(grip(t)), sk.ClipOp.kDifference, True)
        if 94.768 < t < 94.846:
            from daystrip import pin_path
            v.c.clipPath(pin_path(t), sk.ClipOp.kDifference, True)
        v.path(edge, C, 14)


def install(enabled=True):
    prior = cut.draw
    if getattr(prior, '_harbourglass99', False):
        if not enabled:
            cut.draw = prior.__wrapped__
        return
    if not enabled:
        return
    for table, portrait in zip(cut.shots, cut.shots[1:]):
        if (table.name == 'bloomroll' and portrait.name == 'inspect'
                and portrait.join == 'page' and abs(portrait.start - 94.785) < .00001):
            break
    else:
        return

    @wraps(prior)
    def draw(v):
        n = 60. * v.t
        if 5685.5 < n < 5699.5:
            return _turn(v, table, portrait, n)
        return prior(v)

    draw._harbourglass99 = True
    cut.draw = draw
