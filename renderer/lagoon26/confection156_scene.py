"""The little scallop which meets the cheek folds inwards against the
same pressure that lifts the shoulder. Re-ink the same smile with a shorter
far corner, preserving the timing, eyelash animation and one-line expression.
"""
from paper import sk,shape,S
import acting_ink as ink
import cottoncloud as cotton
from acting_curves import Curve
from contextvars import ContextVar
from functools import wraps
from typing import NamedTuple
class Choice(NamedTuple):
    lip:float
    cloud:float
    shade:float
    retreat:float
selection=Choice(.58,.53,.28,.67)
active=ContextVar('local_candy_156',default=None)
# Units in the 1254 drawing. At first there is a little tension, the
# cheek settles, the smile broadens; the last tiny release lags the stick.
scoop=Curve(2288.10,.0,2292.5,2.5,2296.,5.85,2299.,7.76,2303.,8.62,
            2309.94,10.24,2311.47,9.71,2313.,7.15,2315.67,2.44,2319.,.0)
def mould(edge,s,n):
    w=selection
    a=scoop(n)*w.cloud
    if a<.000001:return edge
    # Only the approaching lower lobe. Its two anchors, the thin inner
    # spirals and the other tufts keep the original registration.
    field=sk.Path()
    for verb,p in edge:
        if len(p)==4:
            u,v,x,y,g,h=p[1].x(),p[1].y(),p[2].x(),p[2].y(),p[3].x(),p[3].y()
            if 408.<h<415. and g<949. and p[0].y()>460.:
                u+=1.765*a
                x+=.982*a
                v+=.143*a
                y-=.091*a
            if g<930. and 471.<h<479. and p[0].y()>487.:
                # Compress the tucked seam in the same direction as the cheek.
                push=S(n,2290.,2298.9)*(1.-S(n,2307.65,2317.))
                dx=5.8*push
                u+=dx
                x+=dx*.188
                v+=.12*dx
            field.cubicTo(u,v,x,y,g,h)
        elif len(p)==2:field.lineTo(p[-1].x(),p[-1].y())
        elif verb==sk.Path.kMove_Verb:field.moveTo(p[0].x(),p[0].y())
        elif verb==sk.Path.kClose_Verb:field.close()
        else:raise RuntimeError(str(verb))
    return field
def rest(c,t,was):
    z=selection
    u=scoop(t*60.)*z.lip
    if u<.000001:return was(c,'floss',t)
    c.save()
    c.translate(-u*(1.-z.retreat*.5),-.072*u)
    c.translate(871.,469.)
    c.scale(1.-u*z.retreat/33.9,1.-u*.003)
    c.translate(-871.,-469.)
    was(c,'floss',t)
    c.restore()
def glow(v,n,original):
    opacity=selection.shade*S(n,2289.,2297.81)*(1.-S(n,2310.32,2318.61))
    if opacity<.0001:return
    t=v.t;s=cotton.SQUISH(t);angle=cotton.ANGLE(t)
    field=mould(original(s),s,n)
    cheek=shape((873.,394.),(886.,392.,898.,398.,906.,415.),
       (910.,439.,912.7,473.,907.4,498.),(906.,511.,903.,525.,897.,535.),
       (887.,520.,875.,512.,874.,475.),(865.,429.,870.,417.,873.,394.),())
    # Keep ink navy. Two solid warm cuts, the narrowest at contact.
    with v.at():
        v.clipshape(cheek)
        for dx,dy,a,col in ((-11.,2.5,.52,0xffffd0a8),(-6.,1.2,.82,0xffffb483)):
            with v.at(1013.5+dx,644.5+dy,1.,angle):
                v.c.translate(-1013.5,-644.5)
                with v.at(1064.,420.,1.-.014*s,0.,1.+.024*s):
                    v.c.translate(-1064.,-420.)
                    p=sk.Paint(Color=col,AntiAlias=True,BlendMode=sk.BlendMode.kMultiply)
                    p.setAlphaf(opacity*a)
                    v.c.drawPath(field,p)
def install():
    if getattr(cotton,'_clementine156',False):return
    before,edge,under=ink.gentle,cotton.puff,cotton.lamp
    @wraps(before)
    def smile(c,n,t):
        if n=='floss' and 2288.09<t*60.<2319.21:return rest(c,t,before)
        return before(c,n,t)
    @wraps(edge)
    def roll(s=0.):
        n=active.get()
        return edge(s) if n is None else mould(edge(s),s,n)
    @wraps(under)
    def lamp(v):
        n=v.t*60.
        if not 2288.09<n<2319.21:return under(v)
        glow(v,n,edge)
        token=active.set(n)
        try:return under(v)
        finally:active.reset(token)
    ink.gentle=smile
    cotton.puff=roll
    cotton.lamp=lamp
    cotton._clementine156=True
