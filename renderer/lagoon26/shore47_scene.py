"""The early ferry crosses a low sun's path.

Append to EastWing01 and EastWing02. All three wake strips, all 21
reflection strokes and the existing diffused light remain on the old
camera and frame clocks. No new strokes, stars or light sources.
"""
from copy import copy
from math import sin, cos
from paper import S, C, lerp, op, mix, sk, shape, polygon
import windward as harbour
import lightskipper as ship
import throughtrain as inlet

_OPEN, _END = 4.254, 6.989
_SCALE = 1.106


def _line(t):
    # Match windward.send, throughtrain.launch and lightskipper.trailing.
    # Everything is still in the same view before the aperture enlarges it.
    u = t-4.388
    sx, sy, r = harbour.loc(t)
    horizon = 470.+505.*S(t,6.722,7.754)
    bx = 1270.+96.*u+642.*S(t,6.555,7.579)
    by = horizon+147.+5.*sin(3.*u)
    end = bx-219.*_SCALE
    energy = S((horizon-sy)/r,-.37,.125)*(1.-S(end-sx,38.,104.))
    return sx, bx, by, end, energy


def _foam(before, v, u):
    if not _OPEN < v.t < 5.659:
        return before(v,u)
    sun, bx, _, _, energy = _line(v.t)
    if energy < .001:
        return before(v,u)
    # Only the aft part crossing the sun changes colour. The foam near
    # the stern stays cool. Keep the middle, foamy ridge close to white.
    left = (sun-bx)/_SCALE
    right = left+128.
    layer = copy(v)
    def crest(points, c, sw=0., a=1., close=False):
        if not close or sw or len(points)!=58 or right<=points[28][0]:
            return v.poly(points,c,sw,a,close)
        gain = .886*(1. if c!=C else .546)
        colors = [op(mix(c,0xffffc85d,energy*k*gain),a) for k in (1.,.954,.773,.316,0.)]
        ink = sk.Paint(AntiAlias=True)
        ink.setShader(sk.GradientShader.MakeLinear([(left,0.),(right,0.)],colors,[0.,.25,.531,.806,1.]))
        p = polygon(points)
        p.close()
        v.c.drawPath(p,ink)
    layer.poly = crest
    return before(layer,u)


def _wash(before, v, x, y, w, h, c, a):
    if _OPEN < v.t < 5.67 and w==227. and c==0xffffb15a:
        sun, bx, by, end, energy = _line(v.t)
        if abs(x-sun) < .01:
            # Fold a small part of the existing haze towards the wake.
            pulse = energy*(1.-S(end-sun,22.,89.))
            x += (bx-200.*_SCALE-sun)*.37*.577*pulse
            y += .577*pulse*(by-y-20.)
            h *= 1.-.319*pulse
            w *= 1.-.245*pulse
            a *= 1.+.405*pulse
            c = mix(c,0xffffc957,pulse*.689)
    return before(v,x,y,w,h,c,a)


