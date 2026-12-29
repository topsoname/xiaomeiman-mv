"""Release the taffy after the two pads part. Append to the Nougat03 stack.

The index, thumb, light rim and cel shadow read the same solved contour.
The little fold lives in the existing outline and retains its signed area.
"""
from math import atan2,degrees
import numpy as np
import marzipan39 as rear
import noon26_shadow as load
import sugargrip as hand
from paper import S


def _phase(f,a,b,c,d):
    return S(f,a,b)*(1.-S(f,c,d))


class _Yield(load.Load):
    def __init__(self,n):
        super().__init__(n)
        self.release=2228.2<n<2245.95
        if self.release:
            # Keep the original contact trough a little longer under the pads.
            self.unroll=1.-S(n,2233.4,2240.7)

    def outline(self,source,t):
        if self.p is not None:
            return self.p
        p=super().outline(source,t)
        w=_phase(self.n,2228.2,2236.,2237.72,2242.9)
        if not w:
            return p
        # Retain a little pressure in the first scallop near the index.
        # Its lower lip rounds back into the original edge after release.
        area=load._area2(p)
        z=((p-p[14])**2).sum(axis=1)/(36.5**2)
        local=7.8*w*np.exp(-.5*z)*(1.-.22*z)
        p[:,0]=p[:,0]*(1.-.042*w)+local
        p[:,1]+=(p[:,1]+26.)*(area/load._area2(p)-1.)
        return p

    def pose(self,source,t):
        actor=super().pose(source,t)
        if not self.release:
            return actor
        # Ease off the far pad first. Open the near finger just enough
        # that its rounded pad cannot pick up the next lobe on its way out.
        f=self.n
        thumb=24.6*_phase(f,2232.95,2238.7,2240.1,2245.9)
        index=38.5*_phase(f,2235.48,2240.35,2240.65,2245.95)
        for side,c,travel,lengths,scale in (
                (-1,actor.i,index,(197.,120.,79.),1./31.),
                (1,actor.j,thumb,(186.,118.,96.),.48/13.)):
            if not travel:
                continue
            q=travel*scale
            d=c[3]-c[2]
            angle=degrees(atan2(d[1],d[0]))-side*4.1*q
            tip=c[3]+np.array((side*travel,4.4*q))
            c[:]=hand.bend(c[0],tip,*lengths,angle,side)
        return actor


def install():
    if load.Load is _Yield:
        return
    if load.Load is not _Yield.__base__ or not getattr(hand,'_hush39',False):
        raise RuntimeError('Append taffy292_pass after noon26_shadow and floss39 on Nougat03')
    previous=rear.digit

    def digit(actor,i=2):
        p,r=previous(actor,i)
        ctx=load.phase.get()
        if not isinstance(ctx,_Yield) or not ctx.release:
            return p,r
        # These fingers stay behind the tuft. Let the ring finger tuck a
        # little further into the palm, clearing the last scallop in time.
        q=_phase(ctx.n,2232.55+.4*i,2238.35+.29*i,2240.1,2245.65)
        if not q:
            return p,r
        hinge=complex(40.,-112.) if i!=2 else complex(76.,-108.)
        rot=r*rear.turn(2.8*q)
        point=p+(r-rot)*hinge-1j*(12.4,23.6,4.4)[i]*q
        return point,rot

    load.Load=_Yield
    rear.digit=digit
