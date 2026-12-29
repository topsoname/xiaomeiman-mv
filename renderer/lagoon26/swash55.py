"""Ink for the projected steam launch. Every wet mark belongs to an
advecting wake, its own reflection, or the bow's contact with the sea."""
import sys
from dataclasses import dataclass
from math import sin,cos,pi
from paper import C,N,R,L,S,lerp,mix,op,sk,polygon
from chine55 import Well,ferry
import numpy as np
foam=0xffcde6ff
azure=0xff83b5ee
indigo=ferry.ATLANTIC
original=sys.modules['seawalk26'].draw if ferry.draw.__module__=='seawalk26' else ferry.draw
@dataclass(frozen=True)
class Style:
    n:int
    wake:float
    length:float
    width:float
    ripples:float
    leap:float
    spray:float
    mirror:float
    shade:float
    gap:float
    sparks:float
    tilt:float
plans={
1:Style(1,.92,14.95,.315,.86,5.6,.88,1.,.67,.36,.9,1.),
2:Style(2,.82,13.32,.29,1.15,4.4,.79,.91,.6,.62,.58,1.08),
3:Style(3,1.,15.72,.34,.95,6.9,1.,1.08,.71,.58,.8,1.18),
}
plans.update({
4:Style(4,.975,15.62,.336,.93,4.61,.98,1.,.64,.52,.9,1.296),
5:Style(5,.923,14.76,.357,.967,6.12,.965,.948,.64,.41,.83,1.38),
6:Style(6,1.,15.52,.315,.839,5.58,.966,1.07,.695,.64,.94,1.157),
})
plans.update({
7:Style(7,.946,14.21,.354,1.055,5.18,.971,1.084,.672,.475,1.081,1.57),
8:Style(8,.9,13.98,.328,.918,6.19,.972,1.152,.711,.43,1.106,1.48),
9:Style(9,.983,14.25,.351,1.03,5.97,.943,1.15,.731,.53,1.105,1.92),
})
plans.update({
10:Style(10,.971,13.56,.314,1.036,5.1,.963,1.039,.673,.44,1.06,1.097),
11:Style(11,.931,14.09,.331,.886,5.82,.947,1.124,.683,.47,1.021,1.144),
12:Style(12,.889,12.76,.306,.939,5.4,.981,1.114,.683,.45,1.02,1.387),
})
plans.update({k:plans[10]for k in (13,14,15)})
pick=13
def lift(k,p=.72):
    return np.maximum(.0,np.sin(np.pi*np.clip(k,.0,1.)))**p
def shape(x,y,r):
    top=np.stack((x,y-r),axis=-1)
    low=np.stack((x,y+r),axis=-1)
    return np.r_[top,low[::-1]]
def brush(v,x,y,r,col,a=1.,warm=False):
    if a<.004:return
    p=shape(x,y,r)
    if warm and 4.254<v.t<5.66 and 'shore47_scene' in sys.modules:
        light,bx,_,_,energy=sys.modules['shore47_scene']._line(v.t)
        l=(light-bx)/1.106
        if energy>.006 and l+128.>np.min(x):
            grad=sk.Paint(AntiAlias=True)
            gain=.817 if col!=C else .48
            tones=[op(mix(col,0xffffc85d,energy*t*gain),a)for t in (1.,.954,.773,.316,.0)]
            grad.setShader(sk.GradientShader.MakeLinear([(l,0.),(l+128.,0.)],tones,[0.,.25,.531,.806,1.]))
            path=polygon(p);path.close()
            v.c.drawPath(path,grad)
            return
    v.poly(p,col,.0,a,True)
