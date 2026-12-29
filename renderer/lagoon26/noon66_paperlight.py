"""Seventh print — take Z, light paper. Keep the girl, kitten and four rays on their old marks.
The yellow front of the aperture hides the hands as the cat's ears come into view.
Append after the existing CozyBrush01/02 takes. The exposure schedule is unchanged.
"""
from math import hypot
from acting_curves import Curve
from paper import C, R, S, lerp, sk
import rp_smile as smile

iris = smile.iris
stage = smile.dazzle

# Relative exposure at 60 fps, in the original 1920 x 1080 drawing coordinates.
# The outer sun is still round. Its outward speed eases a little while the slit
# opens up to the ears. Then the left hand precedes the right by one exposure.
flow = Curve(3.,0.,4.,-1.,5.,-4.,6.,-10.,7.,-25.,8.,-31.,9.,-29.,
             10.,-18.,11.,-8.,12.,-6.,13.,-4.,14.,-1.,15.,0.)
upper = Curve(2.,-32.,3.,-13.,4.,69.,5.,198.,6.,338.,7.,449.,8.,490.,9.,522.,
              10.,564.,11.,613.,12.,662.,13.,704.,14.,752.,15.,780.,16.,818.)
lower = Curve(2.,35.,3.,117.,4.,187.,5.,233.,6.,306.,7.,396.,8.,463.,9.,514.,
              10.,560.,11.,613.,12.,662.,13.,704.,14.,752.,15.,780.,16.,818.)
left_arc = Curve(2.,12.,3.,35.,4.,113.,5.,191.,6.,254.,7.,306.,8.,390.,9.,452.,
                 10.,521.,11.,588.,12.,646.,13.,701.,14.,748.,15.,780.,16.,818.)
right_arc = Curve(2.,24.,3.,69.,4.,144.,5.,183.,6.,207.,7.,224.,8.,251.,9.,382.,
                  10.,489.,11.,575.,12.,646.,13.,701.,14.,748.,15.,780.,16.,818.)

def window(t):
    n = 60.*t - 5890.
    roll = iris.WARM(t)
    g = 1.-S(t,98.213,98.316)
    dx, dy = 17.*g, 53.*g + .381*iris.LOWER(t)
    base = min(smile.OPEN(t), roll-hypot(dy,dx)-12.)
    q = S(n,4.115,5.165)*(1.-S(n,12.,14.83))
    u, d, a, b = upper(n), lower(n), left_arc(n), right_arc(n)
    radius = roll + flow(n)*S(n,4.115,4.97)*(1.-S(n,14.,14.91))
    x, y = lerp(dx,(b-a)*.5,q), lerp(dy,(d-u)*.5,q)
    w, h = lerp(base,(a+b)*.5,q), lerp(base,(u+d)*.5,q)
    arc = S(n,4.15,6.8)*(1.-S(n,7.44,11.71))
    light = S(n,5.19,7.54)*(1.-S(n,9.46,13.46))
    return radius,x,y,w,h,arc,light

def opening(x,y,w,h,arc):
    p = sk.Path()
    if w == h and arc == 0.:
        p.addCircle(x,y,w)
        return p
    # The upper arc is slightly fuller so the dark ear clears the rim early.
    k = .55228474983
    a, b = k + .15*arc, k + .055*arc
    p.moveTo(x,y-h)
    p.cubicTo(x+w*a,y-h,x+w,y-h*a,x+w,y)
    p.cubicTo(x+w,y+h*b,x+w*b,y+h,x,y+h)
    p.cubicTo(x-w*b,y+h,x-w,y+h*b,x-w,y)
    p.cubicTo(x-w,y-h*a,x-w*a,y-h,x,y-h)
    p.close()
    return p

def expose(v):
    front = .134
    t = v.t
    a, M, center = iris.cloud(t)
    x,y = center
    radius,dx,dy,w,h,arc,light = window(t)
    hole = opening(x+dx,y+dy,w,h,arc)
    iris.start(v,t,False)
    with v.at():
        v.disc(x,y,radius)
        smile.daylight(v,t)
        stage.fans(v)
        stage.sparkle(v)
        # The same cut edge hides the hands and catches the sunlight.
        # Split the illumination around the ink pass, so the existing disc
        # shows faintly through the front paper and stays red in the opening.
        if light > .0001:
            with v.at():
                v.c.clipPath(hole,sk.ClipOp.kIntersect,True)
                v.all(R,.052*light)
            with v.at():
                v.c.clipPath(hole,sk.ClipOp.kDifference,True)
                v.all(C,(.32-front)*light/(1.-front*light))
    iris.sun_ink(v,a,M,center)
    r = lerp(iris.SEAL(t),488.+58.*stage.radiance(t),S(t,98.327,98.472))
    smile.solar(v,t,x,y,r)
    # Continue the paper across red behind the right-hand lock of hair.
    if light > .0001:
        with v.at():
            v.disc(x,y,radius)
            v.c.clipPath(hole,sk.ClipOp.kDifference,True)
            v.all(C,front*light)
    with v.at():
        v.c.clipPath(hole,sk.ClipOp.kIntersect,True)
        if t < 98.27:
            v.all(C,S(t,98.209,98.221)*S(t,98.269,98.239))
        with smile.wash(v,S(t,98.214,98.244)):
            stage.girl(v)
    with v.at():
        v.disc(x,y,radius)
        stage.printwords(v)

def install():
    old = iris.through
    if getattr(old, '_noon66_paperlight', False):
        return
    def take(v):
        if 5894.115 < 60.*v.t < 5904.91:
            return expose(v)
        return old(v)
    take._noon66_paperlight = True
    iris.through = take
