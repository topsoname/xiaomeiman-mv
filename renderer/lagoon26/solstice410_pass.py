"""The seventh picture opens on the smile, then both ears, then the hands.

Reuse the desk, print, lighting and performance from the exposure in
noon66_paperlight. The four sides of the hole do not share a velocity.
All quantities are in the original 1920 by 1080 design coordinates.
"""
from functools import wraps
from acting_curves import Curve
from paper import C, R, WH, S, lerp, sk, op, pm
import noon66_paperlight as light

smile, iris, stage = light.smile, light.iris, light.stage


def stroke(*values):
    return Curve(3.104, values[0], *[k for i, v in enumerate(values[1:])
                                    for k in (i + 4., v)])


# The crescent grows from the centre of her smile. The next exposures
# clear the flower on the left, then the two ears. Keep both hands outside
# the curved opening until each group of fingers reads as a whole.
left = stroke(0.,176.,287.,298.7,299.22,300.,464.,511.,576.,641.,701.,748.,780.)
right = stroke(0.,166.,202.,219.,228.,236.,250.,432.,539.,629.,701.,748.,780.)
upper = stroke(-132.,81.6,191.,425.,461.,490.,528.,571.,616.,662.,704.,752.,780.)
lower = stroke(132.,189.,277.,296.,329.,375.,449.,518.,588.,654.,704.,752.,780.)
shoulder = stroke(0.,.09,.695,1.68,1.71,1.695,1.717,1.47,.86,.18,0.,0.,0.)
# Hold the crown of the opening as the side nearest the hand travels.
# Otherwise the ellipse clips the far shoulder a second time.
xmid = stroke(0.,-5.,-36.,-47.,-48.,-48.,-53.,-39.,-23.,-7.,0.,0.,0.)
ymid = stroke(132.,43.,-2.,-54.,-56.,-58.,-55.,-39.,-20.,-6.,0.,0.,0.)
lead = Curve(3.,0.,4.,6.,5.,13.4,6.,17.,7.,31.6,8.,45.8,9.,57.4,10.,58.49,
             11.,51.62,12.,38.6,13.,24.31,14.,12.2,15.,6.1,16.,3.,17.,.81,
             18.,.2,19.,0.,20.,0.)


def window(t):
    n = t*60. - 5890.
    radius, x, y, w, h, arc, glow = light.window(t)
    q = 1. - S(n,12.,14.8)
    if q:
        a,b,u,d = left(n),right(n),upper(n),lower(n)
        x,y = lerp(x,.5*(b-a),q),lerp(y,.5*(d-u),q)
        w,h = lerp(w,.5*(a+b),q),lerp(h,.5*(u+d),q)
        arc = lerp(arc,shoulder(n),q)
    return radius+lead(n), x, y, w, h, arc, glow


def contour(n, x, y, w, h, arc):
    a, b = .55228474983 + .15*arc, .55228474983 + .055*arc
    cx,cy = lerp(x,xmid(n),.82),lerp(y,ymid(n),.82)
    l,r,u,d = x-w, x+w, y-h, y+h
    return ((cx,u), (lerp(cx,r,a),u), (r,lerp(cy,u,a)), (r,cy),
            (r,lerp(cy,d,b)), (lerp(cx,r,b),d), (cx,d),
            (lerp(cx,l,b),d), (l,lerp(cy,d,b)), (l,cy),
            (l,lerp(cy,u,a)), (lerp(cx,l,a),u), (cx,u))


def aperture(t, cx, cy, x, y, w, h, arc):
    n = t*60. - 5890.
    if n >= 14.91:
        return light.opening(cx+x,cy+y,w,h,arc)
    path = sk.Path()
    if w <= .001 or h <= .001:
        return path
    pts = contour(n,x,y,w,h,arc)
    path.moveTo(cx+pts[0][0],cy+pts[0][1])
    for i in (1,4,7,10):
        path.cubicTo(*[v for X,Y in pts[i:i+3] for v in (X+cx,Y+cy)])
    path.close()
    return path


class Rays:
    """Aim the two short rays past the lock of hair and the cat's pale ear."""
    def __init__(self,v):
        self.v = v
        self.f = 60.*v.t

    def __getattr__(self,k):
        return getattr(self.v,k)

    def at(self,x,y,scale,angle):
        if x < 800. and y > 400.:
            q = S(self.f,5892.88,5895.67)
            return self.v.at(x-33.*q,y-7.5*q,scale,angle+2.2*q)
        if 950. < x < 990.:
            q = S(self.f,5892.57,5896.42)
            return self.v.at(x+38.*q,y-34.*q,scale,angle+5.6*q)
        return self.v.at(x,y,scale,angle)


def reflect(v, x, y, r):
    # A trace of warm light crosses the blue desk before the hard edge.
    n = 60.*v.t - 5890.
    q = S(n,3.2,8.66)*(1.-S(n,16.45,19.74))
    a = .13*q
    if a < .002:
        return
    w = 257.*(.734+.266*q)
    d = r+w
    stops = [0.,r/d,*[(r+w*u)/d for u in (.155,.375,.68,.88,1.)]]
    colors = (0xffffd178,0xffffd077,0xffffc463,0xffffad60,0xfffea668,0xfff49979,0xfff9966a)
    ink = [op(c,a*k) for c,k in zip(colors,(1.,1.,.845,.515,.158,.023,0.))]
    p = sk.Paint(pm(WH))
    p.setShader(sk.GradientShader.MakeRadial((x,y),d,ink,stops))
    v.c.drawPaint(p)


def expose(v):
    front = .134
    t = v.t
    a, M, center = iris.cloud(t)
    x,y = center
    radius,dx,dy,w,h,arc,lit = window(t)
    hole = aperture(t,x,y,dx,dy,w,h,arc)
    iris.start(v,t,False)
    reflect(v,x,y,radius)
    with v.at():
        v.disc(x,y,radius)
        smile.daylight(v,t)
        stage.fans(v)
        stage.sparkle(v)
        # Keep the existing two passes of transmitted light.
        if lit > .0001:
            with v.at():
                v.c.clipPath(hole,sk.ClipOp.kIntersect,True)
                v.all(R,.052*lit)
            with v.at():
                v.c.clipPath(hole,sk.ClipOp.kDifference,True)
                v.all(C,(.32-front)*lit/(1.-front*lit))
    beads = 60.*t < 5899.26 and getattr(iris.sun_ink,'_conch28',False)
    iris.sun_ink(Rays(v) if beads else v,a,M,center)
    r = lerp(iris.SEAL(t),488.+58.*stage.radiance(t),S(t,98.327,98.472))
    smile.solar(v,t,x,y,r)
    # Continue the paper across red behind the right-hand lock of hair.
    if lit > .0001:
        with v.at():
            v.disc(x,y,radius)
            v.c.clipPath(hole,sk.ClipOp.kDifference,True)
            v.all(C,front*lit)
    with v.at():
        v.c.clipPath(hole,sk.ClipOp.kIntersect,True)
        if t < 98.27:
            v.all(C,S(t,98.209,98.221)*S(t,98.269,98.239)*S(t*60.,5893.31,5894.28))
        with smile.wash(v,S(t,98.214,98.244)):
            stage.girl(v)
    with v.at():
        v.disc(x,y,radius)
        stage.printwords(v)

def install():
    old = iris.through
    if getattr(old,'_solstice410',False):
        return

    @wraps(old)
    def reveal(v):
        if 5892.15 < 60.*v.t < 5909.8:
            return expose(v)
        return old(v)

    reveal._solstice410 = True
    iris.through = reveal