def reflection(v,g,F):
    l=g.stern[0];r=g.bow[0]
    t=g.t
    u=np.linspace(0.,1.,60)
    xx=l-5.+(r-l+10.)*u
    # One attached indigo footing. The pale facets come and go below,
    # never revealing a line of blue sky along the painted hull.
    j=(.8*np.sin(.102*xx+t*2.63)+1.37*np.sin(.046*xx+t*1.71+1.7))
    y=g.y(xx)
    width=(4.1+.618*j)*lift(u,.7)
    brush(v,xx,y+width*.58,width,indigo,F.shade)
    # A few strokes for the painted band, white side, and glass.
    for k,(centre,half,base,h,c,a) in enumerate([
       (-.06,.516,7.0,3.3,foam,.51),(-.034,.427,11.9,2.12,0xffff927a,.70),
       (.128,.262,16.4,2.21,foam,.55),(-.235,.139,17.6,1.7,0xfff7e2d4,.397),
       (.041,.296,20.87,1.72,N,.44),(.118,.149,24.46,1.32,L,.35)]):
        clock=t*2.18+k*1.784
        n=.5+.5*cos(clock*1.283)
        px=centre*(r-l)+(l+r)*.5+4.2*cos(clock)+(u*2.-1.)*half*(r-l)*(.881+.119*n)
        y=g.y(px)
        p=.109*px+.8*np.sin(.074*px-.48*t)+2.56*t-.45*k
        wave=np.sin(p)+.485*np.sin(.405*p-1.95*t+k)
        y=(.82-.099*k)*y+base*F.mirror+(.86+.139*k)*wave*F.ripples
        w=lift(u,.72)*h*(.78+.24*np.cos(p*.87)+.143*np.sin(1.67*p-1.7*t))
        if F.n>=7:
            w*=1.14 if k in (1,2) else 1.04
            if k==1:
                a=.787
                c=0xffff8363
        brush(v,px,y,w,c,a*F.mirror*(.741+.259*n))
def run(g,F,d,side):
    # Stern waves diverge from the same generator as the afterbody.
    u=g.t
    root=g.points[40]*.58+g.points[41]*.42
    phase=d*1.12-4.67*u+side*1.51
    x=root[0]-d
    f=np.clip(d/F.length,0.,1.)
    amount=1.-(1.-f)**3.8
    y=root[1]+side*d*F.width*(1.+.046*np.sin(phase))+.26*np.sin(phase*.83)*amount
    y=y*F.tilt
    h=(.05+.06*np.sin(phase+.93))*(1.-f)
    p=g.on_waves(x,y,h)
    p[...,1]+=(g.stern[1]-g.on_waves(*root[:2])[1])*(1.-amount)
    return p.T
def trail(v,g,F):
    t=g.t
    u=np.linspace(.0,1.,64)
    d=(F.length-.62)*u
    x,y=run(g,F,d,.0)
    # Broad faint penumbra and a narrow continuous wash behind the rudder.
    brush(v,x,y+1.55,(3.31+2.1*u)*lift(u,.71),azure,.316*F.wake,True)
    phase=1.02*d-4.83*t
    taper=np.clip(1.-u,0.,1.)
    brush(v,x,y+.62*np.sin(phase+.384),(.62+1.33*taper+1.3*lift(u,.52))*(.79+.284*np.sin(phase))*taper**.27,foam,.66*F.wake,True)
    # The shoulders separate; each crest has a lifetime, left behind in
    # the moving water. The crests thin towards both ends before fading.
    for side in [1.,-1.]:
        r=.236 if side>0. else .042
        span=F.length*(1.07 if side<0. else .946)
        h=.75 if side>0. else 1.
        for i in range(4):
            q=(t*6.825/span+i*.25+r)%1.
            half=(.155+.036*sin(4.75*q+i*6.71+side))*(1.-F.gap*.493)
            f=q+half*(u*2.-1.)
            d=np.maximum(f,.0)*span
            x,y=run(g,F,d,side)
            wiggle=np.sin(u*5.125+i*2.894-q*3.)
            v0=lift(u,.79)
            life=sin(pi*q)**.76
            z=(2.84+.57*wiggle)*v0*h*life
            dy=F.ripples*(1.77*v0*(.46-u)*2.0+.77*v0*wiggle)
            brush(v,x,y+dy+z*.55,z*1.36,azure,.564*F.wake*life,True)
            brush(v,x,y+dy,z*.82,C if side<0. else foam,.898*F.wake*life,True)
    for side in (1.,-1.):
        d=(4.8+.71*sin(3.9*t))*u
        x,y=run(g,F,d,side*.86)
        y=y+.71*np.sin(u*6.64-4.52*t)
        brush(v,x,y,(1.36+lift(u)*1.46)*(1.-u)**.62,C,.864*F.wake,True)
