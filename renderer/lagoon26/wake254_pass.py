"""Exposure five crosses the paper edge and scoops up the moon's rider.

Install after the finite-reel paper/vane stages. The normal plate, eye
cue, helix, flower, type and late flight remain under their own directors.
"""
from copy import copy
from weakref import ref
from functools import wraps
from math import pi,sin,atan2,degrees,hypot
import numpy as np
import album, voyage, windflower, dawnring, rideleg, voyage_whale
from paper import S,C,U,J,P,L,N,R,WH,lerp,sc,sat
from relay import pool,ray
import sunprints26 as stock
import bluepen41 as nib

PULL=10367.3
WAKE=10398.75
CRUISE=10442.3
OPEN=10447.
FALL=10428.

def leap(n):
    # The flukes trail the leading edge of the rostrum by five frames.
    return S(n,WAKE,WAKE+10.6)*(1.-S(n,WAKE+10.6,CRUISE-2.25))

def selected(n,u):
    # Begin in the six-card helix. Square the plate to the optical axis
    # before lifting the live calf out of its 720px exposure.
    base=album.pose(4,u)
    x,y=base.point()
    z=S(n,PULL,WAKE)
    approach=S(n,PULL+1.,WAKE-8.5)
    depart=S(n,WAKE+3.6,FALL+3.)
    slide=S(n,WAKE+8.,FALL+1.)
    xp=lerp(x,724.,z)-299.25*slide+31.*leap(n)
    yp=lerp(y,953.,z)+depart*395.25
    span=lerp(340.*album.F/base.z,379.,z)*(1.-.241*depart)
    depth=340.*album.F/span
    tilt=lerp(base.pitch,0.,approach)+depart*23.
    yaw=lerp(base.yaw,0.,approach)+depart*22.
    roll=lerp(base.roll,13.,z)-32.75*depart
    return album.Slide(4,(xp-960.)*depth/album.F,(yp-540.)*depth/album.F,depth,
                       340.,yaw,tilt,roll,footprint=1.18)

# The backing from sunprints26.swimmer, re-exposed without the subject.
# This is a new procedural plate, never a change to the source negative.
def frame(v,m,a):
    if a<=0.:return
    if a<1.:v.c.saveLayerAlpha(None,round(a*255))
    with m.plane(v),v.at(0.,0.,480./804.):
        v.sq(0.,0.,804.,896.,C,5.)
        v.sq(0.,0.,804.,896.,N,5.,1.,5.)
        with v.at(-360.,-404.):
            v.clip(.0,.0,720.,720.)
            v.all(U)
            v.dot(363.,375.,277.,J)
            with v.at():
                v.disc(363.,375.,277.)
                pool(v,179.,151.,434.,573.,L,.763)
                pool(v,554.,523.,449.,261.,0xff4771d2,.761)
                v.arc(363.,375.,265.,173.,85.,L,1.92,.69)
                v.arc(363.,375.,265.,262.,9.6,L,1.92,.63)
            stock.negative.cloud(v,5.,175.,333.,C)
            stock.negative.cloud(v,729.,663.,348.,L)
            for x,y,r in ((597.,367.,14.),(691.,285.,9.),(658.,168.,18.),(189.,241.,16.),(234.,191.,8.)):
                v.dot(x,y,r,C,.91,3.3)
                v.arc(x,y,.788*r,188.,81.,C,r*.169,.873)
                v.dot(x-.53*r,y-.71*r,2.73,WH,.91)
            for x,y,r in ((348.,176.,17.),(549.,476.,12.),(231.,554.,9.)):
                ray(v,x,y,r,.837,8.)
            v.curve([(-12.,656.),(208.,562.,371.,782.,741.,601.),(735.,758.),(-14.,757.),()],C)
        v.latin('05',-330,381,33,N,'mono',.08)
        v.line(-280,381,263,381,N,2)
        v.flower(318,380,26,R,C,-11)
    if a<1.:v.end()

