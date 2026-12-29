"""First lamp on the folded prow and the far cheek of the linen.

Append after the original lantern, skiff and kitten passes. Work is
restricted to Strand.boat, between the last stitch and the wide shot.
"""
import numpy as np
from paper import S, sk, polygon, lerp
from relay import tint
import foreshore, skiff, canvasail, oa_linen


def _plane(v, points, x, y, stops):
    path = polygon(points)
    path.close()
    gradient = sk.GradientShader.MakeLinear(
        [tuple(x), tuple(y)],
        [tint(c, a) for _, c, a in stops], [s for s, _, _ in stops])
    brush = sk.Paint(AntiAlias=True)
    brush.setShader(gradient)
    v.c.drawPath(path, brush)


class _Lantern:
    def __init__(self, p):
        lamp = p.left
        self.boat = p.h
        self.scale = p.scale
        self.shift = np.array([p.px - p.scale*p.h.x, p.waterline - p.scale*p.h.horizon])
        self.at = np.array([lamp.center.real, lamp.center.imag])
        self.w = lamp.light.a * lamp.width
        self.r = lamp.light.b * lamp.height * lamp.q
        self.open = S(p.t*60., 9595.5, 9602.)
        self.rise = S(675. - lamp.center.imag, 0., 286.)

    def inside(self, v):
        h = self.boat
        A, low, F, H = map(np.asarray, (h.left, h.lo, h.F, h.H))
        x, y, other = h.project([A, F, H])
        # Normal of the visible blue triangle. The shade has finite
        # area even when the tip of the paper nears its right edge.
        normal = np.cross(low-A, F-A)
        normal = h.R @ (normal / np.linalg.norm(normal))
        dx, dy = self.at - self.shift - self.scale*x
        ray = np.array([dx, dy, -140.-740.*(1.-self.scale)])
        d2 = ray @ ray
        cos = max(0., ray @ normal / np.sqrt(d2))
        self.flux = self.open * 10.9*cos*self.w*self.r/(d2+.62*(self.w**2+self.r**2))
        # A little transmitted light inside the paper, behind the spar.
        a = .21*self.flux*S(self.scale, .321, .726)
        if a > .0005:
            _plane(v, [x, other, y], x, y, [
                (0., 0xffffc678, a), (.4, 0xffffae7a, a*.4), (1., 0xffcea1ae, 0.)])

    def outside(self, v):
        a = self.flux * S(self.scale, .321, .603)
        if a < .0005:
            return
        h = self.boat
        A, low, F, high = map(np.asarray, (h.left, h.lo, h.F, h.hi))
        x, w, y, z = h.project([A, low, F, high])
        g = .87*a
        _plane(v, [x, w, z, y], x, y, [
            (0., 0xffffe4ab, g), (.14, 0xffffe7bb, .88*g),
            (.46, 0xffffe4bb, .38*g), (.89, 0xffeed4be, 0.), (1., 0xffeed4be, 0.)])
        # The thin upper fold is the same polygon as oa_skiff.outside.
        edge = h.project([A, lerp(F, low, .111), lerp(F, high, .543), F])
        _plane(v, edge, x, y, [
            (0., 0xfffff5de, .82*a), (.32, 0xffffe6aa, .846*a),
            (.64, 0xffffecbd, .513*a), (1., 0xfffffacc, 0.)])

    def linen(self, v, patch):
        cloth = patch.a
        f, k, indices = oa_linen.warp(canvasail.SIDE, 1., 39, 20)
        sheet = cloth.shape(f, k, 3) - [canvasail.W, .5*canvasail.H, 0.]
        sheet[..., 1] -= cloth.pitch * sheet[..., 2]
        points = cloth.pivot + cloth.scale*(sheet @ cloth.view.T)
        normal = np.cross(np.gradient(points, axis=0), np.gradient(points, axis=1))
        normal /= np.maximum(1.e-8, np.linalg.norm(normal, axis=2, keepdims=True))
        # Integrate four fixed quadrants of the unfolding paper lamp
        # on the existing curved sail. No noise or new moving outline.
        origin = np.array([*(self.at-self.shift), -160.-780.*(1.-self.scale)])
        ray = origin - self.scale*points
        radiance = 0.
        for x in (-.51*self.w, .51*self.w):
            for y in (-.435*self.r, .435*self.r):
                dv = ray + [x, y, 0.]
                d2 = (dv*dv).sum(axis=-1)
                cosine = np.clip((normal*dv).sum(axis=-1)/np.sqrt(d2), 0., 1.)
                radiance += (.18+.82*cosine)/(d2+.261*(self.w**2+self.r**2))
        radiance *= self.w*self.r*.25
        # The single layer of linen catches the rising light first.
        # Keep the opaque hem, stitches and flower in their original inks.
        d = (f-canvasail.SIDE)/(1.-canvasail.SIDE)
        h = .5*(1.+k)
        hot = np.exp(-((d-.334*.785*self.rise)/.439)**2 -
                     ((h-.962+self.rise*.251)/.696)**2)
        warm = 5.624*radiance.max()*hot + 1.14*radiance*(1.-d)
        strength = np.minimum(.78, warm*self.open*S(self.scale, .314, .607))
        colors = (np.rint(strength*255.).astype(np.uint32) << 24) | 0xffcc71
        oa_linen.shade(v, points[..., :2], colors, indices)


def install():
    if getattr(foreshore, '_shore64_scene', False):
        return
    boat = foreshore.Strand.boat
    inner = skiff.Skiff.inside
    outer = skiff.Skiff.outside
    wind = oa_linen.wind

    def passage(p, v):
        if not (9595.5 < p.t*60. < 9641.):
            return boat(p, v)
        v._shore64_light = _Lantern(p)
        try:
            return boat(p, v)
        finally:
            del v._shore64_light

    def cabin(h, v):
        inner(h, v)
        lamp = getattr(v, '_shore64_light', None)
        if lamp is not None and lamp.boat is h:
            lamp.inside(v)

    def bow(h, v):
        outer(h, v)
        lamp = getattr(v, '_shore64_light', None)
        if lamp is not None and lamp.boat is h:
            lamp.outside(v)

    def sail(v, patch):
        wind(v, patch)
        lamp = getattr(v, '_shore64_light', None)
        if lamp is not None and patch.face == 3:
            lamp.linen(v, patch)

    foreshore.Strand.boat = passage
    skiff.Skiff.inside = cabin
    skiff.Skiff.outside = bow
    oa_linen.wind = sail
    foreshore._shore64_scene = True
