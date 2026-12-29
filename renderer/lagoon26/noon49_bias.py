"""One gust under the diagonally folded sail.

Append after oa_scene and each current shot's other plugins for
[9470,9480), [9480,9510), [9510,9540). Leaves SilverTide #208 alone.
Only manipulates the existing cloth surface, upstream of its hem and print.
"""
from functools import lru_cache, wraps
from math import sin, sqrt
import numpy as np
import canvasail as cloth
import oa_linen as linen
from oa_dawn import pose
from paper import S
from skiff import SHEET

_FIRST, _FLAT, _LAST = 9475.1, 9497.74, 9533.63
_ROOT2 = sqrt(2.)
ramp = linen.ramp


@lru_cache(maxsize=4)
def _profile(n, turn):
    """Integrate unit tangents away from the hinge, subtracting its rigid turn.

    The diagonal and the flower side stay pinned. On the free side the
    first bend takes up slack, then the second follows before the fold
    turns edge-on. The length of the upper hem is preserved in 3D.
    """
    bend = .952*S(n, 9475.1, 9486.68)*(1.-S(n, 9489.58, _FLAT))
    curl = .740*S(n, 9479.7, 9490.17)*(1.-S(n, 9490.17, _FLAT))
    axis = np.linspace(0., 1.34, 193)
    q = .5*(axis[1:]+axis[:-1])
    tilt = .427*bend*np.sin(2.*np.pi*q)*ramp(q, .01, .116)
    tilt += .241*curl*np.sin(np.pi*q)
    base = turn*np.pi
    delta = np.exp(1j*(tilt+base))-np.exp(1j*base)
    return axis, np.r_[0., np.cumsum(delta*(axis[1]-axis[0]))]


def _curl(sheet, n, x, y, face, xyz):
    if face == 2:
        # The hinge is now a true 3D axis. Use its rest-space coordinate.
        r = (1.-np.asarray(x))*cloth.W/cloth.H-.5*(np.asarray(y)+1.)
    else:
        # The two earlier returns are still closing. Sample them in the
        # frame of the front panel so shared edges cannot part.
        r = (cloth.W-xyz[...,0]-xyz[...,1])/cloth.H
    move = np.interp(r, *_profile(n, sheet.d))
    xyz[...,0] -= cloth.H*.5*move.real
    xyz[...,1] -= cloth.H*.5*move.real
    xyz[...,2] += cloth.H/_ROOT2*move.imag


def _glaze(v, points, idx, parts):
    # Combine all glazes on one mesh. Its shared edges are drawn once.
    total = sum(weight for _, weight in parts)
    ink = np.rint(np.minimum(1., total)*255.).astype(np.uint32)<<24
    denom = np.maximum(1.e-7, total)
    for shift in (16, 8, 0):
        channel = sum(w*((c>>shift)&255) for c, w in parts)
        ink |= np.clip(np.rint(channel/denom), 0, 255).astype(np.uint32)<<shift
    linen.shade(v, points, ink, idx)


def _light(v, p):
    n = v.t*60.
    if not 9477.1 < n < _LAST:
        return
    a = p.a
    f, z, idx = linen.warp(cloth.SIDE, 1., 49, 49)
    points = p.map(f, z)
    u, w = (1.-f)/(1.-cloth.SIDE), .5*(z+1.)
    d = u-w
    center = (u+w)*.5
    mid = np.sin(np.pi*np.clip(center, 0., 1.))**.84
    hem = np.minimum(np.minimum(u, w), np.minimum(1.-u, 1.-w))
    # This is the existing disc at the back of the boat. The seam has
    # two layers, so it admits less light than the center of the cloth.
    s = pose(v.t)
    distance = np.hypot(points[...,0]-s.x, points[...,1]-s.y)-s.r
    feather = 10.+.049*s.r
    bright = ramp(distance, feather, -feather)*(.26+.74*ramp(hem, .033, .083))
    light = S(n, 9479.4, 9487.21)*(1.-S(n, 9502., 9524.))
    warm = .39*bright*light*(1.-.833*S(a.d, .206, .552))

    # A ridge starts by the loop and travels towards the free corner.
    # The turned side starts catching cool skylight slightly before
    # the last diagonal begins to close.
    far = ramp(d, -.012, .016)
    fold = ramp(n, 9477.1+3.86*center, 9486.22+5.61*center)*(1.-S(n, 9506., 9522.))
    turned = S(a.d, .075, .527)
    core = ramp(d, .03, .25)*ramp(d, .53, .34)
    edge = ramp(d, .418, .58)*ramp(d, .958, .71)
    blue = fold*far*.817*(.78+.16*core+.056*turned)
    lit = warm*far*fold*(1.-turned)
    line = ramp(d, -.012, .01)*ramp(d, .038+.068*mid, .01+.042*mid)
    wear = fold*ramp(d, .009, -.009)*ramp(d, -.113, -.06)
    lap = S(n, 9492.2, 9498.1)*(1.-S(n, 9506., 9516.))
    parts = [
        (0xffbf48, warm*(1.-far*fold)),
        (0xfffff8, (1.-far)*fold*(1.-bright)*.184),
        (0xb9d8f8, blue*(1.+lit*.11)),
        (0xf2f7ff, 1.14*lit),
        (0xf7fcff, fold*.54*edge),
        (0xaccdf3, wear*(.102*(1.-bright)+.45*lap)),
        (0xea9546, wear*.168*bright*(1.-lap)),
        (0xfffcf4, line*fold*(.75-.46*turned)),
    ]
    # Follow the original two short tension marks rather than adding
    # creases. Each loses its shadow as the large sail fills.
    sail = S(n, 9495., 9509.)*(1.-S(n, 9521., _LAST))
    if sail > 0.:
        for f0, h0, length in ((.989,-.55,.038), (.982,.521,.118)):
            ph = (u*(1.-cloth.SIDE)-(1.-f0))/length
            span = ramp(ph, .03, .29)*ramp(ph, 1.53, .63)
            g = .5*(1.+h0+(.097+.044*sin(a.u*3.43))*ph)
            width = .047+(.022 if h0>0 else .008)*np.sin(np.clip(ph,0.,1.)*np.pi)
            q = (w-g)/width
            cut = sail*span*ramp(-d/_ROOT2, .001, .098)
            parts.append((0x82b2dc, cut*.173*np.exp(-((q-.434)/.54)**2)))
            parts.append((0xfefdf3, cut*.646*np.exp(-((q+.48)/.552)**2)))
    _glaze(v, points, idx, parts)


def install():
    base = cloth.Sheet.shape
    if getattr(base, '_noon49_bias', False):
        return
    crease0, wind0 = linen.crease, linen.wind

    @wraps(base)
    def shape(a, f, k, face):
        xyz = base(a, f, k, face)
        n = (a.u+SHEET)*60.
        if _FIRST < n < _FLAT and face in (0, 1, 2, 4):
            _curl(a, n, f, k, face, xyz)
        return xyz

    @wraps(crease0)
    def crease(v, p, k):
        result = crease0(v, p, k)
        if p.face in (2, 4):
            _light(v, p)
        return result

    @wraps(wind0)
    def wind(v, p):
        result = wind0(v, p)
        if p.face == 3:
            _light(v, p)
        return result

    shape._noon49_bias = True
    cloth.Sheet.shape = shape
    linen.crease, linen.wind = crease, wind
