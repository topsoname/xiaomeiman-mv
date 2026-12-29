"""A little company on the day pier. Append after shore27_port on both PortGlass reels.

The left ear already swivels at 3389. Let the head and then chest follow it
toward her, ease the weight back as the tail reaches her palm, and leave the
finger contact, her smile, her shoulders, the cat's hips and the seat alone.
Cel coordinates refer to the native 1024-wide character plate, not screen pixels.
"""
from contextlib import contextmanager
from functools import lru_cache,wraps
from math import radians,cos,sin
import skia as sk
import motion,waterside as coast,wharf,purring as cat
from motion import _ease
from paper import Paper,sampler,S
from dayframe26 import shade
from noon20_glance import glance

HEEL=(778.,850.)
NECK=(769.,716.)
DAY=55.034
LO=3399.
HI=3519.

@lru_cache(16)
def stance(u):
    frame=(u+DAY)*60.
    incline=S(frame,LO,3434.)*(1.-S(frame,3453.,3505.))
    weight=S(frame,3406.,3446.)*(1.-S(frame,3461.,HI))
    shoulder,h=-6.1*weight,1.7*weight
    a,dy=-6.9*incline,1.1*incline
    c,s=cos(radians(shoulder)),sin(radians(shoulder))
    px,py=NECK[0]-HEEL[0],NECK[1]-HEEL[1]
    return (shoulder,0.,h),(shoulder+a,(c-1.)*px-s*py,(c-1.)*py+s*px+dy+h)

def articulate(field,pivot,move,weight):
    # Inverse rigid transport. The two frames share the nape of the neck.
    x=(field.x-pivot[0])*weight
    y=(field.y-pivot[1])*weight
    @lru_cache(maxsize=1)
    def inv(u):
        a,dx,dy=move(u)
        c,s=cos(radians(a)),sin(radians(a))
        return s,1.-c,c*dx+s*dy,c*dy-s*dx
    field.pose(lambda u:inv(u)[0],-y,x)
    field.pose(lambda u:inv(u)[1],x,y)
    field.pose(lambda u:inv(u)[2],weight,0.)
    field.pose(lambda u:inv(u)[3],0.,weight)

@lru_cache(maxsize=1)
def player():
    def rig(r):
        coast.lace(r,coast.PIER)
        assert r.fields[0].keyed[1] is coast.look
        r.fields[0].keyed[1]=glance
        f=r.patch((638,533,929,864),2)
        w=_ease(641.,650.,f.x)*_ease(850.,760.,f.y)
        h=_ease(714.,680.,f.y)
        articulate(f,HEEL,lambda u:stance(u)[0],w*(1.-h))
        articulate(f,NECK,lambda u:stance(u)[1],w*h)
    return motion._Rig('together',bind=rig)

@contextmanager
def turned(v,pivot,state):
    a,x,y=state
    with v.at(pivot[0]+x,pivot[1]+y,1.,a):
        v.c.translate(-pivot[0],-pivot[1])
        yield

def cut(head):
    a,x,y=head
    c,s=cos(radians(a)),sin(radians(a))
    u,v=NECK
    m=sk.Matrix.MakeAll(c,-s,x+u-u*c+v*s,s,c,y+v-u*s-v*c,0.,0.,1.)
    out=sk.Path()
    cat.old_ear().transform(m,out)
    return out

class Ear:
    def __init__(self,v,head):
        self.v=v
        self.head=head
    def __getattr__(self,k):
        return getattr(self.v,k)
    def curve(self,pts,*a,**kw):
        if pts[0][0]<660.:
            return self.v.curve(pts,*a,**kw)
        with turned(self.v,NECK,self.head):
            return self.v.curve(pts,*a,**kw)

def seat(v,u,shoulder):
    d=coast.PIER
    with v.at(1.61*coast.breathe(u),-4.11*coast.breathe(u)*d.breath):
        for j in (0,1):coast.ink(v,u,d,j)
    with turned(v,HEEL,shoulder):
        coast.tie(v,u,d)
    player().render(v.c,u,coast.bare(),1024.,1536.,sk.Paint(AntiAlias=True),sampler('best'),False)
    # Same amber occlusion on wrist and fingers as seagrass26. Only
    # the fourth stroke needs to be carried along with the red tie.
    shade(v,[(603.,840.),(626.,918.),(640.,939.,648.,946.,683.,946.),
             (666.,953.,639.,951.,634.,945.),(620.,922.,603.,844.,603.,840.),()],.281)
    shade(v,[(692.,920.),(711.,927.,718.,935.,739.,942.),
             (721.,940.,709.,929.,692.,920.),()],.477)
    shade(v,[(746.,951.),(767.,952.,787.,950.,800.,943.),
             (783.,953.,767.,955.,746.,951.),()],.31)
    with turned(v,HEEL,shoulder):
        shade(v,[(729.,733.),(748.,727.,780.,726.,806.,735.),
             (808.,737.,810.,742.,810.,743.),(794.,734.,758.,732.,729.,733.),()],.473)

def stage(v,u):
    shoulder,head=stance(u)
    pix,surface,_=wharf.plate()
    c=surface.getCanvas()
    c.clear(0)
    q=Paper(c,v.t)
    with q.at():
        for path in (wharf.edge(),cat.unhook(),cut(head)):
            q.clipshape(path,True)
        seat(q,u,shoulder)
    cat.ear(Ear(q,head),u,'day')
    cat.rump(q)
    cat.tail(q,cat.wrap(u,'day'))
    return pix,surface

def install():
    prior=wharf.pair
    if getattr(prior,'_noon51',False):return
    @wraps(prior)
    def cast(v,rim=True,scene='day',u=None):
        if (scene!='day' or not LO<v.t*60.<HI or not wharf.SIDELIGHT or not rim or
                (u is not None and abs(v.t-u-DAY)>.0001)):
            return prior(v,rim,scene,u)
        from wakeglint import details
        pix,surface=stage(v,v.t-DAY if u is None else u)
        return details(v,surface,pix,False,wharf.SIDELIGHT)
    cast._noon51=True
    wharf.pair=cast
