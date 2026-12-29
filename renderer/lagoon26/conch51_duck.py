"""Short, reversible ear and paw-braced tuck under the approaching cloth.
Apply after the original Pleats01 or Silkfold01 recipe. Same expression cue,
same eye closure, same braid, paws and real paper rail. No new drawings.
"""
from dataclasses import replace
from functools import wraps
import numpy as np
import skiff,deckhand as deck,canvasail as cloth
FIRST=9450.25
LAST=9479.72
KEYS=(.426,.428,.456,.497,.532,.553,.555,.49,.333,.118,.0)

def sc(x):
    if x<=0.:return .0
    if x>=1.:return 1.
    return x*x*x*(10.+x*(-15.+6.*x))
def bridge(n,a,b,c,d):
    return sc((n-a)/(b-a))*sc((d-n)/(d-c))

def radius(n):
    # Uniform cubic B-spline with the two tangents clamped outside the
    # free sweep. Earlier and later frames still use the original linen.
    a=int(n)
    t=n-a
    basis=((1.-t)**3,4.-6.*t*t+3.*t*t*t,1.+3.*t+3.*t*t-3.*t*t*t,t*t*t)
    q=sum(KEYS[min(len(KEYS)-1,max(0,a-9470+i))]*b for i,b in enumerate(basis))/6.
    return q*sc((n-9450.62)/(9467.6-9450.62))*sc((9479.69-n)/1.18)

def _arc(h,pt,f,k,q):
    # A very shallow, constant-length curl of lower-right cloth only.
    # k=0 is the undisturbed baseline used for all four printed glyphs.
    # The seam, view, flower and shadow all sample this same map.
    fy=np.asarray(k,float)
    fx=np.asarray(f,float)
    u=np.maximum(.0,(fy-.19)/.81)
    weight=np.clip((fx-.585)/.316,.0,1.)
    turn=q*weight*weight*(3.-2.*weight)*u
    length=cloth.H*.5*.81*u
    # Integral of the unit tangent around x, towards the viewer.
    dy=length*(np.sinc(turn/np.pi)-1.)
    dz=-.5*length*turn*np.sinc(.5*turn/np.pi)**2
    movement=np.expand_dims(dy,axis=-1)*h.view[:2,1]+np.expand_dims(dz,axis=-1)*h.view[:2,2]
    return pt+h.scale*movement

def install():
    base=deck.position
    if getattr(base,'_conch51_duck',False):return
    face=deck.sailor
    sheet=cloth.Sheet.map
    @wraps(base)
    def where(h):
        p,r,a,act=base(h)
        n=(h.u+skiff.SHEET)*60.
        if not FIRST<n<LAST:return p,r,a,act
        # The paws keep the exact two contacts on the original gunwale.
        load=bridge(n,9451.3,9463.14,9464.71+.56*3.95+1.11*.62,9479.71)
        p+=h.z*deck.unit(h.boat[3])*complex(-3.72,14.7)*load
        return p,r,a,act
    @wraps(face)
    def looking(u,a):
        cat=face(u,a)
        n=(u+skiff.SHEET)*60.
        if not FIRST<n<LAST:return cat
        t=bridge(n,9451.69,9462.52,9464.4+.46*3.95+1.03*.62,9479.16)
        look=bridge(n,9453.35,9463.19,9466.02,9478.87)
        # The leading black ear yields first. Both ears rotate at the
        # existing anchored hinges. The other follows the trailing edge.
        near=bridge(n,9450.67,9461.22,9464.25+.76*3.95,9478.8)
        far=bridge(n,9451.61,9462.41,9465.57+.88*3.95+.96*.62,9479.66)
        track=bridge(n,9450.66,9456.81,9458.75,9463.35)
        fit=bridge(n,9451.70,9463.67,9464.38,9474.32)
        release=bridge(n,9466.4,9473.76,9474.1,9479.58)
        q=cat.pose
        pose=replace(q,near=q.near-16.6*near,far=q.far-1.14*16.6*far,
            pitch=q.pitch+14.*look-4.77*track,
            yaw=q.yaw-(3.4*track+4.96*fit),
            roll=q.roll+1.73*t+.62*2.57*bridge(n,9464.3,9473.,9473.25,9479.68)-(5.86*fit-1.16*release),
            target=q.target+.064j*look+(-.334-.271j)*track+(.064-.137j)*release)
        center=cat.center+complex(-3.13,7.7)*t+(4.61*fit-1.83*release)
        return replace(cat,pose=pose,center=center)
    @wraps(sheet)
    def project(h,f,k,face=3):
        pt=sheet(h,f,k,face)
        n=(h.u+skiff.SHEET)*60.
        if not FIRST<n<LAST:return pt
        q=radius(n)
        return _arc(h,pt,f,k,q) if q>1.e-8 else pt
    where._conch51_duck=True
    deck.position=where
    deck.sailor=looking
    cloth.Sheet.map=project
