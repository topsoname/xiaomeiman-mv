"""Let the sleeping calf be legible while the sweet is still on its stick.

Append to DawnFluke61_01 and DawnFluke61_02. The birth cel borrows the
puff contour, meridians, fluke surfaces and ink of #61. Only that cel
is re-timed. The hand, flight path, string, words and eye-opening are
all evaluated at scene time.
"""
from copy import copy

import numpy as np
import butterfluke61 as m
import sugarloft as loft
from paper import S

MARK=41
PATCH=m.patch


def arc(f,a,b,c):
    return S(f,a,b)*S(f,c,b)


def mellow(f,lag=.0):
    return arc(f,2347.32+lag,2355.06+lag,2368.04+.31*lag)


def taper(x):
    u=np.clip(x,0.,1.)
    return u*u*(3.-2.*u)


def bloom(t,w):
    f=t*60.
    d,j,a,q,pos,axis=m.form(t,w,MARK)
    if not 2347.27<f<2368.6:
        return d,j,a,q,pos,axis

    cap,_=m.tuft()
    cloud=pos+np.r_[cap[:j+1],cap[j:],cap[:1]]*axis
    delta=m.contour(w)-cloud
    frac=np.r_[np.linspace(0.,1.,j+1),np.linspace(1.,0.,len(d)-j-1)]
    hinge=.5*(delta[j]+delta[j+1])

    # Draw the right puff inward before it unfolds, leaving room for
    # the next character. Keep the left cheek soft rather than pointed.
    tip=.807*S(f,2347.38,2355.49)*S(f,2368.41,2355.51)*(1.-q)
    d+=(delta-hinge)*taper((frac-.74)/.26)*tip
    d-=mellow(f,.61)*(40.+5.2j)*taper((frac-.578)/.422)
    q+=tip
    d+=(delta-delta[0])*(.413*mellow(f)*taper((.677-frac)/.521))

    # Match both tangents at the saddle. The two projected lobes begin
    # at this same pair of endpoints, with a little thickness under load.
    depth=mellow(f,-.03)
    for i,end,length in [(1,j,115),(-1,j+1,109)]:
        block=end-i*np.arange(length,-1,-1)
        p=d[block[0]]
        pin=d[end]
        tip0=pin-1j*i*1.2*7.35*q
        direction=d[block[0]+3*i]-d[block[0]-3*i]
        h1=p+direction*.362*abs(p-pin)/max(.1,abs(direction))
        h2=tip0-(28.+8j*i)
        u=np.linspace(0.,1.,len(block))
        shape=p*(1.-u)**3+3*h1*u*(1.-u)**2+3*h2*u**2*(1.-u)+tip0*u**3
        d[block]+=(shape-d[block])*depth
    swell=S(f,2347.398,2358.07)*S(f,2368.28,2358.10)
    d-=42.*(1.+.163j)*swell*taper((.89-frac)/.8)
    return d,j,a,q,pos,axis


def sleeve(f,i,k):
    orig,glow=PATCH(f,i,k)
    if k!=(MARK-10)%3 or m.pick!=MARK or not 2347.3<f<2368.6:
        return orig,glow
    # Roll the leading surface gently. The far lobe follows one frame
    # later; leave the original bank, perspective and glint in place.
    depth=1.19*mellow(f,0. if i==1 else .91)
    if depth<=0:
        return orig,glow
    delta=np.array([[4.,23.,-.14*orig[0,2]],[-6.,15.,-1.],[-7.,39.,-3.],
                    [14.,-13.,-2.],[12.,-8.,-.5],[3.,11.,0.],[2.,3.,0.]])
    return orig+depth*delta,glow


def blades(g,f):
    q=mellow(f)
    if not q:
        return m.two(g,f,MARK)
    fl=copy(g)
    fl.upper=g.upper.copy()
    fl.lower=g.lower.copy()
    d=mellow(f,-.03)*1.2*7.35
    fl.upper[-1,1]-=d
    fl.lower[-1,1]+=d
    fl.stroke=g.stroke*(1.+q*.36)
    fl.ink=m.mix(g.ink,0xff192948,.5*q)
    fl.mid=m.mix(g.mid,0xffffcd99,.54*q)
    fl.low=m.mix(g.low,0xffe6af81,.37*q)
    return m.two(fl,f,MARK)


def rimpath(d):
    return m.pathxy(np.stack((d.real,d.imag),1),True)


