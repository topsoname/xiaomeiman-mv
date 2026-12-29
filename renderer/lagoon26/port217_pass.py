"""Paper boat, homeward ferry.  Append after Tandem01, Breakbeam01
and ScarletSwell01/02 on [9750,9825). Native shutter samples only.
"""
from contextlib import contextmanager
from copy import copy
from functools import wraps
from math import sin,cos
import numpy as np
from paper import S,lerp,res,sk,N,R,P
from indicate import xy,turn
import crossing35 as match
import seamoon35 as light
import homewater as port
import foreshore as shore
import canvasail as cloth
import deckhand
import voyage
import lampboat

FIRST=9753.60
BOARD=port.BEGIN*60.
LAST=9823.40
WAKE=9786.75
FOLD=9785.44

def _lower(h,n):
    # Keep the smile and stance. The forepaws curl over the far side of
    # the gunwale before the head follows them. Use its moving tangent as
    # the normal of the holdout, including on a tilted wave.
    rise=S(n,FIRST,FIRST+6.8)*(1.-S(n,FIRST+6.8,9766.4))
    reach=S(n,FIRST+3.,9767.8)
    lower=S(n,9765.8,9784.15)
    tuck=S(n,9761.9,9770.15)
    bow=S(n,FIRST+3.6,9769.)
    def paper(v):
        h.inside(v)
        h.mast(v)
        h.ferrule(v)
        rail,end=deckhand.railing(h)
        axis=(end-rail)/abs(end-rail)
        ang=deckhand.turn(axis)
        sink=(228.*lower+32.*reach-19.*rise)*h.z
        step=axis*(-h.z*(31.*reach+28.*lower)+1j*sink)
        center=deckhand.position(h)[0]
        @contextmanager
        def behind():
            with v.at(*xy(rail),h.z,ang):
                v.clip(-580.,-710.,1400.,708.)
                v.c.rotate(-ang)
                v.c.scale(1./h.z,1./h.z)
                v.c.translate(-rail.real+step.real,-rail.imag+step.imag)
                v.c.translate(*xy(center))
                v.c.rotate(-12.6*bow+3.*rise)
                v.c.translate(*xy(-center))
                yield
        if lower<.999:
            if n<=9769.6:
                with v.at():
                    v.c.translate(*xy(step))
                    deckhand.seat(v,h)
            else:
                with behind():deckhand.seat(v,h)
        if .42<=tuck<.999:
            with v.at():
                v.c.translate(*xy(axis*1j*h.z*lerp(-42.,47.,S(tuck,.42,.97))))
                deckhand.paws(v,h)
        h.outside(v)
        if tuck<.42:
            with v.at():
                v.c.translate(*xy(axis*1j*h.z*(-42.*S(tuck,0.,.42))))
                deckhand.paws(v,h)
        if lower<.999:
            with behind():deckhand.under(v,h)
    h.print=paper

