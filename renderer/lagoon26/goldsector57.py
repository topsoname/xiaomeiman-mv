"""One animation for the glass, projected cone, rolling deck and lit windows.
The Blender world carries the lamp head. A telecentric footprint would miss
the front windows, so the two edges are projected independently per frame.
Install after shoal6_cut and harborsigns28.
"""
from paper import *
from math import tan, atan2, degrees
import numpy as np
from pathlib import Path
from functools import lru_cache
import hashlib
import harborsigns28 as port,shoal6_cut as lamps
from shoal6_cut import GILT,tint,pool
pick=2
root=Path(__file__).parent
beam=root/'blender'/'HarbourEye03-beam.npz'
def check(file,key):
    if hashlib.sha256(file.read_bytes()).hexdigest()!=key:
        raise RuntimeError('Harbour camera cache mismatch: '+file.name)
def smooth(q):
    q=np.clip(q,0.,1.)
    return q*q*(3.-2.*q)
@lru_cache(None)
def fields():
    check(beam,'d5d6420d00237e7e308fa753ddcfdb84423607d0baa3c7f81a4a2338ebd38db1')
    with np.load(beam) as q:
        T,local,film,scale,cone,hits=[q[k] for k in ('T','Local','Film','Scale','Cone','Hits')]
    if np.max(abs(T*240.-np.arange(len(T))-46164.))>1e-6:raise RuntimeError('playback rate')
    # First contact, not just the tangent to a screen-space trapezoid.
    r=hits[:,1:,2]
    if r.min(0).max()>.225:raise RuntimeError('lamp misses cabin')
    # In this story the ferry lights up for the night. Windows keep their
    # light after the passing beam has ceased to light the paint.
    vals=[smooth((hits[:,1:,0]+.88)/1.30),
          np.maximum.accumulate(smooth((1.-r)/.767),axis=0),
          np.maximum.accumulate(smooth((.84-r)/.61),axis=0)]
    return np.column_stack((local,film,scale,cone,*vals))
@lru_cache(1024)
def sample(t):
    s=240.*t-46164.
    i=int(s)
    d=s-i
    a,b,c,e=fields()[i-1:i+3]
    xyz=b+.5*d*((c-a)+d*(2.*a-5.*b+4.*c-e+d*(3.*(b-c)+e-a)))
    # A monotonic response avoids pre-echo at the rim and preserves
    # the brightness of lit lamps through the final sub-exposure.
    h0,h1,h2=(b-a)[9:],(c-b)[9:],(e-c)[9:]
    def slope(r,s):
        return np.divide(2.*r*s,r+s,out=np.zeros_like(r),where=(r*s)>0.)
    xyz[9:]=b[9:]+h1*d*d*(3.-2.*d)+d*(1.-d)*((1.-d)*slope(h0,h1)-d*slope(h1,h2))
    return xyz
def wedge(cx,cy,axis,lo,hi,inks,layers):
    # A sweep gradient rather than parallel bands across the far end.
    p=[(axis+degrees(q*(hi if q>=0 else -lo)))/360. for q in layers]
    if not 0.<p[0]<p[-1]<1.:raise ValueError(axis)
    return sk.GradientShader.MakeSweep(cx,cy,[inks[0],*inks,inks[-1]],[0.,*p,1.])
previous=port.lightbeam
def light(v,t):
    if not pick or not lamps.A<=t<193.451:return previous(v,t)
    a=lamps.sweep(t)
    if a<=.001:return
    x,y,_,_,_,ang,lo,hi,edge=sample(t)[:9]
    # Reverse the drawing axes so the cut in the angle gradient lies
    # behind the lamp. No alpha discontinuity at the centre of the beam.
    with v.at(x,y,1.,ang-180.):
        p=sk.Paint(pm(WH))
        base=[(.587,.254,.131),(.692,.32,.176),(.812,.389,.178)][pick-1]
        colors=[tint(c,k*a) for c,k in zip((GILT,GILT,P,P),(*base,0.))]
        shaft=sk.GradientShader.MakeLinear([(0.,0.),(-447.,0.)],colors,[0.,.253,.664,1.])
        if pick!=1:
            curve=[0.,.57,.85,1.,.85,.57,0.] if pick==2 else [0.,.32,.67,1.,.67,.32,0.]
            e=1.-edge
            mask=wedge(0.,0.,180.,lo,hi,[tint(WH,w)for w in curve],
                       [-1.,-.816,-e,0.,e,.816,1.])
            shaft=sk.Shaders.Blend(sk.BlendMode.kDstIn,shaft,mask)
        p.setShader(shaft)
        d=3. if pick==1 else .62
        v.c.drawPath(shape((-1.,d),(-447.,d-447.*tan(lo)),(-447.,-d-447.*tan(hi)),(-1.,-d),()),p)
        pool(v,0.,0.,45.,45.,GILT,.59*a)
        v.oval(.0,.0,10.8,7.31,C,.765*a)
class Keeper(lamps.Mail):
    def __init__(self,t,yaw,tilt):
        super().__init__(t,yaw,tilt)
        self.gate=pick and lamps.A<=t<193.451
        if not self.gate:return
        vals=sample(t)
        _,_,cx,cy,self.factor,ang,self.lo,self.hi,self.fade=vals[:9]
        self.source=complex(cx,cy)
        self.along=lamps.sf.turn(ang)
        self.normal=1j*self.along
        self.center=(self.source-self.shift)/self.rotate
        self.axis=ang-degrees(atan2(self.rotate.imag,self.rotate.real))
        intensity=vals[9+12*(pick-1):9+12*pick]
        self.windows=[(r,j,p,max(0.,min(1.,float(k))))for (r,j,p,_),k in zip(self.windows,intensity)]
    def coat(self,v,path,c):
        if not self.gate or self.lit<=.003:return super().coat(v,path,c)
        if c not in self.inks:
            dusk,hit=lamps.FACETS[c]
            base=mix(c,dusk,self.night)
            p=sk.Paint(pm(base))
            factors=(0.,.42,.847,1.,.847,.42,0.)
            inks=[mix(base,hit,self.lit*k)for k in factors]
            b=1.-self.fade
            p.setShader(wedge(self.center.real,self.center.imag,self.axis,self.lo,self.hi,
                             inks,[-1.,-.733,-b,0.,b,.733,1.]))
            self.inks[c]=p
        v.c.drawPath(path,self.inks[c])
def install():
    lamps.Mail=Keeper
    port.lightbeam=light
