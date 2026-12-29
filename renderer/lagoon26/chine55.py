"""Re-use the same moving hull contact across all three views of the bay."""
from pathlib import Path
from functools import lru_cache
import hashlib,numpy as np
from math import cos,sin,radians
import lightskipper as ferry
from paper import S,polygon
sha=lambda x:hashlib.sha256(x.read_bytes()).hexdigest()
@lru_cache(None)
def rig():
    here=Path(__file__).parent
    d=here/'blender'
    src=d/'PacketBoat02-chine.npz'
    assert sha(src)=='398bf8bc94507787ca8f4eb6188dc33d3af29b118d9a6d07d4fc30148020e5d7'
    with np.load(src)as a:
        assert np.max(a['error']) < 0.001
        return [a[k]for k in ('U','W','M','P','R','B','Z','V')]
def tween(a,i,v):
    A,B,C,D=a[i-1:i+3]
    return B+.5*v*((C-A)+v*(2.*A-5.*B+4.*C-D+v*(3.*(B-C)+D-A)))
def project(w,p):
    p=p@w[:,:3].T+w[:,3]
    return p[...,:2]*[400.,-225.]/p[...,3:]
def near(q,extra=0):
    # Follow the near-side generators of the hull. The extrema cross
    # the seam of the deck curve as pitch and heave change.
    a=int(q[:,0].argmax())
    b=int(q[:,0].argmin())
    if a>b:a-=len(q)
    return q[np.arange(b+extra,a-1-extra,-1)%len(q)]
class Well:
    def __init__(self,u):
        U,W,M,P,R,B,Z,V=rig()
        f=(u-U[0])/(U[1]-U[0])
        i=int(f)
        if not 1<=i<len(U)-2:raise ValueError((u,f))
        self.u=u;self.t=(u-.122)/.381
        sample=lambda A:tween(A,i,f-i)
        self.w=sample(W)
        self.m=sample(M)
        self.shift=sample(V)
        self.height=sample(Z)
        self.points=sample(P)
        self.wet=project(self.w,self.points)
        self.water=near(self.wet)
        self.stern=self.water[0];self.bow=self.water[-1]
        self.rail=near(project(self.w,R@self.m.T))
        self.low=near(project(self.w,B@self.m.T))
        self.roll=2.48*cos(4.72*u+.163)-.814*sin(1.782*u)
        self.yaw=21.-17.4*S(u,0.,3.4)
        self.boat=ferry.Board(191.38+.45*u,self.yaw,7.21+.775*cos(3.1*u))
        self.bx=self.wet[:,0].argmax();self.sx=self.wet[:,0].argmin()
    def y(self,x):
        return np.interp(x,self.water[:,0],self.water[:,1])
    def z(self,x,y):
        a=np.clip((x+28.)*2,.0,81.999)
        b=np.clip((y+10.)*2,.0,39.999)
        i=a.astype(int);j=b.astype(int)
        h=a-i;k=b-j
        s=self.height
        return ((1.-h)*s[j,i]+h*s[j,i+1])*(1.-k)+((1.-h)*s[j+1,i]+h*s[j+1,i+1])*k
    def on_waves(self,x,y,h=.0):
        x,y=np.broadcast_arrays(x,y)
        return project(self.w,np.stack([x,y,self.z(x,y)+h],axis=-1))
    def hull(self,v):
        l,a=self.stern;r,b=self.bow
        # A soft continuation of the tangent outside the hull cuts the
        # deeper afterbody without clipping the projecting bow rail.
        gate=polygon([(-132.,-165.),(-132.,a),*self.water,(132.,b),(132.,-165.)])
        with v.at():
            v.clipshape(gate)
            keel=np.concatenate((self.low,self.water[::-1]))
            v.poly(keel,ferry.ATLANTIC,1.05,1.,True)
            v.poly(keel,ferry.ATLANTIC,.0,1.,True)
            with v.at(.0,1.26,1.,self.roll):self.boat.draw(v)
        v.poly(self.water,ferry.ATLANTIC,2.17)