def animal(v,n,t):
    if n>=CRUISE:
        return windflower.sailing(v,t)
    progress=S(n,WAKE,CRUISE)
    posture=S(n,WAKE,CRUISE-5.)
    a=4*progress*(1.-progress)
    p=sat(t/3.03)
    m=selected(min(n,WAKE),t+1.6)
    xy=complex(*m.point(-7.*480./804.,-26.*480./804.))
    head=340.*album.F/m.z
    f=leap(n)
    x=lerp(xy.real,1021-97*p,progress)-a*17.25-127.*f
    y=lerp(xy.imag,709-37*sin(p*pi*1.6)-31*p,progress)-a*61.*1.4-9.*f
    scale=lerp(.514*head/804.,1.145+.133*sin(p*pi),progress)
    clock=lerp(1.393,.82*t+.06,posture)
    yaw=lerp(-13.,8-24*S(p,0,1),posture)
    pitch=lerp(3.,-7.-5.*sin(p*pi),posture)
    lift=sin(pi*sat((n-WAKE)/(CRUISE-WAKE))**.678)**2
    roll=lerp(m.roll-14.,8-13*sc(p),posture)+lift*(5.85+3.82*1.4)+7.2*f
    dist=lerp(1868.,1750.,posture)
    strength=lerp(.771,.66,posture)
    # Both the calf and the flight model use these same 178 stations.
    # Restore the adult contour in cross-section before the normal wink.
    # Keep the actual flight actor. The existing flyingbow41 cel inker
    # recognises the native rig and tapers the ventral lines on that type.
    # The two controls below live only on this draw's instance.
    model=windflower.Whale
    w=model.__new__(model)
    def sections():
        stations,rad,dx,dr,z=voyage_whale.body_arrays()
        rad=rad*(1.+.324*(1.-posture)*(1.-z*z))
        return stations,rad,dx,np.gradient(rad),z
    w.sections=sections
    model.__init__(w,v,x,y,scale,clock,yaw,pitch,roll,dist,strength=strength)
    opened=S(n,WAKE,CRUISE-9.)
    actor=ref(w)
    if v.t<=173.374:
        # The old cut enabled the adult nib only once the whale was
        # already behind the lunar mask. Carry that nib back onto paper.
        def underside():
            subject=actor()
            view=subject.v
            subject.v=nib.Study(view,subject,nib.pencils[8])
            try:model.abdomen(subject)
            finally:subject.v=view
        w.abdomen=underside
    if opened<1.:
        def eye():
            self=actor()
            xc=lerp(-257.,-251.,opened)
            xx,yy=self.skin(xc,lerp(.009,.19,opened))
            tip=self.skin(-222.,lerp(.009,.19,opened))
            h=hypot(*(tip-[xx,yy]))/(-222.-xc)
            with v.at(xx,yy,h,degrees(atan2(tip[1]-yy,tip[0]-xx))):
                v.oval(0,0,lerp(32.,22.,opened),lerp(38.,24.,opened),self.ink)
                v.dot(-3.,-lerp(5.,3.,opened),lerp(5.9,3.9,opened),self.bright)
                v.oval(3.15,4.6,7.98,5.1,0xff5f93d9,.733*opened)
                v.dot(4.2,4.32,1.83,P,.993*opened)
                for j in range(3):
                    v.line(lerp(14.+10.*j,13.+7*j,opened),lerp(24.,16.,opened),
                           lerp(8.+10.*j,9.+7*j,opened),lerp(34.,23.,opened),self.accent,lerp(5.,3.8,opened))
        w.eye=eye
    w.stroke=lerp(2.99*head/804.,w.stroke,posture)
    return w

