"""A second paw over the harbour rail.

Append to Whisker50_01 after whim87_scene. The kitten leans into the
screen-right grip. Its other paw rolls out of the chest, clears the
upper edge and takes weight in front of it. The old #32 clock, aperture,
illumination, gaze and the later #87 portrait keep their own clocks.
"""
from math import cos, sin, pi

import earlyears32 as ear
import rp_photos as m
from paper import S

# Frame positions in the 60 Hz shoot. The handoff is over before the
# existing camera pose is printed, without touching the negative.
START, END = 5094.50, 5128.40
REACH, CREST, LAND = 5104.70, 5117.03, 5123.89


def pulse(f,a,b,c):
    return S(f,a,b)*S(f,c,b)


def hold(f,a,b,c,d):
    return S(f,a,b)*S(f,d,c)


def strain(f):
    support=hold(f,5097.7,5109.75,CREST-1.,END)
    dip=pulse(f,5098.6,5109.4,CREST)
    lift=pulse(f,5109.4,CREST+1.,LAND+1.)
    settle=pulse(f,CREST+1.,LAND+.92,END)
    return 20.*support,14.2*(dip-.834*lift+.23*settle)


def rise(v,u,dx,dy):
    # Translate the shoulders, not the lower torso and the root of the
    # tail. The neckerchief and the existing reflected light follow.
    z=complex(m.skiff.X(u)+dx,m.skiff.Y(u)+dy)
    g=m.skiff.pose(u)
    c=m.ribbon(u,z,g)
    h=m.Pier(g)
    m.flag(v,221.+888.j,.62*sin(u*3.255),.46*sin(u*3.679-.767),.511*cos(u*2.171),.811)
    m.coat(v,z,c,h)
    m.tails(v,c)
    m.collar(v,c,z)
    m.knot(v,c)
    with v.at(*m.xy(c.root),1.,.583*c.angle+c.wind*.97,c.band):
        v.curve([(-30.,17.),(-11.,30.,24.,29.,38.,3.),
                 (36.,28.,21.,38.,4.,36.),(-9.,35.,-23.,27.,-30.,17.)],0xffb62229,.0,.448)
    with v.at(*m.xy(z)):
        h.show(v)


def grip(f,u,s,d):
    # Local #26 poses, restricted to the time before the portrait's
    # first wrist squeeze. Both shadows are still clipped in rail space.
    if s>0:
        reach=pulse(f,5095.1,5101.9,5107.92)
        bear=pulse(f,5104.3,5110.26,CREST+3.8)
        x=611.+16.*.23*reach+.6*bear
        y=834.3+9.5*S(u,.372,.141)-16.*reach+3.44*bear
        y+=d*4.43*hold(f,5101.6,5107.,5117.,5125.)
        z=-(1.-.048*reach+.046*bear)
        h=1.-.079*reach-.076*bear
        r=2.67+6.17*reach-1.2*bear
        return (x,y,z,r,h),0.,0.,1.

    # The toe rolls forward a little before shoulder load transfers.
    q=m.breath(u,.182,.386,.651)
    start=S(f,5094.85,5097.28)
    rear=S(f,CREST,REACH)
    wave=pulse(f,REACH,CREST,LAND)
    weight=pulse(f,CREST+3.8,LAND+.3,END)
    tilt=hold(f,REACH-.79,CREST-.3,CREST+.7,END-.41)
    x=389.-6.7*q+7.8*rear*start-17.*.43*wave-3.*weight
    y=831.7-9.9*q
    y+=start*(rear*(937.-y)+wave*(759.-y))+6.32*weight
    z=1.-.093*wave-.121*start*rear+.057*weight
    h=1.-.232*wave-.071*weight
    r=-1.23-2.*q+14.*wave-2.13*tilt+1.5*weight
    tuck=hold(f,REACH-.1,CREST-1.05,CREST+.5,LAND+1.1)
    return (x,y,z,r,h),q,tuck,S(f,CREST+.11,CREST+3.2)