def bow(v,g,F):
    x0,y0=g.bow
    t=g.t
    beat=.48+.342*sin(3.05*t+.58)+.117*sin(5.34*t-.32)
    strength=F.leap*(.56+.79*beat)
    # Let the foot of the spray meet the new contact, including at the
    # shallowest roll. Cool underside interrupted by a single whitecap.
    u=np.linspace(.0,1.,41)
    x=x0-55.+u*69.
    h=g.y(x)
    tip=lift(u,.88)
    brush(v,x,h+1.3+.92*np.sin(.118*x-3.44*t),tip*(1.93+u),azure,.82)
    x=x0-44.+u*50.
    h=g.y(x)
    brush(v,x,h+.25*np.cos(x*.184-5.*t),lift(u,1.)*(.75+u*2.23),foam,.923)
    with v.at(x0,y0):
        a=strength
        v.curve([(-19.,1.54),(-11.,.6,-5.4,-1.32,.6,-1.13),
                 (6.7,-1.88,8.62,-a,13.3,-a),
                 (16.96,-a-.524,16.52,-.26*a,11.8,.66),
                 (6.66,3.68,2.13,2.68,-1.76,2.58),
                 (-5.26,2.2,-11.,2.3,-19.,1.54),()],C,a=F.spray)
        for k in (0,1,2):
            phi=(t*(1.52-.088*k)+k*.477)%1.
            high=(1.-phi)*phi*4.
            pulse=sin(pi*phi)**1.33*(.64+.48*beat)
            x=9.5+(12.42+3.34*k)*phi
            y=-2.46-(2.96-k+strength*(.78+.31*k))*high+2.*phi
            v.dot(x,y,(1.91+.5*high-.272*k)*F.sparks,C,F.spray*min(1.,pulse))

def curl(v,g,F):
    # The high spot runs up just abaft the stem, then reaches back.
    # Carry the blue through the white, with a little cut of sky between.
    aft,y=g.bow
    t=g.t
    u=np.linspace(0.,1.,61)
    heel=.535+.346*cos(t*3.14-.52)+.116*sin(t*5.33)
    power=F.leap*(.762+.48*heel)
    pos=-7.8+2.1*cos(t*2.48)+1.32*sin(t*4.33)
    width=13.2+1.5*sin(t*3.36)
    def surface(x):
        p=x-aft
        n=(p-pos)/np.where(p>pos,width,26.27)
        h=np.maximum(.0,1.-n*n)**2
        fall=.7+.3*np.cos(n*5.73+2.08*t+.22)
        return g.y(x)-h*power*fall,h
    x=aft-54.+66.*u
    r=g.y(x)
    top,h=surface(x)
    pad=lift(u,.61)*(1.83+.694*np.sin(12.2*u+1.076*t)+h*1.38)
    low=r+pad+1.12*lift(u,.84)
    high=top-pad*.49
    brush(v,x,.5*(high+low),.5*(low-high),0xff8cbff3,.924)
    # Broken, backward folding cap. Keep a sliver of colour underneath.
    w=lift(u,.64)
    x=aft-43.6+52.*u
    top,h=surface(x)
    high=top-.45*w
    low=np.minimum(g.y(x)+1.18*w,top+w*(1.33+2.73*h+.43*np.sin(15.*u+3.1*t)))
    brush(v,x,.5*(high+low),.5*(low-high),foam,.942)
    x=aft-31.+37.62*u
    top,h=surface(x)
    w=lift(u,.52)
    b=w*(.62+1.926*h)
    brush(v,x,top+.16*w,b,C,F.spray)
    x=aft-39.5+47.*u
    w=lift(u,.88)*(.44+.54*u)
    brush(v,x,g.y(x)+1.68+.53*np.cos(u*6.99+t*3.67),w,foam,.733)
    # Tiny beads follow a concave trajectory forward of the stem.
    for j in range(2):
        z=(t*(1.73-.261*j)+.464*j)%1.
        a=sin(pi*z)
        x=aft+4.24+(15.8+1.32*j)*z
        h=(5.16-1.5*j+.48*power)
        y=g.bow[1]+.8-4.*h*z*(1.-z)
        k=(.682+.38*heel)*F.sparks*(1.-.22*j)
        if k*a>.01:
            with v.at(x,y,k*(.4+.6*a),-57.+112.*z):
                v.oval(.0,.0,4.4,2.77,C,F.spray*a**1.29)

