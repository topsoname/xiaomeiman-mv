"""A single shower moving with the wind, then the big drop on the brow.
Install last on BlueRain and GlazeEye. Only the middle wind trace, the
fine rain, lateral bead paths and the attached part of the big drop change.
"""
from functools import lru_cache
from math import sin, pi, tau
from paper import S, res, sat, rseed, mix, lerp, J, U, C, L, shape
from indicate import turn, xy
from relay import pool
import wx_storm as storm
import wx_rain as rain
import weather

# The same 36 fine streaks. A breath after the ear tap, rain drawn to
# one side by the gust, a quiet centre on impact, the last light shower.
MIST=(
    (2000,-160),(2001,91),(2004,188),(2008,-164),(2013,-54),(2016,143),
    (2022,-254),(2022,125),(2025,-197),(2027,211),(2029,-92),
    (2031,-251),(2033,149),(2035,223),(2036,-159),(2038,-207),
    (2041,31),(2044,-248),(2046,181),(2047,46),(2051,233),
    (2055,-261),(2058,128),(2060,-151),(2063,206),(2068,159),
    (2070,-213),(2078,234),(2080,-246),(2091,178),
    (2106,-207),(2110,179),(2114,-73),(2119,237),(2120,-180),(2123,125))

@lru_cache(None)
def code():
    out=[]
    rnd=rseed(46238)
    for j,(n,x) in enumerate(MIST):
        t=(n+rnd.uniform(-.38,.38))/60.
        dx=x+rnd.uniform(-8.9,9.1)
        z=(.80,1.13,1.04,.905,1.18)[j%5]+rnd.uniform(-.039,.039)
        u=rnd.uniform(-37.,28.)
        out.append((t,dx,z,u))
    return tuple(out)

def stream(t):
    # The three waves are taken from the actual wind traces. A gust meets
    # the left hand edge first. The cloud gives some initial velocity.
    x=-84.*(t-33.)
    for j,(a,d,_) in enumerate(rain.GUSTS):
        k=(636.,547.,609.)[j]
        q=res(t,a+.012,a+d+.012)
        x+=.5*k*d*(q-sin(tau*q)/tau)
    return x

def stroke(v,t,j,s,dx,scale,drift):
    age=t-s
    if not .0<age<.635:return
    fade=S(age,.0,.076)*(1.-S(age,.312,.563))
    if fade<=.002:return
    lead=(dx+223.)*.000196+.021*(scale-.8)
    at=rain.source(s,dx)
    pan=rain.sweep(t)-rain.sweep(s)
    fall=rain.drop(t)-rain.drop(s)
    windcoeff=lerp(.87,1.065,(j%4)/3.)
    start=stream(s-lead)
    def pos(h):
        x=at.real+pan+drift*h+scale*(stream(s+h-lead)-start)*windcoeff
        y=at.imag+fall+scale*(233.*h+1571.*h*h)
        return x,y
    x,y=pos(age)
    # Let the rain clear through the centre before the big drop falls.
    z=sat((scale-.74)/.48)
    group=S(t,33.677,34.015)*(1.-S(t,34.196,34.447))
    exit=S(t,35.277,35.454)*(1.-S(t,35.613,35.784))
    hush=S(t,34.246,34.635)*(1.-S(t,35.132,35.397))
    allow=(1.-S(x,950.,1061.))*(1.-S(t,35.452,35.808))
    quiet=(1.-hush*(.64+.36*S(abs(x-572.),262.,143.)))
    weight=fade*allow*quiet
    weight*=1.-hush*S(abs(x-535.),445.,241.)*S(760.,y,y+95.)
    weight*=1.-S(t,34.222,34.395)*(1.-S(t,34.833,34.981))*S(abs(x-561.),190.,119.)
    # A thread crossing all three whiskers reads like a stray pen mark.
    # Let the finest streaks recede before reaching the cheek plane.
    weight*=1.-S(y,612.,704.)*(1.-S(abs(x-564.),335.,394.))
    if weight<.002:return
    motion=.036+.017*z+.012*group+.009*exit
    x0,y0=pos(max(.0,age-motion))
    c=mix(J,U,.092+.841*z)
    width=(4.94+2.94*z+.85*group+.64*exit)*weight
    alpha=(.645+.235*z+.061*group)*min(1.,1.47*weight)
    v.line(x0,y0,x,y,c,width,alpha)

# The second of the existing gusts dips through the narrow gap under
# the cloud. Taper both ends, so no isolated fleck survives near the ear.
def primary(x):
    if x<411.:
        u=(411.-x)/525.
        return 470.0+405.*u*u-315.*u*u*u
    d=(x-411.)/130.
    return 470.+10.*d*d+21.*d*d*d

def smaller(x):
    u=(x+117.)/406.
    return 605.+38.*u-182.*u*u+72.*u**3

def quill(v,lo,hi,curve,width,color,alpha):
    if alpha<.003 or hi<.0 or lo>=hi:return
    a,b=[],[]
    for j in range(29):
        u=j/28.
        z=lo+u*(hi-lo)
        h=curve(z)
        w=width*.5*(sin(pi*u)**.597)
        a.append((z,h-w))
        b.append((z,h+w))
    v.poly(a+b[::-1],color,.0,alpha,True)

def channel(v,t):
    u=res(t,34.412,34.809)
    if not .0<u<1.:return
    f=.623*u+.377*S(u,.0,.94)
    back=.805*S(u,.26,1.067)
    strength=.904*S(u,.029,.344)*(1.-S(u,.671,.998))
    def path(x):
        return primary(x)-4.48*S(x,319.,438.)
    quill(v,-114.+back*658.,-114.+f*653.,path,7.5,mix(rain.SEA,J,.161),strength)
    quill(v,-116.+back*732.,-116.+f*481.,smaller,7.5*.792,mix(rain.SEA,J,.41),
          strength*.761*(1.-S(u,.521,.802)))