def paw(v,f,u,s,d):
    pose,q,tuck,press=grip(f,u,s,d)

    # In the curled pose the back seam opens into the shoulder. Make the
    # outline, shadow, toe divisions and highlight describe the same bend.
    def bend(a,b):
        return tuple(x+(y-x)*tuck for x,y in zip(a,b))

    top=(bend((-83.,-44.),(-64.,-35.)),
         bend((-54.,-91.,17.,-105.,60.,-71.),(-53.,-63.,19.,-76.,57.,-47.)))
    wall=(bend((102.,-38.,95.,28.,56.,40.),(100.,-24.03,93.,26.,56.,40.)),
          (44.,47.,25.,49.,7.,47.),
          bend((-42.,49.,-70.,24.,-71.,-22.),(-36.,54.,-59.,26.,-68.,-13.)))
    fillet=bend((-74.,-30.,-76.,-33.,-83.,-37.),(-68.,-20.,-64.,-30.,-64.,-35.))
    pth=m.shape(*top,*wall,fillet,())
    shade=4.+5.*q
    with v.at():
        v.clip(-119.,814.,1241.,177.)
        with v.at(*pose):
            m.brush(v,pth,-s*(6.+shade),9.+shade,0xff06112f,.372*press)
            m.brush(v,pth,-s*4.,6.,0xff081632,.42*press)
    with v.at(*pose):
        muted=pulse(f,REACH+3.,CREST-.3,CREST+2.18) if s<0 else 0.
        if muted:
            m.brush(v,pth,8.,10.,0xffa56856,.197*muted)
        v.path(pth,m.FUR)
        with v.at():
            v.clip(-137.,-14.,286.,105.)
            m.edge(v,pth,s*4.,-10.,0xffbeb4bc,.293)
        with v.at():
            v.clipshape(pth)
            m.field(v,s*53.,-44.,99.,95.,0xffffdf98,.229)
        v.path(m.shape(top[-1][-2:],*wall),m.INK,8.59)
        v.curve([bend((-67.,-22.),(-64.,-13.)),
                 bend((-68.,-33.,-78.,-37.,-83.,-37.),(-66.,-22.,-66.,-25.,-66.,-28.)),
                 bend((-78.,-34.,-76.,-29.,-75.,-22.),(-70.,-25.,-72.,-22.,-72.,-13.)),
                 bend((-67.,-22.),(-64.,-13.))],m.INK)
        v.curve([bend((-81.,-46.),(-36.,-54.)),
                 bend((-50.,-91.,17.,-110.,63.,-74.),(-9.,-72.,28.,-73.,60.,-50.)),
                 bend((58.,-67.),(54.,-44.)),
                 bend((18.,-101.,-49.,-87.,-81.,-46.),(26.,-66.,-13.,-65.,-36.,-54.))],m.INK)
        v.curve([(6.,48.),bend((9.,32.,9.,17.,1.,5.),(11.,35.,7.,15.,-3.,11.)),
                 bend((14.,16.,18.,33.,15.,47.),(12.,17.,18.,35.,15.,47.)),()],m.INK)
        v.curve([(52.,41.),bend((58.,28.,57.,14.,47.,1.),(55.,28.,54.,17.,43.,6.)),
                 bend((62.,11.,66.,26.,61.,42.),(58.,13.,64.,26.,61.,42.)),()],m.INK)


def onrail(v,t,u,p,s):
    lag=p.spread*(s+1)*.5
    d=sin(pi*S(t-lag,p.railup+.26,p.railat+.04))
    x=500.+111.*s
    with v.at(x,835.,1.+.064*d,2.4*d*s,1.-.118*d):
        with v.at(-x,-835.):
            paw(v,t*60.,u,s,d)


def install():
    previous=ear.show
    if getattr(previous,'_daylight245',False):
        return

    def show(v,t,u,P):
        f=t*60.
        if not START<f<END:
            return previous(v,t,u,P)
        lift,rail,side,_,_=ear.action(t,P)
        tone=ear.lerp(P.tint,1.,S(t,P.bright,P.clear))
        with ear.silver(v,tone):
            with v.at(0.,rail):
                with v.at(side,lift):
                    rise(v,u,*strain(f))
                # Pass the front edge only while the entire sole and
                # its cast shadow are above it. No dissolve or duplicate.
                if f<CREST:
                    onrail(v,t,u,P,-1)
                m.dock(v,u)
                onrail(v,t,u,P,1)
                if f>=CREST:
                    onrail(v,t,u,P,-1)
    show._daylight245=True
    ear.show=show