def _pennant(row,n,k,z,tilt):
    # Project the steamship's own two wind curves back to the paper spar.
    # The ends of the fork must coincide before the wipe reaches the flag.
    amount=S(n,9781.9,9787.84)
    if amount==0.:return row
    u=n/60.-163.01+.702
    t=192.291+u
    roll=2.48*cos(4.72*u+.163)-.814*sin(1.782*u)
    cam=lampboat.Board(t,21.-17.4*S(u,0.,3.4),7.21+.775*cos(3.1*u))
    pin=complex(*cam.pt(24.,-123.,0.))
    scale=-.343*_view(n,0j)[1]/(k*z*turn(tilt))
    def local(p,h):
        q=complex(*cam.pt(p[0],p[1]-h,p[2]))
        return 16.-576.j+scale*((q-pin)*turn(roll)).conjugate()
    cloth=lampboat.waveflag(t)
    samples=np.linspace(0.,1.,len(row)//2)
    arc=np.linspace(0.,1.,len(cloth))
    def edge(h):
        return np.interp(samples,arc,[local(p,h)for p in cloth])
    follow=[*edge(120.),local(cloth[13],112.),*edge(104.)[::-1]]
    return [xy(lerp(complex(*a),b,amount))for a,b in zip(row,follow)]

class _Jib:
    """The pennant ends in a polygon. Below it, lower only the staysail."""
    def __init__(self,v,fold,focus):
        self.focus=focus
        self.v=v
        self.fold=fold
    def __getattr__(self,key):
        return getattr(self.v,key)
    def poly(self,row,*args,**kw):
        self.v.poly(_pennant(row,*self.focus),*args,**kw)
        self.v.c.translate(22.,-88.)
        self.v.c.scale(1.-.21*self.fold,1.-.72*self.fold)
        self.v.c.translate(-22.,88.)

def _sail(v,boat,origin,k,pole,fold,n):
    h=copy(boat)
    x,y,z,tilt,u=h.boat
    # Walk the spar into the wheelhouse as the hulls register. Keep the
    # common light pinned to the free end of that spar, even in the roll.
    mast=(pole.real-origin.real)/k-(z*turn(tilt)*(16.-576.j)).real
    h.boat=h.x+mast,y,z,tilt,u
    _lower(h,n)
    if fold>0.:
        def loops(v):
            # Slide both loops down the mast with the same projected
            # cloth hinge. The original local hem at +H/2 is y=-103.
            drop=cos(1.06*S(fold,.01,1.))
            with v.at(h.boat[0],y,z,tilt):
                for peg in (-466.,-204.):
                    row=-103.+(peg+103.)*drop
                    v.line(-27.,row,16.,row,N,4.)
                    v.line(12.,row,22.,row,R,7.)
                    v.dot(-26.,row,5.65,P)
        h.ferrule=loops
    native=h.mast
    h.mast=lambda cv:native(_Jib(cv,S(fold,.02,1.),(n,k,z,tilt)))
    with v.at(*xy(origin),k):
        v.c.translate(-h.x,-h.horizon)
        shore.brine.vessel(v,h)
        a=cloth.Sheet(h.u,h.boat)
        if fold>0.:
            # Let the wind out before lowering the clew, so that the red
            # flower stays legible right up to the first row of windows.
            a.ribbon=a.ribbon.real+1j*a.ribbon.imag*(1.-S(fold,.1,1.))
            hinge=np.array([0.,.5*cloth.H,0.])
            rot=cloth.spin(0,1.06*S(fold,.01,1.))@cloth.spin(1,.19*S(fold))
            a.pivot+=a.scale*(a.view@(hinge-rot@hinge))
            a.view=a.view@rot
        cloth.paint(v,a)

def _view(n,p):
    k=2.55-1.55*S(n,9790.55,LAST)
    # Water contact stays below the true horizon by the projected depth.
    x=p.real+41.*(1.-S(n,9768.,LAST))
    return complex(x,p.imag+(k-1.)*10.04),k

def _register(q):
    n=q.t*60.
    st=q.st
    p=match.position(q)
    at,fac=_view(n,p)
    mark=at+fac*(match.lamp(q)-p)
    a=S(n,BOARD,9782.25)
    h=st.h
    x,y,z,roll,u=h.boat
    pin=complex(x-h.x,y-h.horizon)+z*turn(roll)*(16.-576.j)
    depth=h.sea(np.array([.0]))[0,1]-h.horizon
    scale=(at.imag-mark.imag)/(depth-pin.imag)
    k=lerp(st.scale,scale,a)
    ctr=complex(lerp(st.px,at.real,a),lerp(q.horizon,mark.imag-scale*pin.imag,a))
    pole=complex(lerp(st.px+st.scale*pin.real,mark.real,a),ctr.imag+k*pin.imag)
    return p,at,fac,ctr,k,pole,mark,ctr.imag+depth*k

def _take(v,p,at,k,src,u,sea):
    with v.at(*xy(at),k):
        v.c.translate(-p.real,-p.imag)
        src(v,u,sea)

def _rise(v,amount,skiff,ferry,bounds,pts):
    if amount<=.0001:return skiff()
    if amount>=.9999:return ferry()
    with v.at():
        v.clip(*bounds)
        # One complementary exposure travelling up from the waterline.
        # The old pennant remains solid until the new cabin is in place.
        field=sk.GradientShader.MakeLinear(pts,[0xffffffff,0x00ffffff])
        v.c.saveLayer(None,None)
        skiff()
        v.c.drawPaint(sk.Paint(Shader=field,BlendMode=sk.BlendMode.kDstOut))
        v.c.saveLayer(None,sk.Paint(BlendMode=sk.BlendMode.kPlus))
        ferry()
        v.c.drawPaint(sk.Paint(Shader=field,BlendMode=sk.BlendMode.kDstIn))
        v.end()
        v.end()

def _cross(q,v,src):
    n=60.*q.t
    p,at,fac,ctr,k,pole,mark,contact=_register(q)
    u=res(n,FOLD-10.2,FOLD+10.2)
    amount=.58*u+.42*S(u)
    def skiff():_sail(v,q.st.h,ctr,k,pole,S(n,FOLD-11.,FOLD+1.8),n)
    def ferry():_take(v,p,at,fac,src,q.enter,q.horizon)
    d=fac*6.87
    y=lerp(at.imag+40.*fac,mark.imag-29.*fac,amount)
    x=mark.real
    pts=[(x+.091*d,y+d),(x-.091*d,y-d)]
    _rise(v,amount,skiff,ferry,(373.,q.horizon-199.,817.,362.),pts)

    # The original crest and star use the same new waterline. Keep the
    # transient centred at 163.1125, with a quieter core over the stripe.
    b=res(n,WAKE-.48*35.72,WAKE+.52*35.72)
    sw=S(b,.018,.48)*(1.-S(b,.494,.998))*(1.-S(n,9797.,9800.35))
    look=match.choice.with_(center=WAKE,water=.75,shine=.765,spot=.235,
            crown=.87,raylength=.28,travel=.9)
    pos=at.real+look.travel*(S(b)-.5)*185.*fac
    water=complex(pos,lerp(contact,at.imag,amount)+1.)
    if sw>0.:light.sweep(v,q,look,water,sw)
    point=pole*(1.-amount)+mark*amount
    g=S(n,FOLD-7.,FOLD-.16)*(1.-S(n,FOLD+.249,FOLD+7.4))
    if g>0.:light.pull(v,complex(at.real,contact)*.616+point*.384,g,look)
    f=S(n,FOLD-11.,FOLD+2.2)*(1.-S(n,FOLD+2.7,FOLD+13.2))
    light.star(v,point,f,b,look)

def install():
    if getattr(port,'_port217',False):return
    boat,crest,ship=shore.Strand.boat,port.Passage.crest,voyage.ferry_moon

    @wraps(boat)
    def prepare(st,v):
        n=st.t*60.
        if not FIRST<n<BOARD:return boat(st,v)
        fresh=copy(st)
        fresh.h=copy(st.h)
        _lower(fresh.h,n)
        return boat(fresh,v)

    @wraps(crest)
    def passage(q,v):
        if not (port.BEGIN<=q.t<port.ENDMOVE and isinstance(match.choice,light.Merge)):
            return crest(q,v)
        return _cross(q,v,ship)

    @wraps(ship)
    def approach(v,u,h):
        n=v.t*60.
        if not (port.ENDMOVE<=v.t and n<LAST):
            return ship(v,u,h)
        p=complex(785.-50.*u,h+10.-3.*sin(2.95*u))
        at,k=_view(n,p)
        return _take(v,p,at,k,ship,u,h)

    shore.Strand.boat=prepare
    port.Passage.crest=passage
    voyage.ferry_moon=approach
    port._port217=True
