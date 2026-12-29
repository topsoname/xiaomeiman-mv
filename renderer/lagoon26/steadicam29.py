"""The stop rests for the cat. Translation, magnification and the ring
all have their own acceleration. Keep the landscape and the sitting cat
in the same projection and stop before the pin lifts from the ear.
"""
from dataclasses import dataclass,replace
from math import pi,sin,cos,sqrt,exp,log
from paper import S,sat,lerp,res,N,C,R,mix,event
import aureole as halo, cabinet as case, lumen27 as old
import shutter,releaser
from indicate import keys
import numpy as np
@dataclass(frozen=True)
class Track:
    begin:float=185.616
    end:float=186.193
    up:float=.13
    rest:float=.112
    pan:float=.068
    scale:float=.152
    log:float=.934
    lift:float=15.29
    ahead:float=0.
    turn:float=0.
    horizon:float=.812
    depth:float=.224
    softness:float=.265
    rim:float=.748
    field:float=186.174
    edge:float=.073
    center:float=-.091
    lead:float=.011
    expand:float=.115
    settle:float=.129
    angle:float=.343
    stop:float=.0
    aperture:float=.0
    word:tuple=(302.44,185.779,186.116,.0936,.0683)
    lamp:float=.0
def glide(t,first,last,up,rest):
    """Integral of a cosine ease, with a travelling middle section."""
    if t<=first:return 0.
    if t>=last:return 1.
    span=last-first
    f=t-first
    area=span-.5*(up+rest)
    def k(u,r):return .5*(u-r/pi*sin(u*pi/r))/area
    if f<up:return k(f,up)
    if last-t<rest:return 1.-k(last-t,rest)
    return (f-.5*up)/area
def offset(v,b):return v-b*v*(1.-v)
def magnification(w,k,s):return lerp(1.-w+k*w,k**w,s)
def progress(t,p):
    return glide(t,p.begin,p.end,p.up,p.rest)
def portrait(t):
    f,b,c=ori_face(t)
    p=settings
    if not 185.587<t<186.24:return f,b,c
    stage=case.rig(t-old.MARK)
    u=progress(t,p)
    v=offset(u,p.pan)
    # Compose in screen coordinates. The edge of the near lens and
    # the far cheek do not travel on the same metric.
    h=4.*v*(1.-v)
    s=progress(t+p.ahead,p)
    w=magnification(offset(s,p.scale),.516,p.log)
    f.setup=replace(f.setup,x=lerp(stage.x,458.,v),
          y=lerp(stage.y,628.,v)+p.lift*h,
          z=stage.z*w,roll=stage.roll-.73*v+p.turn*h)
    return f,b,c
def frame(t,p):
    if not 185.587<t<186.238:return ori_dive(t)
    v=glide(t,185.587+p.lead,p.field,p.edge,p.settle)
    h=offset(v,p.aperture)
    x=967.-324.*offset(v,p.center)
    r=1130.*magnification(h,306./1130.,p.rim)
    return x,539.,r
def dive(t):return frame(t,settings)
def sky(v,t):
    p=settings
    if not 185.634<t<186.24:return ori_sky(v,t)
    u=progress(t,p)
    x=offset(u,p.pan)
    # A low parallax lag on the disc lets the flower remain outlined.
    h=lerp(S(x,.041,1.),x,p.horizon)
    h*=S(t,185.634,185.686)
    k=S(t,185.637,186.038)
    c=t-old.MARK
    v.all(case.L)
    v.dot(1384.-609.*h,393.+27.*h,662.-419.*lerp(h,1.-(1.-h)**1.37,p.depth),case.P)
    with v.at(-647.,175.+372.*k,1.458):case.shorefocus.seaside(v,c+2.687)
    case.cloud(v,2164.-24.*(c+2.687)-1191.*h,140.-97.*h,500.-341.*h,C)
def sample(t):
    m,e=ori_samples(t)
    if not 185.604<t<186.239:return m,e
    p=settings
    k=S(t,185.611,185.74)*(1.-S(t,p.end-.13,p.end))
    h=sat((k-.095)*1.6)
    n=13 if h>.273 else 9 if h>.075 else 7
    return n,.219+(p.angle-.219)*k
def lens(v,x,y,r,turn=0,aperture=.4,primary=N,light=C,accent=R,inner=None,core=1.,detail=1.):
    t=v.t;p=settings
    pen=S(t,185.606,185.735)*(1.-S(t,185.969,186.203))
    if pen>0.:
        strength=pen*p.softness
        light=mix(light,0xff7a9ac4,strength)
        detail*=1.-.846*pen
    org_lens(v,x,y,r,turn,aperture,primary,light,accent,inner,core,detail)
def titles(v,t,a=1.):
    if not 185.737<t<186.236:return ori_titles(v,t,a)
    p=settings
    # Maintain the empty band of sky outside the withdrawing lens.
    shift,*dur=p.word
    dx=shift*(1.-glide(t,*dur))
    v.sing('halo',1489.+dx,379,110,C,'m650',1.15,0,3,how='bloom',lead=(.041,.139,.145),a=a)
def setup(p):
    global settings,ori_face,ori_dive,ori_sky,ori_samples,org_lens,ori_titles
    settings=p
    if not globals().get('ori_face'):
        ori_face=case.portrait;ori_dive=halo.dive;ori_sky=case.sky
        ori_samples=shutter.samples;org_lens=releaser.lens;ori_titles=halo.titles
        halo.dive=old.dive=dive
        halo.titles=titles
        case.portrait=portrait
        case.sky=sky
        shutter.samples=sample
        releaser.lens=lens
def install():setup(Track())