# Work in the same coordinate system as the wet edge that travels into
# the hand a second later. The pool follows the lower rim as it tilts.
def water(v,edge,t):
    begin,end=34.006,34.754
    if not begin<t<end:return
    cx,cy,k,theta,_=weather.path(t)
    p,r,*_=rain.swell(t)
    x0=((p-complex(cx,cy))/turn(theta)).real/k
    travel,width,depth,power=203.,104.,17.,.953
    start=S(t,begin,34.365)
    swell=S(t,34.204,34.415)
    rainout=S(t,34.393,34.61)
    stop=S(t,34.516,end)
    l=1.-S(t,begin-.18,34.383)
    power*=S(t,begin,34.276)*(1.-stop)
    if power<.001:return
    x=x0-travel*l
    h=depth*(.29+.71*start)*(.97-.527*rainout)*(1.-.58*stop)
    w=width*(.79+.21*start)*(.99-.486*rainout)
    left=w*(1.13+.485*l-.151*stop)
    right=w*(.785-.175*l+.262*stop)
    with v.at():
        v.clipshape(edge)
        with v.at(x,97.):
            pool(v,-7.,1.,w*1.485,h*2.+5.,J,.194*power)
            patch=shape((-left,.42),
               (-left*.42,-.8,-left*.38,-h,0.,-h),
               (right*.55,-h,right*.44,-.68,right,.46),
               (right,8.),(-left,8.),())
            v.path(patch,mix(0xff305cad,rain.DROP,.88*swell),.0,power)
            v.clipshape(patch)
            with v.at(.0,2.71):
                v.clipshape(patch,True)
                pool(v,-3.,-h,27.+w*.193,h+4.,mix(L,C,.298),.891*power)
    if 34.38<t<34.583:
        # The advancing neck and the pooling line are one film of water.
        # Unite their anti-aliased edges for only the period of contact.
        width=r*(.806-.599*S(t,34.527,34.578))
        with v.at(x,97.):
            v.oval(0.,-.133,width,1.04,rain.DROP,
                S(t,34.38,34.422)*(1.-S(t,34.567,34.583)))

def bulb(v,t):
    # The skirt is tangent to the cloud. The same two cubics close to
    # the exact shape of the old airborne drop before the tips separate.
    x,y,_,a,m=weather.path(t)
    p,r,h,th,u=rain.swell(t)
    if r<.071:return
    A=turn(a)
    B=turn(th)
    wet=1.-S(t,34.507,34.581)
    alpha=S(t,34.361,34.405)
    def z(x,y):
        return p+B*complex(x*r,y*r*h)
    root=p-A*1j*(((p-complex(x,y))/A).imag-97.*m)
    apex=z(-.033,-1.56)
    wide=2.07-.325*u
    def a0(sign):return lerp(apex,root+A*complex(sign*wide*r,-1.42),wet)
    def a1(sign):
        point=z(-.42,-.93) if sign<.0 else z(.245,-1.217)
        return lerp(point,root+A*complex(sign*r*.176,-.566),wet)
    def a2(sign):
        point=z(-.999,-.48)if sign<.0 else z(1.,-.5)
        return lerp(point,z(sign,-.719),wet)
    v.curve([xy(a0(-1.)),xy(a1(-1.))+xy(a2(-1.))+xy(z(-.999,.246)),
        xy(z(-.999,1.52))+xy(z(1.,1.56))+xy(z(1.,.216)),
        xy(a2(1.))+xy(a1(1.))+xy(a0(1.)),()],rain.DROP,.0,alpha)
    with v.at(*xy(p),r,th,r*h):
        v.curve([(-.791,.654),(-.334,1.012,.369,1.114,.965,.142),
            (.94,1.24,-.307,1.59,-.791,.654),()],rain.DROPSHADE,.0,alpha*.917)
        v.oval(-.389,.066,.334,.653,rain.FROTH,alpha*.98)
        if r>8.:v.dot(-.259,.57,.091,rain.FROTH,S(r,8.,13.))

def install():
    if getattr(rain.rain, '_shore45', False):return
    original=rain.rain
    traces=rain.lines
    dye=storm.dye
    hit=rain.impact
    # Use the original near-drop physics and rail. Three beads start
    # further out so they pass the whiskers cleanly. One small rear drop
    # waits 94 ms in the lee of the wind, away from the first spray.
    side={33.467:271.,33.633:-268.,33.878:232.}
    def place(s,x,z,u,r):
        if s==34.703:return 34.797,-267.,z,u-105.,r
        return s,side.get(s,x),z,u,r
    near=tuple(place(*row) for row in rain.drops() if row[-1])
    rain.drops=lambda:near
    def shower(v,t):
        if 33.21<t<35.894:
            for j,row in enumerate(code()):stroke(v,t,j,*row)
        original(v,t)
    def airy(v,t):
        if 34.409<t<35.154:return channel(v,t)
        return traces(v,t)
    def paint(v,edge,t,a=1.):
        dye(v,edge,t,a)
        if 34.006<t<34.754:water(v,edge,t)
    def forehead(v,t):
        if 34.361<t<34.59:return bulb(v,t)
        return hit(v,t)
    shower._shore45=True
    rain.rain=shower
    rain.lines=airy
    storm.dye=paint
    rain.impact=forehead
