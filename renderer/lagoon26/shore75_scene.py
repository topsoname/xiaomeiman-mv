"""Carry the rosette's flower into the sea window before it becomes the sun.

Append to ForgetMeNot02 and BlueBloom02.  The existing petal, face, cloud,
sea, photo clock, type, and shutter remain in their native time domain.
"""
from dataclasses import replace

from paper import C, P, S, lerp, mix, op, pi, sat, sin, sk
from indicate import xy
import stitch_bloom as bloom
import glee
import sunlace

# The previous cel is still opaque over the tiny opening.  Match the
# stationary rim and the drawing beneath it at the end of the old zoom.
ENTER = 6619.6
LAND = 6649.8


def _clear_edge(v, f, centre, scale):
    """Lift only the old ink immediately ahead of the new paper edge."""
    alpha = S(f, 6620.2, 6625.84)
    if alpha < .001 or S(f, 6615.18, 6633.42) > .9999:
        return
    inner = 420. * scale + 13.
    spread = 135.
    radius = inner + spread
    ink = sk.Paint(AntiAlias=True)
    ink.setShader(sk.GradientShader.MakeRadial(
        (0., 0.), radius,
        [op(C, alpha * k) for k in (1., .765, .166, .0)],
        [(inner + k * spread) / radius for k in (0., .31, .74, 1.)]))
    with v.at(*xy(centre)):
        v.c.drawCircle(0., 0., radius, ink)


def _window(v, u, f, centre, scale, flower):
    """Frame and land have different depths, the reflected light follows the flower."""
    scene = glee.MAIN
    magnification = lerp(.707, 1., S(f, 6619., 6640.25))
    horizon = lerp(441., sunlace.SITE.imag + scene.horizon, S(f, 6619., 6645.6))
    sun = scene.sun(u)
    coast = complex(lerp(centre.real, (flower - sun).real, .417),
                    horizon - scene.horizon * magnification)
    local = (flower - coast) / magnification
    view = replace(scene, dot=scene.dot + local - sun)

    with v.at(*xy(centre), scale):
        v.dot(0., 0., 399., C)
        with v.at():
            v.disc(0., 0., 389.)
            with v.at(*xy((coast - centre) / scale), magnification / scale):
                glee.sky(v, u, view, False)
        v.dot(0., 0., 419., C, 1., 3.31)


def _release(v, t, x):
    f = t * 60.
    z, _, _ = sunlace.position(t, x)
    # Launch on the original tangent, leave the landing with zero velocity.
    p = sat((f - 6620.) / (LAND - 6620.))
    centre = ((854. + 388.j) * (1. - p)**3
              + 3. * (768. + 289.j) * p * (1. - p)**2
              + sunlace.SITE * (3. - 2. * p) * p * p)
    radius = S(f, 6613.74, LAND)
    scale = radius + .167 * sin(pi * radius)
    # Clear on the cream stock before the tint so the empty field stays flat.
    _clear_edge(v, f, centre, scale)
    color = mix(C, P, S(t, 110.307, 110.812))
    v.all(color, S(t, 110.253, 110.557))
    reveal = S(f, 6620.12, 6625.92)
    if reveal > .001:
        with sunlace.fade(v, reveal):
            _window(v, t - sunlace.ZERO, f, centre, scale, z)
    sunlace.seed(v, t, x)


def install():
    old = bloom.dawn
    if getattr(old, '_shore75_release', False):
        return

    def dawn(v, t, x):
        if ENTER < t * 60. < LAND:
            return _release(v, t, x)
        return old(v, t, x)

    dawn._shore75_release = True
    bloom.dawn = dawn
