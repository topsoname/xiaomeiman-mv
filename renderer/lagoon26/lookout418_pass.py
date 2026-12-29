"""A strip of dawn behind the reflected cat and an answering glint on the old arc.

Append after signal301_pass on Signal86_02 through Signal86_06. With no
arguments install() chooses Q. install(glint=False) selects the plain P proof.
"""
from functools import wraps
import numpy as np
import skia as sk
from paper import S, mix, pt
from relay import tint
import pupil34 as glass

ENTER, EXIT = 1442., 1587.


def _haze(v, x, y, w, h, color, weight, center=.24):
    if weight < .0005:
        return
    with v.at(x, y, w, 0., h):
        brush = sk.Paint(AntiAlias=True)
        brush.setShader(sk.GradientShader.MakeRadial(
            (0., 0.), 1., [tint(color, weight*k) for k in (1., .92, .39, 0.)],
            [0., center, .68, 1.]))
        v.c.drawCircle(0., 0., 1., brush)


def direction(n):
    # The eye looks up along the existing 68-unit catchlight. These keys
    # follow the eye-to-pupil line measured on the convex projection.
    return 204.+19.86*S(n, 1515., 1533.)+.8*S(n, 1533., 1546.)


def _echo(v, n):
    k = S(n, 1517.7, 1527.7)*(1.-S(n, 1530.6, 1545.))
    if k < .0005:
        return
    angle = direction(n)
    x, y = pt(0., 0., 68., angle)
    with v.at(x, y, 1., angle-90.):
        _haze(v, 0., 0., 17., 7., 0xffffa655, .38*k)
        _haze(v, 0., 0., 9., 5., 0xffffedba, .37*k)
    with v.at(x, y, 1.04*k**.43, -5.):
        v.curve([(0., -9.8), (.84, -1.8, 2., -.84, 8.2, 0.),
                 (2., .84, .84, 1.8, 0., 9.8), (-.84, 1.8, -2., .84, -8.2, 0.),
                 (-2., -.84, -.84, -1.8, 0., -9.8), ()], 0xfffdf2df, 0., k*.98)


def _shore(v, t, p, glint):
    # Reuse pupil34.changed's world, projection and paint functions. Keep
    # the original hillside, ledge and every cat stroke in their own planes.
    ox, oy, scale, angle = glass.track(t)
    world = glass.g.Set(t, p).world()
    xyz = np.array(world.points)
    xyz[:, 0] += ox
    xyz[:, 1] += oy
    xy, mag = glass.g.solve(xyz, p.R*scale)
    xy, mag = xy/scale, mag/scale
    land, kitten = world.strokes[:4], world.strokes[4:]
    if [row[-1] for row in land] != ['far', 'far', 'street', 'street'] or kitten[0][-1] != 'kitten':
        raise RuntimeError('Recheck the four harbour paths in meniscus34.Set.world')

    n = t*60.
    k = S(n, ENTER, 1474.)*(1.-S(n, 1564., EXIT))
    x, y = xy[land[1][0]+1]          # waterline
    back = xy[land[2][0]+3, 1]      # far edge of the walk
    a, b = xy[land[3][0]+3]         # front edge under the paws

    def palette(layer, color, alpha):
        if layer=='far':
            color = mix(color, 0xffaec9e4, k*.27)
        return color, alpha

    with v.at(0., 0., 1., -angle):
        _haze(v, x+2., y-16., 109., 49., 0xffbfd7ef, .28*k, .31)
        _haze(v, x-9., y-4., 110., 34., 0xffffd9ad, .33*k, .30)
        glass.g.paint(v, land[:-1], xy, mag, palette)
        _haze(v, a, b-.46*(b-back), 119., 26., 0xffc5daec, k*.39, .41)
        _haze(v, x-4., y+6., 121., 55., 0xfff1f1ed, k*.12, .39)
        glass.g.paint(v, land[-1:], xy, mag, glass.mapcolor)
        glass.g.paint(v, kitten, xy, mag, glass.mapcolor)
    if glint:
        _echo(v, n)


def install(glint=True):
    previous = glass.changed
    if getattr(previous, '_lookout418', False):
        return

    @wraps(previous)
    def projected(v, t, param):
        if ENTER < t*60. < EXIT:
            return _shore(v, t, param, glint)
        return previous(v, t, param)

    projected._lookout418 = True
    glass.changed = projected