def feather(v,g,F):
    t=g.t
    u=np.linspace(.0,1.,51)
    d=(F.length-.38)*u
    x,guide=run(g,F,d,-.126)
    p=1.22*d-5.31*t
    k=np.sin(3.81*t)
    t1=lift(u,.58)
    band=(.34+.227*np.sin(p+.41)+.29*np.cos(p*.45-.41))*(1.-u)
    # Central, dark trough and its two shorter traces of churn.
    brush(v,x,guide+2.26+.5*np.sin(p),(2.1+t1*3.71)*t1,0xff1c4da8,.267*F.wake)
    y=guide+.49*np.sin(p)+.44*k
    brush(v,x,y,(2.51-.72*u+1.56*band)*(1.-u)**.68,foam,.772*F.wake,True)
    # Project the two arms against the sea, taper the front of the wave,
    # then split the line into short, overlapping tongues of light.
    for side in (1.,-1.):
        clock=.23 if side>0. else .065
        span=F.length*(1.04 if side<0. else .987)
        scale=.827 if side>0. else 1.
        d=span*u
        x,y=run(g,F,d,side)
        phase=.921*d-5.82*t+.53*side
        blur=lift(u,.68)
        ribbon=(2.33+.825*np.sin(phase))*blur
        brush(v,x,y+1.1,ribbon,0xff81b4ed,.547*F.wake,True)
        w=(1.33+.58*np.sin(phase+1.317))*blur**1.16
        brush(v,x,y+.34*np.sin(phase),w,foam,.633*F.wake*scale,True)
        for k in range(4):
            q=(t*6.932/span+k*.25+clock)%1.
            spread=(.189+.029*sin(7.8*q+3.13*k+1.57*side))*(1.-F.gap*.382)
            a=q+spread*(u*2.-1.)
            d=np.maximum(a,.0)*span
            x,y=run(g,F,d,side)
            v0=lift(u,.697)
            life=sin(pi*q)**.74
            z=(1.86+.52*np.cos(7.21*u+3.01*q-1.25*side))*v0*scale*life
            y+=F.ripples*(3.86*v0*(.46-u)+.715*v0*sin(14.*q))
            brush(v,x,y+z*.75,z*1.49,azure,.697*F.wake*life,True)
            brush(v,x,y,z,C if side<0. else 0xffe8f4ff,.944*F.wake*life,True)
        d=(5.47+.57*cos(4.*t))*u
        x,y=run(g,F,d,side*.97)
        y=y+.622*np.sin(u*6.64-4.52*t)
        brush(v,x,y,(1.75+lift(u)*1.22)*(1.-u)**.82,C,.912*F.wake,True)
    for j in range(5):
        a=(t*.491+j*.206)%1.
        life=sin(pi*a)**.79
        d=a*F.length
        lane=1. if j%2 else -1.
        x,y=run(g,F,np.array([d]),lane*1.39)
        z=1.58+2.32*life
        a0=(u-.5)*(11.6+6.12*life)
        brush(v,x[0]+a0,y[0]-z-.94*lift(u),lift(u)*1.23,L,.73*life,True)

