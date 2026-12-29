"""The daylight fluke turns with the same backbone as the night breach.

The surface flexes across the chord, strongest at the shaft. This is a
stylised aerial stroke, using the passive camber in Fish et al. (2006)
as reference. Append after the daylight whale. Both the photographic
negative and the original spine used for the spray are left untouched.
"""
from copy import copy
from functools import wraps
from math import cos,sin
import numpy as np
import kitecalf,whitecap26
from paper import S,mix,lerp
from voyage_whale import beta,pathxy
from shore15_breach import axle,lead,unit

BEGIN=40.257
END=42.973

def _skin(m,p,axes,angle,turn):
    def project(seq,side):
        # Run an arc of constant curvature along the first 55 units.
        # From there, carry the local tangent all the way to the tips.
        x,b,d=np.asarray(seq,dtype=float).T
        x=x-18.
        b=b*side
        s=np.clip(x,.0,55.)
        a=angle*(1.-.157*(b/175.)**2)
        u=a*(s/55.)
        aft=np.maximum(.0,x-55.)
        x=x+s*(np.sinc(u/np.pi)-1.)+aft*(np.cos(u)-1.)-d*np.sin(u)
        d=s*(.5*u*np.sinc(.5*u/np.pi)**2)+aft*np.sin(u)+d*np.cos(u)
        h=turn*(b/175.)
        b,d=b*np.cos(h)-d*np.sin(h),b*np.sin(h)+d*np.cos(h)
        return m.proj(p+np.stack([x,b,d],axis=1)@axes)
    return project

def _trim(points,amount):
    i=int(amount)
    tip=lerp(points[-i-1],points[-i-2],amount-i)
    return np.r_[points[:-i-1],tip[None]]

