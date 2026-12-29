"""The star clears the moon, crosses the two sight lines and settles.

The night-only plate has a single unbroken descending gesture. The tips of the
bob fall behind the neck. The kitten's original ear and tail tracks still lead
into the ring. The shot is over before the actors move back to their rest pose.
"""
from functools import lru_cache, wraps
from math import cos, sin, radians
from paper import Paper, sk, sampler, S
import motion
from motion import _ease
import purring, wharf

FIRST=9889.
LAST=9968.
GIRL=(436.,301.)
CAT=(771.,684.)

def girl(t):
    return S(t*60.,9889.,9939.)**1.28

def kitten(t):
    return S(t*60.,9910.,9943.)**1.19

def head(t):
    q=girl(t)
    return -6.65*q,-1.67*q,4.38*q

def muzzle(t):
    return -6.78*kitten(t),0.,0.

def hinge(f,pivot,move,weight,delay=0.):
    # Exact inverse rotation, including the cosine term. The manually
    # inked lip and ear use the same pivot in the forward direction.
    x=(f.x-pivot[0])*weight
    y=(f.y-pivot[1])*weight
    @lru_cache(maxsize=1)
    def state(t):
        a,l,h=move(t-delay)
        c,s=cos(radians(a)),sin(radians(a))
        return (s,1.-c,c*l+s*h,c*h-s*l)
    f.pose(lambda t:state(t)[0],-y,x)
    f.pose(lambda t:state(t)[1],x,y)
    f.pose(lambda t:state(t)[2],weight,0.)
    f.pose(lambda t:state(t)[3],0.,weight)

def rigging(r):
    motion._bind(r,'together')
    motion.perform(r,'together')
    f=r.patch((269,0,932,462),4)
    x,y=f.x,f.y
    rest=354.+37.*_ease(491.,619.,x)+30.*_ease(619.,720.,x)
    neck=_ease(rest,296.-48.*_ease(447.,555.,x),y)
    tail=_ease(490.,809.,x)
    hinge(f,GIRL,head,neck*(1.-tail))
    hinge(f,GIRL,head,neck*tail*.47,.084)
    g=r.patch((630,527,942,763),3)
    # Keep both red scarves still, including the low tip above the whiskers.
    sill=590.-37.*_ease(645.,735.,g.x)
    fur=_ease(sill,sill+17.,g.y)*_ease(704.,641.,g.y)
    hinge(g,CAT,muzzle,fur)

@lru_cache(maxsize=1)
def player():
    return motion._Rig('together',bind=rigging)

class Details:
    def __init__(self,v):
        self.v=v
    def curve(self,pts,*args,**kw):
        v=self.v
        pivot,move=(GIRL,head) if pts[0]==(357.1,250.7) else (CAT,muzzle)
        a,x,y=move(v.t)
        if not a and not x and not y:
            return v.curve(pts,*args,**kw)
        with v.at(pivot[0]+x,pivot[1]+y,1.,a):
            v.c.translate(-pivot[0],-pivot[1])
            return v.curve(pts,*args,**kw)

def cut(t):
    path=purring.old_ear()
    a,_,_=muzzle(t)
    if not a:return path
    q=sk.Path()
    path.transform(sk.Matrix.RotateDeg(a,sk.Point(*CAT)),q)
    return q

def stage(v,u):
    # Use the identical night rig, kerchief, flower and sidelight plate.
    # Only this call creates the local pose channels. No cache or binding
    # is shared with the actors on the daylight pier.
    from backpleat import sea_collars
    pix,surface,_=wharf.plate()
    c=surface.getCanvas()
    c.clear(0)
    q=Paper(c,v.t)
    with q.at():
        for exclude in (wharf.edge(),purring.unhook(),cut(v.t)):
            q.clipshape(exclude,True)
        player().render(c,v.t,sea_collars(3),1024.,1536.,
                        sk.Paint(AntiAlias=True),sampler('linear'))
    purring.ear(Details(q),u,'dusk')
    purring.rump(q)
    purring.tail(q,purring.wrap(u,'dusk'))
    return pix,surface

def install():
    original=wharf.pair
    if getattr(original,'_noon25',False):return
    @wraps(original)
    def watch(v,rim=True,scene='day',u=None):
        if (scene!='dusk' or not rim or not wharf.SIDELIGHT or u is None
                or not FIRST<60.*v.t<LAST or abs(v.t-u-163.01)>.0001):
            return original(v,rim,scene,u)
        pix,surface=stage(v,u)
        from wakeglint import details
        return details(v,surface,pix,True,wharf.SIDELIGHT)
    watch._noon25=True
    wharf.pair=watch