def motes(v,q,u,p):
    for j,(xx,yy,h,z) in enumerate(voyage.noise(24,4,47)):
        x,y=q.one(354+81*xx,0,41)
        a=(h+p*1.4)%1
        x+=a*798
        y+=a*(111+272*yy)-83*sin(h*18+u+a*2)
        r=sin(pi*a)*(3+z*6)
        if j%5:v.dot(x,y,r,C)
        else:v.star(x,y,2.73*r,P,1,u*22,1.23)

def floor_slide(value,minimum,width):
    # A monotone, C1 soft maximum. No scale dip just before contact.
    d=value-minimum
    if d>=width:return value
    if d<=-width:return minimum
    return minimum+(d+width)**2/(4.*width)

def saddle(q,u,n):
    if n>=10421.9:return q
    # Match the tangent, apparent scale and vertical velocity of station
    # -19 before giving control back to the existing flight choreography.
    # The frame-local surrogate changes the mount only. The real outline
    # clips the original ankle reflection and the pleats' contact shadow.
    x,y,r,s=rideleg.place(q,u)
    a=S(n,10413.25,10421.9)
    px=floor_slide(x,768.+.71*(n-10413.),20.)
    py=lerp(538.,y,a)
    angle=lerp(13.,r,a)
    rider=copy(q)
    rider.scale=floor_slide(s,.198,.016)*1394./420.
    rider.crown=lambda _: (px,py-9.,(angle-1.-.62*sin(2.68*u-.436))/.61)
    return rider

def take(v,u,n,q):
    if n<=10405.:return
    if n<10428.:v.c.saveLayer(None,None)
    rideleg.sit(v,saddle(q,u,n),u)
    if n<10428.:
        # The rider is already in the moon. Reveal her shoes as the
        # rostrum glides below, then keep both feet on the near side.
        p=(1.69*S(u,-.122,.584)+.424*S(u,.379,.701)-.038)*S(n,10407.,10412.5)
        p+=.235*S(n,10413.,10418.)
        dawnring.ramp(v,p-.663,p,(682.,65.),(1178.,1134.))
        v.end()

def route(v,u,n):
    p=u/3.03
    if n<FALL+2.:
        card=selected(n,u+1.6)
        frame(v,card,1.-.75*.51*S(n,WAKE+10.,FALL))
    q=animal(v,n,u)
    q.draw()
    take(v,u,n,q)
    if n>10422.:
        a=S(n,10422.,10443.)
        if a<1.:v.c.saveLayerAlpha(None,round(255.*a))
        voyage.cloud(v,-390+1043*p,1199,845,voyage.PALE)
        voyage.cloud(v,1250+1399*p,1228,1046,voyage.PALE)
        if a<1.:v.end()

def install():
    if getattr(album.draw,'_wake254',False):return
    original=album.draw
    transfer=dawnring.unroll
    inner=voyage.openair

    @wraps(original)
    def draw(v,u):
        n=v.t*60.
        if not PULL<n<10448.6:
            return original(v,u)
        for q in album.cards(u):
            if q.n!=4:q.paint(v)
        if n<WAKE:
            m=selected(n,u)
            a=S(n,WAKE-7.4,WAKE-.61)
            if a<1.:m.paint(v)
            if a>0.:
                if a<1.:v.c.saveLayerAlpha(None,round(a*255))
                frame(v,m,1.)
                animal(v,n,u-1.6).draw()
                if a<1.:v.end()

    @wraps(inner)
    def sky(v,u,p,ready=True,disk=None):
        n=v.t*60.
        if ready or not 10393.<n<OPEN:
            return inner(v,u,p,ready,disk)
        # Keep night, original motes, moving moon and clouds on their
        # own plane. The new actor must not be cut off by the iris.
        voyage.daybreak(v,u,p,disk)
        motes(v,windflower.sailing(v,u),u,p)

    @wraps(transfer)
    def unroll(v,t):
        transfer(v,t)
        n=v.t*60.
        if WAKE<=n<OPEN:
            route(v,t,n)

    draw._wake254=True
    voyage.openair=sky
    dawnring.unroll=unroll
    album.draw=draw
