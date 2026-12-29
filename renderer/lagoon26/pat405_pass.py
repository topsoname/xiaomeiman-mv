"""Let the dark ear hear the last drop a fraction after the pale one.

Append to Cumulus81_05. The existing drop, splash, crown outline, cloud and
blink clocks are all retained. This module has no photographic sublayers.
"""
from dataclasses import replace
from functools import wraps
import drizzlemate as cat
import wx_rain as rain
from paper import S,pm,sk
from indicate import turn
from relay import pool

HIT=60.*cat.TOUCH
EAR=1.
BOUNCE=.86

def _twitch(u):
    # The pale ear is already moving outward as the eyes close. Let the
    # darker ear settle later, merging the return with the next head turn.
    load=S(u,.56,4.86)*(1.-S(u,4.86,13.55))
    release=S(u,9.16,14.43)*(1.-S(u,14.43,20.67))
    return EAR*(-6.62*load+.946*release)

def _contact(v,t):
    u=60.*t-HIT
    if BOUNCE<=0. or not -10.3<u<10.64:return
    strength=BOUNCE*S(u,-10.3,.48)*(1.-S(u,3.55,10.64))
    if strength<.003:return
    z,angle=cat.crown(t)
    p,b=cat.at(t)
    origin=p+cat.ZOOM*b.center
    scale=cat.ZOOM*b.size
    stage=(z-origin)/scale
    # Track the real falling bead until the gel spreads along the forehead.
    # The lower pool widens as the original liquid thins on the brow.
    if u<.0:
        dx=((rain.swell(t)[0]-z)/turn(angle)).real
        dx*=1.-S(u,-2.6,.0)
    else:dx=8.21*S(u,.0,4.35)
    draw=S(u,-9.,.0)
    width=53.-21.*draw+29.*S(u,.0,4.97)
    height=21.-8.*draw+2.*S(u,.0,4.97)
    with v.at(origin.real,origin.imag,scale):
        hull=b.head.contour
        v.clipshape(hull)
        line=sk.Path()
        pm(0xff142545,1.,b.pen+.75).getFillPath(hull,line)
        v.clipshape(line,True)
        with v.at(stage.real,stage.imag,1./scale,angle):
            pool(v,dx,6.+dx*dx/470.,width,height,0xff7e91c8,.299*strength)

def install():
    original=cat.at
    if getattr(original,'_pat405',False):return
    paint=rain.crown
    @wraps(original)
    def response(t):
        p,b=original(t)
        if not .56<60.*t-HIT<20.67:return p,b
        k=_twitch(60.*t-HIT)
        if abs(k)<1e-7:return p,b
        return p,replace(b,pose=replace(b.pose,near=b.pose.near+k))
    @wraps(paint)
    def crown(v,t):
        paint(v,t)
        _contact(v,t)
    response._pat405=True
    cat.at=response
    cat.ears.cache_clear()
    rain.crown=crown