def draw(v,t,w):
    f=t*60.
    d,j,a,q,pos,axis=bloom(t,w)
    rim=rimpath(d)
    inks=m.lerp(abs(axis)*5.13,w.stroke,a)
    g=m.silk(w,d,j)
    # The dorsal and pectoral fins keep their original clock, placement
    # and bank. They arrive only after the silhouette reads.
    me=S(t,39.174+.098,39.731-.063)
    fin=me+.075*m.e(f,2353.82,2363.1,2375.77)
    if q>0.:
        x,y=.5*(w.upper[-1]+w.lower[-1])
        joint=.5*(d[j]+d[j+1])
        with v.at(*m.xy(joint),q):
            v.c.translate(-x,-y)
            fl=copy(w)
            step=m.e(f,2348.,2355.3,2368.1)
            fl.bright=m.mix(w.bright,m.cotton.FROST,step)
            fl.mid=m.mix(w.mid,0xffffd5aa,.467*step)
            fl.low=m.mix(w.low,0xfffcb677,.42*step)
            fl.stroke=w.stroke+min(8.4,.876/max(.01,q))*step
            fl.ink=m.mix(w.ink,0xff967453,(1.-S(f,2350.,2358.24))*.58)
            m.blend(v,S(f,2348.06,2352.12),lambda v:blades(fl,f))
        if fin>.001:
            with v.at(*g.skin(-121.,.12),fin):
                v.c.translate(*(-w.skin(-121.,.12)))
                w.fin(1)
            z=m.dorsal(w);pivot=z[0]
            m.bounded(v,pivot+(z-pivot)*me,w.bright,w.ink,w.stroke*me)
    v.path(rim,m.mix(m.cotton.FROST,m.C,a))
    skin=m.coating(t-3.95*arc(f,2349.1,2360.46,2369.87)/60.)
    with v.at():
        v.clipshape(rim)
        with v.at(*m.xy(pos),abs(axis),m.degrees(m.phase(axis))):
            m.candy.tuft(v,skin)
        m.gleam(v,d,a,abs(axis),w.scale,t)
    m.candy.trim(v,rim,skin*(1.-S(t,39.239,39.597)))
    # Fade the hand-drawn seams within the yielding outer lip. Leaving
    # them in the old sugar coordinates exposes a grey hook in the air.
    if f<2353.25:
        with v.at():
            lip=pos+(d-pos)*(1.+.096*S(f,2350.1,2347.29))
            v.clipshape(rimpath(lip))
            with v.at(*m.xy(pos),abs(axis),m.degrees(m.phase(axis))):
                v.c.translate(*(-m.cotton.CENTER))
                m.cotton.folds(v,(1.-S(t,39.174-.054,39.174+.077))*(1.-S(f,2347.98,2353.24)))
    with v.at():
        v.clipshape(rim)
        # The eye stays shut. Increase the line-gap too while the
        # head is round, then let #61 handle the original awakening.
        mouth=copy(g)
        mouth.stroke*=1.+.31*mellow(f,.42)
        m.grin(mouth,f+8.89*S(f,2371.9,2356.45),MARK)
        m.blend(v,S(t,39.345,39.585),lambda v:g.abdomen())
        force=S(f,2347.43,2354.31)
        if f<2359.56:
            x,y=g.skin(-257.,.009)
            with v.at(x,y,1.+ .427*S(f,2359.56,2354.36)):
                v.c.translate(-x,-y)
                m.blend(v,force,lambda v:g.eye())
        else:
            m.blend(v,force,lambda v:g.eye())
    curve=np.r_[d[:j+1][::-1],d[j+1:][::-1]]
    v.path(m.pathxy(np.stack((curve.real,curve.imag),1)),m.N,inks)
    if fin>.001:
        bank=.12+.226*(1.-S(f,2358.1,2372.21))
        with v.at(*g.skin(-121.,bank),fin):
            v.c.translate(*(-w.skin(-121.,bank)))
            arm=copy(w)
            s=1.-S(f,2357.45,2371.49)
            arm.mid=m.mix(w.mid,0xffffdba7,s)
            arm.bright=m.mix(w.bright,m.cotton.FROST,s)
            arm.low=m.mix(w.low,0xfffcb677,s)
            arm.ink=m.mix(w.ink,0xffb58464,(1.-S(f,2356.36,2368.18))*.746)
            arm.stroke=w.stroke+min(3.4,.767/max(.001,fin))*s
            m.blend(v,S(f,2356.15,2363.08),lambda v:arm.fin(-1))


def install():
    previous=loft.drawcalf
    if getattr(previous,'_marsh239',False):
        return
    if m.pick!=MARK or previous is not m.draw:
        raise RuntimeError('marsh239_pass requires the butterfluke61 birth cel')
    def live(v,t,w):
        if not 2347.27<t*60.<2370. or m.pick!=MARK:
            return previous(v,t,w)
        return draw(v,t,w)
    live._marsh239=True
    m.patch=sleeve
    loft.drawcalf=live