def pose(m):
    v=m.v
    t=v.t
    gain=S(t,BEGIN,40.775)*(1.-S(t,42.531,END))
    phase=m.clock*2.13+1.74
    p,axes=axle(m)
    # A little anticipation at the reversal keeps the fluke clear of
    # the expanding window. Do not change the actual stroke frequency.
    wave=_skin(m,p,axes,-.248*cos(phase+.183)*gain,.054*sin(phase)*gain)
    light=.814*gain*(.728+.272*sin(phase+.378))
    units=m.scale
    cut=gain*6.
    q=copy(m)
    q.lower=_trim(m.lower,cut)
    q.upper=_trim(m.upper,cut)
    q.abdomen=m.abdomen
    q.outline=pathxy(np.r_[q.upper,q.lower[::-1]],True)
    topedge,bottomedge=q.upper[-1],q.lower[-1]
    joint=wave([[54.,0.,0.]],1)[0]
    u=np.diff(wave([[0.,0.,0.],[1.,0.,0.]],1),axis=0)[0]

    # Continue the two moving stripes of the belly onto the near lobe.
    w=np.clip((m.stations+497.)/821.,0.,1.)
    band=np.clip(.293+.12*np.sin(np.pi*w*1.57)+.08*np.sin(2*np.pi*w),m.top,m.bottom)
    n=np.array([bottomedge[1]-topedge[1],topedge[0]-bottomedge[0]])
    def stripe(coords):
        seam=_trim(m.surface(coords),cut)
        slope=seam[-1]-seam[-3]
        seam[-1]+=slope*(np.dot(n,topedge-seam[-1])/np.dot(n,slope))
        return seam
    seam=stripe(band)
    deep=stripe((2.*m.bottom+band)/3.)
    mid=lerp(m.surface(np.minimum(np.maximum(m.top,.413),m.bottom))[-1],seam[-1],gain)
    f=np.linspace(.0,1.,53)
    def lobe(side):
        far=side>0
        shaft=q.upper if far else q.lower
        edge=shaft[-1]
        plus=.0 if far else gain
        lines=((88.,131.,19.),(59.,49.,12.)) if far else ((88.,117.,17.),(46.,33.,14.))
        pt,a1,a2,b,c,r,s=wave([(164.,175.,9.),(35.,71.,-8.),(-3.,94.+8.*plus,-11.),
                              (121.+11.*plus,107.-6.*plus,25.),(117.,54.,15.),*lines],side)
        t1=edge+(a1-edge)*.738
        plain=beta([edge,t1,a2,pt],f)
        shape=beta([[0.,0.,0.],[28.,55.,-8.],[-4.,99.+8.7*(not far),-9.],[164.,175.,9.]],f)
        curved=lead(shaft,wave(shape,side),24 if far else 26,33.4*units,(23.6 if far else 27.4)*units)
        outer=lerp(plain,curved,gain)
        inner=beta([pt,b,c,joint],f)
        if far:
            origin=seam[-1]+u*1.43
            split=.498*outer+.502*inner[::-1]
            knot=joint-20.*units*unit(u)
            final=lead(np.array([knot-2.*u,knot-u,knot]),split,26,27.*units,19.*units)
            shade=None
        else:
            origin=seam[-1]
            final=lead(seam,.437*outer+.563*inner[::-1],30,44.*units,33.*units)
            accent=beta([pt,.947*a2+.053*c,.84*t1+.16*joint,edge],f)[::-1]
            blue=lead(deep,.902*outer+.098*final,31,36.*units,33.*units)
            shade=lerp(accent,blue,gain)
        return outer,inner,lerp(beta([pt,r,s,origin],f)[::-1],final,gain),shade
    top,upper,width,_=lobe(1)
    lower,under,bar,shade=lobe(-1)
    def tail():
        v.path(pathxy(np.r_[top,upper,under[::-1],lower[::-1],bottomedge[None]-4.*u,topedge[None]-4.*u],True),m.mid)
        v.path(pathxy(np.r_[top,upper,under[::-1],bar[::-1],bar[0][None]-4.*u,topedge[None]-4.*u],True),m.bright)
        end=top[5]
        tangent=unit(top[3]-end)
        root=width[0]
        bridge=beta([end,end+tangent*units*13.,root-12.*units*unit(width[3]-root),root],f)
        v.path(pathxy(np.r_[top[5:],width[::-1],bridge[::-1]],True),mix(m.bright,m.mid,light))
        face=beta([root,root+(joint-root)*.35,joint-(joint-root)*.25,joint],f)
        v.path(pathxy(np.r_[upper,face[::-1],width],True),mix(m.mid,m.low,light*.96))
        v.path(pathxy(np.r_[lower,shade[::-1]],True),m.low,.0,lerp(.763,.37,gain))
        d=unit(.5*(upper[-7]+under[-7])-joint)
        side=np.array([-d[1],d[0]])*m.stroke*.456
        crease=lerp(mid,joint-14.*units*d,gain)
        v.path(pathxy(np.array([joint-side,joint+side,crease]),True),m.ink)
        v.path(pathxy(np.r_[top,upper,under[::-1],lower[::-1]]),m.ink,m.stroke*.877)
    q.tail=tail
    return q

def install():
    original=kitecalf.Calf.draw
    if getattr(original,'_shore61',False):return
    before=whitecap26.trains
    @wraps(original)
    def swim(m):
        if type(m) is not kitecalf.Calf or not BEGIN<m.v.t<END:return original(m)
        original(pose(m))
        return m
    @wraps(before)
    def wake(t,m):
        for i,j,x,y,r,a in before(t,m):
            if (i,j)==(3,1) and type(m) is kitecalf.Calf and BEGIN<t<END:
                # One existing bubble goes with the outgoing current.
                # No change in its start, diameter or fade.
                u=S(t,41.908,42.358)*m.scale
                x+=19.8*u
                y+=45.*u
            yield i,j,x,y,r,a
    swim._shore61=True
    kitecalf.Calf.draw=swim
    whitecap26.trains=wake