def _facet(v, x, y, n, width, a, j, active, power):
    # Ease from the round-capped dash into a short, wind-creased taper.
    # The nearest crests pick up the change of slope in the wake first.
    active *= S(j,-1.,4.)
    if active < .0002:
        return v.bar(x,y,n,0.,C,width,a)
    u = v.t-4.388
    phase = 2.235*u + 1.671*j
    v0 = sin(phase)+.375*cos(1.764*phase+.315)
    v1 = cos(1.134*phase+2.113)+.48*sin(.769*phase)
    half = .5*(n+width)
    radius = .5*width
    ratio = radius/half
    pill = [(-1.,0.),
        (-1.,-.552,-1.+.448*ratio,-1.,-1.+ratio,-1.),
        (-.54,-1.,.54,-1.,1.-ratio,-1.),
        (1.-.448*ratio,-1.,1.,-.552,1.,0.),
        (1.,.552,1.-.448*ratio,1.,1.-ratio,1.),
        (.54,1.,-.54,1.,-1.+ratio,1.),
        (-1.+.448*ratio,1.,-1.,.552,-1.,0.),()]
    l, r = .43*.658*v1, .487*.658*v0
    active *= .838+.117*v1
    pulse = power*(.64+.36*cos(2.93*u+.896*j))
    y += width*.235*pulse*v1
    s0, s1 = .124+.187*v0, .091+.124*v1
    degree = .048+.137*v1
    ease = sin(.561*j+.481*u)
    rim = .078*v1+.094*ease
    tip = [(-1.,l*.682),
        (-.813,l*.693-.15,-.754,-.508,-.573-.138*ease,-.631+s1),
        (-.317,-1.05-rim,.091+degree,-1.017-s0,.418,-.783-s1),
        (.648,-.513+s1,.838,.613*r-.086,1.,.753*r),
        (.864,.711*r+.068,.703,.537+s0,.447,.642+s1),
        (.278,.829+rim,-.187,.869+s0,-.42+rim,.678+s0),
        (-.682,.428+s0,-.816,l*.685+.062,-1.,l*.682),()]
    wide = half*(1.+active*(.127+.079*v1))
    high = radius*(1.+active*(.043+.092*v0))
    pts = [tuple((y if i%2 else x)+(high if i%2 else wide)*lerp(b,f,active)
                for i,(b,f) in enumerate(zip(a0,b0))) for a0,b0 in zip(pill,tip)]
    base = mix(C,0xffffd278,.067*active)
    mark = shape(*pts)
    # The original renderer rasterises a line stroke and a filled shape
    # a little differently. Cross the two coverage masks at the edges
    # of this shot, on a small isolated area, without doubling the ink.
    weight = S(v.t,_OPEN,4.353)*(1.-S(v.t,6.85,_END))
    if weight < .9999:
        v.c.saveLayer(sk.Rect.MakeLTRB(x-1.4*wide-3.,y-3.*high-3.,x+1.4*wide+3.,y+3.*high+3.),None)
        v.bar(x,y,n,0.,C,width,a*(1.-weight))
        ink = sk.Paint(AntiAlias=True,Color=op(base,a*weight),BlendMode=sk.BlendMode.kPlus)
        v.c.drawPath(mark,ink)
        v.c.restore()
        return
    if power < .01:
        return v.path(mark,base,.0,a)
    tint = mix(base,0xffffc358,power*.868)
    ink = sk.Paint(AntiAlias=True)
    ink.setShader(sk.GradientShader.MakeLinear([(x,y-high),(x,y+high)],
        [op(mix(base,tint,.147),a),op(tint,a),op(tint,a)],[0.,.53,1.]))
    v.c.drawPath(mark,ink)


def _water(before, v, u, sun, h):
    if not _OPEN < v.t < _END:
        return before(v,u,sun,h)
    _, _, by, end, energy = _line(v.t)
    active = S(v.t,_OPEN,4.57)*(1.-S(v.t,6.563,_END))
    layer = copy(v)
    def mark(x,y,n,theta,c,w,a=1.):
        if theta==0. and c==C:
            # These precise stroke widths index the original reflection.
            # Do not touch the two-colour, scattered dashes behind it.
            q = 21.*(w-2.67)/5.1-.31
            j = round(q)
            if 0<=j<21 and abs(q-j)<.0001:
                band = 1.-S(abs(x-end),17.,117.)
                strength = (1.-S(abs(x-sun),34.,126.))*(1.-S(abs(y-by),27.,84.))
                strength *= .697+.303*band
                return _facet(v,x,y,n,w,a,j,active,strength*energy)
        return v.bar(x,y,n,theta,c,w,a)
    layer.bar = mark
    return before(layer,u,sun,h)


def install():
    if getattr(harbour.lights,'_shore47',False):
        return
    sea = harbour.lights
    wake = ship.trailing
    haze = inlet.pool
    def lights(v,u,x,h):
        return _water(sea,v,u,x,h)
    def trailing(v,u):
        return _foam(wake,v,u)
    def pool(v,x,y,w,h,c,a):
        return _wash(haze,v,x,y,w,h,c,a)
    lights._shore47 = True
    harbour.lights = lights
    ship.trailing = trailing
    inlet.pool = pool