def surge(v,g,F):
    t=g.t;u=np.linspace(0.,1.,57)
    # A very short backward vortex behind the rudder, interrupted under
    # the two long, diverging crests; pad it outfront for the broadside.
    s=(.5-.5*np.cos(np.pi*u))
    for h in (1.,-1.):
        k=F.length*(.87 if h>0. else 1.)
        d=k*s
        x,y=run(g,F,d,h)
        p=4.21*t-.783*d+1.63*h
        y+=(1.-s)*s*(3.45*np.sin(p)-4.17*h)
        height=lift(s,.57)*(2.63+.76*np.sin(p+.865))
        # Underside of the crest changes colour as it moves through light.
        brush(v,x,y+.73*height,height*1.18,0xff214b98,.279*F.wake)
        brush(v,x,y,height,azure,.682*F.wake,True)
        brush(v,x,y+.74*np.sin(p+1.81),height*.51,foam,.633*F.wake,True)
        for i in range(3):
            f=(t*6.663/k+i/3.+.13*h+.042*np.sin(1.39*i))%1.
            ring=sin(pi*f)
            span=(.235+.036*cos(i*3.39+f*2.83+h))*F.length
            d=k*f+span*(s*2.-1.)
            f0=np.clip(d/k,.0,1.)
            x,y=run(g,F,np.clip(d,.0,k),h)
            p=4.21*t-.783*d+1.63*h
            y+=(1.-f0)*f0*(3.45*np.sin(p)-4.17*h)
            y+=3.05*lift(s)*(.51-s)+1.07*np.sin(2.19*s+1.23*f)
            width=lift(s,.65)*(1.46+1.79*(1.-s))*(.724+lift(f0,1.)*.319)
            width*=np.minimum(1.,np.maximum(.0,(1.-f0)*8.))
            width*=np.minimum(1.,np.maximum(.0,f0*8.))
            brush(v,x,y,width,C if h<0. else foam,F.wake*ring**.78,True)
        # A detached horizontal crest seen edge-on. Let the outer edge
        # break down first. The residual light leaves in the current.
        for i in range(2):
            f=(t*.47+i*.5+.16*h)%1.
            a=(sin(pi*f))**.91
            p0=(.285+.67*f)*k
            x,y=run(g,F,np.array([p0]),h*1.24)
            offset=1.83+2.3*f
            dx=(2.*u-1.)*(12.6-4.17*f)
            brush(v,x[0]+dx,y[0]-offset*h+(u-.5)*1.47,1.291*lift(u,.8)*a,L,.815*a,True)
    # The middle is allowed to break open; the water has weight.
    delta=(1.036-.12*sin(2.11*t))
    d=delta*F.length*u*.612
    x,y=run(g,F,d,-.32)
    y+=2.24*lift(u,.8)*np.cos(5.66*t-.97*d)
    taper=(1.-u)**.66
    width=(2.85+lift(u,.89)*3.)*taper
    brush(v,x,y+.67,width,foam,.68*F.wake,True)
    brush(v,x,y-.27,width*.66,C,F.wake,True)
    x,y=run(g,F,d*.52,.58)
    y-=lift(u)*2.67
    brush(v,x,y,(1.73+lift(u))*taper,foam,.81*F.wake,True)
def openwork(v,g,F):
    t=g.t
    u=np.linspace(.0,1.,41)
    # Negative spaces are left between projected crests. The pigment
    # disappears before the underlying wave reaches the end of its ray.
    for side in (1.,-1.):
        lane=1. if side>0. else -.93
        k=F.length*(.97 if side>0. else .98)
        d=k*u
        x,y=run(g,F,d,lane)
        phase=4.88*t-.937*d+side*1.14
        y+=.51*np.sin(phase)*lift(u)
        y-=(5.7+F.ripples)*u*side
        width=lift(u,.62)
        h=width*(.817+.267*np.cos(phase)+.397*np.cos(phase*1.923-.282))
        brush(v,x,y+2.21,width*2.38,0xff244fa1,.264*F.wake)
        brush(v,x,y+.84,(2.43*h+.34*width)*(1.-u)**.52,azure,.663*F.wake,True)
        for i in range(3):
            f=(6.183*t/k+i/3.+side*.064)%1.
            life=sin(pi*f)**.77
            reach=.163+.039*sin(5.874*f+i*4.3+.725*side)
            lo=max(.0,f-reach);hi=min(1.,f+reach)
            loc=lo+(hi-lo)*u
            d=k*loc
            x,y=run(g,F,d,lane)
            p=4.88*t-.937*d+side*1.14
            shape0=lift(u,.825)
            y+=.51*np.sin(p)*lift(loc)
            y-=(5.7+F.ripples)*loc*side
            y+=F.ripples*(4.07*shape0*(.41-u)+.74*np.sin(7.72*u-i*1.33+2.1*f))
            width=(2.9+.86*np.cos(p+2.53*side)+.64*np.cos(6.453*u+1.2*i))*shape0
            width*=life**.52*(.813 if side>0. else .948)
            brush(v,x,y+1.29,width*1.46,azure,.704*F.wake*life,True)
            brush(v,x,y,width,C if side<0. else foam,.98*F.wake*life,True)
        for j in (0,1):
            k0=(t*.468+j*.5+.175*side)%1.
            life=sin(pi*k0)**.84
            v0=.16+.83*k0
            x,y=run(g,F,np.array([k*v0]),lane)
            x=x[0]+(2.*u-1.)*(6.54+4.2*life)
            y=y[0]-side*(v0*(5.7+F.ripples)+2.67+2.1*life)+.79*(u-.53)
            brush(v,x,y,lift(u,1.475)*1.865,foam,.742*life*F.wake,True)
    x,y=run(g,F,.601*u*F.length,.02)
    acc=.56+.44*cos(3.871*t)
    w=(2.632+2.146*lift(u,.55))*(1.-u)**.815
    p=np.sin(4.68*t-7.06*u)
    y+=2.32*p*lift(u)
    brush(v,x,y+1.02,w*(1.04+.31*acc),azure,.791*F.wake,True)
    brush(v,x,y,w*(.987+.219*p),foam,.981*F.wake,True)
    brush(v,x,y-.34,w*.58,C,F.wake,True)
    for side in (1.,-1.):
        d=(4.6+.477*cos(4.*t+2.62*side))*u
        x,y=run(g,F,d,side*.974)
        y-=side*(2.27*u+.817*lift(u)*sin(3.583*t))
        brush(v,x,y,(1.624+lift(u)*1.49)*(1.-u)**.87,C,.784*F.wake,True)

