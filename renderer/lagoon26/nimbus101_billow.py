"""A soft first contact, before the rain and the cloud of spun sugar.

Append this to the RainWink02 stack. The catch is still on the existing
near ear and all poses, camera, annotated beats and drops are untouched.
The tiny counterfold leaves room beside the two marks in the original ink.
"""
from functools import wraps

from paper import S,shape
from indicate import turn
from wx_storm import pool
from harbour import PINNA
import wx_rain,wx_storm
import weather as sky
import drizzlemate as cat
import thunderhead as storm

BEGIN,END=1991.31,2007.35

def pulse(n,a,b,c,d):
    return S(n,a,b)*(1.-S(n,c,d))

def seat(t):
    n=t*60.
    x0,y0=cat.ears(t)[0]
    x,y,width,bearing,_=sky.path(t)
    # Resolve in the local axes of the tumbling cloud. Once the ear leaves,
    # the fold travels with the cloud and no longer points back at the cat.
    tip=(complex(x0-x,y0-y)/turn(bearing)).real/width
    release=S(n,1996.4,1999.5)
    carried=-119.68-1.04*(n-1996.4)
    return tip*(1.-release)+carried*release

_ARMS=((.41,.27),(.282,.41),(.278,.42),(.48,.436),(.37,.369),
       (.368,.382),(.39,.428),(.388,.462))

def segment(a,b,arm):
    x,y=a
    u,z=b
    m,d=arm
    return x+(u-x)*m,97.+y,u+(x-u)*d,97.+z,u,97.+z

def belly_arcs(n,rows):
    arcs=tuple(segment(i,j,k)for i,j,k in zip(rows,rows[1:],_ARMS))
    # At rest the belly has four cubics. Fold the four extra crease
    # segments right into its own knots, so the renderer sees the same
    # line even on a nearly horizontal sub-frame at entrance and exit.
    u=S(n,BEGIN,1991.882)*(1.-S(n,2006.093,END))
    if u>=1.:return arcs
    k=u*u*(3.-2.*u)
    r=storm.CLOUD[16:28].reshape(-1,6)
    def still(idx):
        return tuple(storm.CLOUD[idx])*3
    flat=(r[0],still(18),r[1],still(21),r[2],still(24),still(24),r[3])
    return tuple(tuple(float(a)+(b-float(a))*k for a,b in zip(row,arc))
                 for row,arc in zip(flat,arcs))

def profile(t):
    n=t*60.
    tip=seat(t)
    ear=pulse(n,1991.34,1994.51,1995.34,1997.12)
    crest=1995.84
    near=pulse(n,1991.36,crest-.79,crest-.14,END-2.41)
    far=pulse(n,1991.89,crest+.43,crest+1.06,END)
    wave=S(n,1995.48,END-.36)
    drift=pulse(n,1992.16,crest+.97,crest+1.64,END-.085)
    # A tight turning edge by the ear, a wider and later one to the right.
    # Return some mass on the far side without landing on the second ear.
    left=8.45*near
    right=14.36*far
    flex=14.36*(.352*drift+.1067*far)
    seam=tip-30.28-7.21*wave
    belly=tip+54.23+30.49*wave
    rows=[(273.,0.),(212.,-.074*flex),(129.,-.723*flex),
          (tip+180.+19.*wave,-flex),(belly,right),
          (tip,1.441*ear),(seam,left),(tip-79.-7.16*wave,-.29*left),(-251.,0.)]
    top=storm.CLOUD
    return shape(tuple(top[0]),*[tuple(row)for row in top[1:16].reshape(-1,6)],
                 *belly_arcs(n,rows),tuple(top[28:].reshape(-1)),())

def lining(v,edge,t,a):
    q=pulse(t*60.,1991.52,1994.18,1995.98,1999.49)
    if q<.001:return
    x=seat(t)
    strength=.331*a*q
    with v.at():
        v.clipshape(edge)
        pool(v,x+1.,99.,79.,27.,0xffa3bce8,.263*strength)
        with v.at(.0,-(2.416+1.926*q)):
            v.clipshape(edge,True)
            pool(v,x+8.,100.,73.,27.,0xffd1d8dc,strength)

def shade(v,t):
    strength=.104*pulse(t*60.,1991.46,1993.93,1996.43,2001.87)
    if strength<.001:return
    p,b=cat.at(t)
    x,y=cat.ears(t)[0]
    s=cat.ZOOM*b.size
    origin=p+cat.ZOOM*b.center
    z=(complex(x,y)-origin)/s
    with v.at(origin.real,origin.imag,s):
        v.clipshape(b.head.ears(-1).path(PINNA))
        pool(v,z.real+5.,z.imag,106.,56.,0xff314969,strength)

def install():
    draw,paint,cast=sky.silhouette,wx_storm.dye,wx_rain.crown
    if getattr(draw,'_nimbus101',False):return

    @wraps(draw)
    def contour(t):
        if BEGIN<t*60.<END:return profile(t)
        return draw(t)

    @wraps(paint)
    def color(v,edge,t,a=1.):
        paint(v,edge,t,a)
        if BEGIN<t*60.<1999.49:lining(v,edge,t,a)

    @wraps(cast)
    def crown(v,t):
        cast(v,t)
        if BEGIN<t*60.<2001.87:shade(v,t)

    contour._nimbus101=True
    sky.silhouette=contour
    wx_storm.dye=color
    wx_rain.crown=crown
