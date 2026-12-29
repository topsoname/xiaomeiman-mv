"""Last sunlight on the folded paper, then a lamp in the passing wake.
Append after Canvas71_06, Canvas71_07, LightSail10 and HighTide01. All
painter coordinates remain on their original ship or water-plane layers.
"""
from math import sin, cos, sqrt, tau
import numpy as np

from paper import S, sk, polygon, mix
from relay import tint, pool
import foreshore, skiff, canvasail, brine, oa_skiff, oa_linen


def _ramp(v, points, x, y, ink):
    path = polygon(points)
    path.close()
    brush = sk.Paint(AntiAlias=True)
    brush.setShader(sk.GradientShader.MakeLinear(
        [tuple(x), tuple(y)], [tint(c, a) for _, c, a in ink],
        [float(q) for q, _, _ in ink]))
    v.c.drawPath(path, brush)


class _Light:
    def __init__(self, p):
        f = p.t * 60.
        self.time = p.u
        self.frame = f
        self.h = p.h
        self.sea = p.waterline
        self.scale = z = p.scale
        self.zero = np.array([p.px - z*p.h.x, p.waterline - z*p.h.horizon])
        # Camera and lanterns are in screen space; the cat is never shaded.
        a = S(f, 9612., 9638.) * (1. - S(f, 9721., 9749.))
        self.a = a
        self.day = d = p.day
        self.rx = (1. - d)*1394. + d*p.right.center.real
        self.lx = p.left.center.real
        self.halo = float(p.right.light.a*p.right.width)
        self.ry = 390. + d*(p.right.center.imag - 390.)
        self.glow = 1. - .108*d + .14*p.right.gain
        self.lead = S(f, 9664., 9731.)
        turn = S(f, 9681., 9701.)*(1. - S(f, 9703., 9733.))
        sun = a*(1. - S(abs(self.rx - p.px), 171., 416.))
        self.warm = sun*(1. - .16*d) + (.241+.154*p.right.gain)*a*turn

    def screen(self, xy):
        return self.zero + self.scale * xy

    def bow(self, v):
        h = self.h
        a = self.a
        A, low, F, high, B = h.project([h.left, h.lo, h.F, h.hi, h.right])
        # Outside crease takes the light from the right. Its return
        # towards the prow stays blue even as the sun clears the stern.
        t = self.warm
        _ramp(v, [A, low, high, F], A, high, [
            (0., 0xff9ccaff, .27*a), (.42, 0xff6293e5, .245*a),
            (.71, 0xff638bd3, .193*a), (1., 0xffffdea2, .57*t)])
        # The paper facets are independently oriented; do not glaze the paw.
        _ramp(v, [F, high, B], F, B, [
            (0., 0xffeead7f, .13*t), (.37, 0xffffbd72, .37*t),
            (.69, 0xffffad5e, .566*t), (1., 0xffffeb9c, .89*t)])
        _ramp(v, [F, high, .66*F + .34*B], F, high, [
            (0., 0xfffbbe84, .14*t), (.73, 0xffed9d73, .21*t),
            (1., 0xffe7825b, .38*t)])
        # A sliver of colder reflected sky under the fold nearest the bow.
        _ramp(v, [A, F, .68*F + .32*high, .795*A + .205*low], A, F, [
            (0., 0xffeef9ff, .68*a), (.33, 0xffd4edff, .49*a),
            (1., 0xffb0dbff, 0.)])

    def linen(self, v, patch):
        # Light transmitted through the moving linen, before original ink.
        a = patch.a
        f, k, ids = oa_linen.warp(canvasail.SIDE, 1., 36, 16)
        xyz = a.shape(f, k, 3) - [canvasail.W, .5*canvasail.H, 0.]
        xyz[..., 1] -= a.pitch*xyz[..., 2]
        pts = a.pivot + a.scale*(xyz @ a.view.T)
        n = np.cross(np.gradient(pts, axis=0), np.gradient(pts, axis=1))
        n /= np.maximum(1.e-7, np.linalg.norm(n, axis=2, keepdims=True))
        # Integrate four quadrants of the disc as it unfolds into a shade.
        light = 0.
        for dx in (-.51*self.halo, .51*self.halo):
            for dy in (-91., 91.):
                origin = np.array([self.rx+dx-self.zero[0],
                                   self.ry+dy-self.zero[1], 420.])
                ray = origin - self.scale*pts
                d2 = (ray*ray).sum(axis=-1)
                c = np.abs((ray*n).sum(axis=-1)/np.sqrt(d2))
                light += (.21+.79*c)*9.2e4/(d2 + self.halo**2)
        q = (1.-f)/(1.-canvasail.SIDE)
        level = .5*(1.+k)
        loose = np.exp(-((q-.906)/.451)**2 - ((level-.741)/.593)**2)
        crease = .288 + .716*np.exp(-((q-.168-.151*self.lead)/.345)**2)
        warmth = self.warm*light*crease*self.glow*.75
        cool = self.a*loose*(.197+.148*self.lead)
        strength = np.minimum(.731, warmth+cool)
        tintmix = np.clip(warmth/np.maximum(warmth+cool, .001), .0, 1.)
        colors = (np.rint(strength * 255.).astype(np.uint32) << 24)
        for shift, cold, hot in ((16, 115, 255), (8, 177, 190), (0, 247, 79)):
            colors |= np.rint(cold + (hot-cold)*tintmix).astype(np.uint32) << shift
        oa_linen.shade(v, pts[..., :2], colors, ids)

    def sky_return(self, v):
        with v.at():
            v.clip(85., self.sea+.81, 1800., 322.)
            # Dawn reflection already breaks into facets. Catch its broader
            # shoulder until the existing paper-lantern return takes over.
            x = self.rx - 38.
            pool(v, x, self.sea+54., 318., 214., 0xffffc779,
                 self.a*(.291-.219*self.day))
            pool(v, self.lx+139., self.sea+14., 329., 137.,
                 0xffadd9ff, self.a*.146*self.lead)



    def trail(self, v, p, xb):
        yb = np.interp(xb, *p.T)
        a, u = self.a, self.time
        z = self.scale*self.h.z
        reach = 183. + 180.*S(self.frame, 9629., 9696.)
        depth = self.sea + 151.*z
        pool(v, xb+reach*.263, yb+.9, reach*.51, 29.+31.*z,
             0xff192d5e, .44*a)
        # A moving paper boat crosses a slower field of facets. They
        # brighten as they enter the wake, then settle back into the sea.
        # The two edges are implied by separate broken families of crests.
        r = np.linspace(-1., 1., 31)
        for j in range(29):
            seed = 3.811*j
            theta = tau*(j*.5031+.043*sin(seed))
            sx = 874.+31.13*j+8.1*sin(seed)-63.*(u-3.56)+6.14*cos(seed+2.8*u)
            dx = sx-xb
            if not 0.<dx<reach:
                continue
            q = dx/reach
            crest = tau*(sx+91.*u)/1570.
            ph = 3.17*u + 5.426*j + .88*sin(crest)
            side = (.917 if j%2 else -.691) + .252*sin(seed) + .091*cos(ph)
            if j%5 == 0:
                side *= .322
            age = 1.-np.exp(-dx/86.)
            swell = 2.98*sin(3.73*u-.0221*dx+.8*side) + 3.33*sin(crest)
            spread = dx*(.077 - .011*sin(3.43*u-.028*dx))
            sy = yb + age*(depth-yb+swell) + side*(2.3+spread)
            touch = S(dx, 0., 38.)*(1. - S(q, .621, 1.))
            # Ideal reflected light is vertically below the lamp. Only
            # faces with a favourable slope spread onto the nearby track.
            light = np.exp(-((sx-self.rx+27.)/(128.+27.*self.day))**2)
            light *= .83+.17*cos(theta+.23*ph)
            glint = .50+.495*cos(ph)
            warm = mix(0xffffe2a3, 0xffffc765, self.day)
            color = mix(0xffb4deff if j%3 else 0xffecf9ff, warm, light)
            power = (.36+.538*glint)*(.801+.317*light)
            half = (24.1+16.1*glint+7.*sin(2.36*j))*(.71+.37*touch)
            thick = (5.52+1.09*sin(2.61*j)+.972*side)*(.69+.541*glint)
            xx = sx+half*r
            yy = sy+half*r*side*.064*(1.-q)+.87*np.sin(tau*.48*r+ph)
            width = (1.-r*r)**1.71*(1.+.53*cos(ph*.7)*r)*thick
            sliver = np.r_[np.c_[xx, yy-width*.51], np.c_[xx[::-1], (yy+width*.49)[::-1]]]
            v.poly(sliver, color, a=a*power*touch)

    def return_light(self, v, p, xa, xb):
        X, Y = p.T
        u = self.time
        a = self.a
        w = xb-xa
        x = .5*(xa+xb)
        y = np.interp(x, X, Y)
        # Use the moving cut of the hull as a signed waterline.
        # Reflection under the leading sheet is broken by the same swells.
        h = self.h
        z = self.scale*h.z
        center = self.screen(np.array([h.pole.real, h.pole.imag]))
        axis = center[0] - 11.*z
        pool(v, x, y+4., w*.83, 93.*z+17., 0xff182a5c, .692*a)
        pool(v, axis-63.*z, y+52., .59*w, 89.*z+51., 0xff8abbee, .235*a)
        # The reflected luff is taken from the projected sheet, sampled
        # in strips. The staysail peeks through on the other side of
        # the pole. Compression into the wave train replaces a flat mirror.
        sheet = canvasail.Sheet(h.u, h.boat)
        d = np.linspace(.0, .91, 10)
        level = 1.-d
        k = 2.*level-1.
        f = 1.-(1.-canvasail.SIDE)*level
        loose = self.screen(sheet.map(f, k))
        spar = self.screen(sheet.map(np.ones_like(f), k))
        tilt = spar-loose
        r = np.linspace(-1., 1., 29)
        fade = S(self.frame, 9621., 9657.)
        for j in range(len(k)):
            phase = 3.05*u+j*7.91
            glint = .5+.5*cos(phase)
            weight = 1.-d[j]
            sample = .52+.193*sin(.673*phase)
            tip = loose[j] + sample*tilt[j]
            right = j in (0, 3, 6)
            if right:
                angle = h.sail(complex(31.+119.*weight,-106.-329.*d[j]))
                tip = self.screen(np.array([angle.real, angle.imag]))
            cx = tip[0] + 12.*sin(phase)
            cy = y + (y-tip[1])*.513 + 3.2*cos(.639*phase)
            half = (13.+.433*abs(tilt[j, 0]))*(.613+.56*glint)
            if right:
                half *= .693
            xx = cx + half*r
            yy = cy + 1.13*np.sin(tau*.611*r+.6*phase)
            width = (1.-r*r)**1.23*(.55-.179*r)*(3.83+2.611*glint)
            sliver = np.r_[np.c_[xx, yy-width], np.c_[xx[::-1], (yy+width)[::-1]]]
            if right:
                color = mix(0xffbcdbf3, 0xffffce8a, .57+.43*self.warm)
            else:
                color = mix(0xffaad5fb, 0xffffe7ae, .79*self.warm)
            v.poly(sliver, color, a=a*fade*(.225+.388*glint)*sqrt(weight))
        # A broken, thickening curl attaches the cut side to its reflection.
        for side, at in ((-1., xa), (1., xb)):
            wave = .5+.5*sin(4.0317*(u-1.233)+side*.886+.38)
            r = np.linspace(-1., 1., 37)
            xx = at + side*(22.+33.*z)*r - side*7.
            yy = np.interp(xx, X, Y)
            yy += (1.84+.62*np.sin(2.1*r+3.44*u))
            crest = (1.-r*r)**1.4 * (4.31+3.41*wave)
            shape = np.r_[np.c_[xx, yy-.37*crest], np.c_[xx[::-1], (yy+.63*crest)[::-1]]]
            tone = mix(0xffd1edff, 0xffffdd94, self.warm if side>0. else 0.)
            v.poly(shape, tone, a=a*(.56+.31*wave))

    def water(self, v):
        h = self.h
        surf, x0, x1 = oa_skiff.crossline(h)
        p = self.screen(surf)
        xa, xb = self.zero[0]+self.scale*np.array([x0, x1])
        # Below the actual hull, use the same water cut as the vessel.
        # Beyond either intersection follow the raised underside of the
        # paper up to the tips. No reflected light can stain the prow.
        edge = p[(p[:, 0] > xa) & (p[:, 0] < xb)]
        ya, yb = np.interp([xa, xb], *p.T)
        bow, stern = self.screen(h.project([h.left, h.right]))
        horizon = self.sea+1.
        # Keep the projected slope even if a point rises above the
        # horizon. Clamp the entire water pass, never the end of a slope.
        cut = polygon([(0., horizon), (bow[0], horizon), bow,
                       (xa, ya), *edge, (xb, yb), stern, (stern[0], horizon),
                       (1980., horizon), (1980., 1130.), (0., 1130.)])
        with v.at(-self.zero[0]/self.scale, -self.zero[1]/self.scale, 1./self.scale):
            v.clip(0., horizon, 1980., 365.)
            v.clipshape(cut)
            self.trail(v, p, xb)
            self.return_light(v, p, xa, xb)


def install():
    if getattr(foreshore, '_ember296', False):
        return
    prior = foreshore.Strand.boat
    oldbow = skiff.Skiff.outside
    cloth = canvasail.selvage
    oldwater = brine.mirrored

    def voyage(p, v):
        if not 9612. < p.t*60. < 9749.:
            return prior(p, v)
        light = v._ember296 = _Light(p)
        try:
            light.sky_return(v)
            return prior(p, v)
        finally:
            del v._ember296

    def wet(v, h, front):
        lamp = getattr(v, '_ember296', None)
        if lamp is not None and lamp.h is h:
            lamp.water(v)
        return oldwater(v, h, front)

    def fold(h, v):
        oldbow(h, v)
        lamp = getattr(v, '_ember296', None)
        if lamp is not None and lamp.h is h:
            lamp.bow(v)

    def sail(v, patch, how=1):
        lamp = getattr(v, '_ember296', None)
        if lamp is not None and patch.face == 3:
            lamp.linen(v, patch)
        return cloth(v, patch, how)

    foreshore.Strand.boat = voyage
    skiff.Skiff.outside = fold
    canvasail.selvage = sail
    brine.mirrored = wet
    foreshore._ember296 = True