def setlight(g,h,j):
    if h<=.0001:return
    obj=g.boat
    original=obj.pennant
    pillar,cap=(0xffbfdcfa,0xffecf4ff)
    if j==11:pillar,cap=(0xffecf4ff,0xffffd680)
    if j==12:pillar,cap=(0xff8db4f5,0xffaccdf9)
    def pennant(v):
        original(v)
        # The form is still navy. Sky light strikes its sunward edge.
        if j>=13:
            column,cap2,thick,bottom={
                13:(0xffc5e2ff,0xfffff7e9,2.72,-74.32),
                14:(0xfff6f0e3,0xffffd272,2.56,-73.27),
                15:(0xffabcdfd,0xffd6eaff,2.94,-74.9),
            }[j]
            v.line(*obj.pt(24.4,bottom,.0),*obj.pt(24.4,-121.78,.0),column,thick,h)
            v.dot(*obj.pt(24.18,-122.84,.0),2.31,cap2,h)
        elif j==11:
            v.line(*obj.pt(24.4,-78.95,.0),*obj.pt(24.4,-119.3,.0),pillar,2.54,h*.976)
            v.dot(*obj.pt(24.,-122.73,.0),2.29,cap,h*.916)
        elif j==10:
            v.line(*obj.pt(24.67,-79.21,.0),*obj.pt(24.67,-121.03,.0),pillar,2.43,h)
            v.dot(*obj.pt(24.,-122.91,.0),2.3,cap,h*.86)
        else:
            v.line(*obj.pt(24.5,-80.05,.0),*obj.pt(24.5,-120.57,.0),pillar,2.68,h)
            v.dot(*obj.pt(24.,-122.69,.0),2.19,cap,h)
    obj.pennant=pennant

def passby(v,u,day=True,j=None):
    if not day or not (3.82<v.t<7.77 or 42.12<v.t<52.61):
        return original(v,u,day)
    j=pick if j is None else j
    if not j:return original(v,u,day)
    g=Well(u);F=plans[j]
    if j>=10 and v.t>49.:
        setlight(g,S(60.*v.t,2979.6,2996.8),j)
    reflection(v,g,F)
    (trail if j<=3 else (feather if j<=6 else (surge if j<=9 else openwork)))(v,g,F)
    g.hull(v)
    (bow if j<=3 else curl)(v,g,F)
def install():
    if getattr(ferry,'_swash55',False):return
    if ferry.draw.__module__=='seawalk26':
        sys.modules['seawalk26'].draw=passby
    else:
        assert ferry.draw==original
        ferry.draw=passby
    ferry._swash55=True
