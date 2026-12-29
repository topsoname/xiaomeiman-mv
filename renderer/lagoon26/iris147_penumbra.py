"""N • keep the near point of the lid as the window retreats into her face.

Append after the existing Packet55_22 and Packet55_23 plates. At 60 Hz the
daytime close-up contributes from frames 3090 to 3116 inclusive. The clock,
blinks and all world-space eye and camera keys belong to the base plate.
"""
from contextvars import ContextVar
from functools import wraps
from math import cos, radians, sin

import numpy as np
import shutter
import viewline as eye


def _amount(n):
    return eye.S(n,3089.78,3099.12)*(1.-eye.S(n,3103.87,3116.44))


class _Point:
    """The 131-sample upper and 155-sample lower pen meet on one bevel."""
    def __init__(self,v,weight,z):
        self.v=v
        self.weight=weight
        self.z=z

    def __getattr__(self,key):
        return getattr(self.v,key)

    def poly(self,pts,c,sw=0.,a=1.,close=False):
        if c==eye.N and len(pts) in (262,310):
            size=len(pts)//2
            upper=size==131
            outer=np.array(pts[:size])
            inner=np.array(pts[size:][::-1])
            delta=outer-inner
            t=np.linspace(0.,1.,size)
            # Carry a little ink around the fast turn. Fall back to the
            # original taper before the iris and the three lower lashes.
            reach=.356 if upper else .356+.065
            tail=np.clip((reach-t)/(reach-.057),0.,1.)
            nib=np.minimum(t/.010,1.)**.82*(tail**2*(3.-2.*tail))
            pressure=(1.28 if upper else 1.18)*self.weight*nib/self.z
            unit=np.maximum(np.linalg.norm(delta,axis=1),.01)
            offset=(pressure/unit)[:,None]*delta
            inner-=offset
            outer+=offset
            # The two strokes meet on opposite sides of the same tip.
            # Overlap by a fraction of a display pixel for edge coverage.
            start=np.asarray(pts[0])
            side=1. if upper else -1.
            axis=np.array([1.,-.063])*side
            half=2.45*(.765+.235*self.z)/self.z
            fall=np.linalg.norm(.5*(inner+outer)-start,axis=1)*self.z
            weight=np.clip(1.-fall/5.6,0.,1.)**1.4*self.weight
            weight[0]=self.weight
            for edge,sign in ((outer,-1.),(inner,1.)):
                target=start+axis*half*sign+np.array([0.,.38/self.z*side])
                edge+=(target-edge[0])*weight[:,None]
            pts=np.concatenate((outer,inner[::-1]))
        return self.v.poly(pts,c,sw,a,close)


def install():
    draw=eye.makesmile
    if getattr(draw,'_iris147',False):
        return
    base=shutter.samples
    # Observe the existing symmetric exposure, without changing the number
    # of samples, their times, or any other layer's integration interval.
    gate=ContextVar('iris147_window',default=None)

    @wraps(base)
    def samples(t):
        count,span=base(t)
        gate.set((t,count,span) if 3089.78<60.*t<3116.44 and count>1 and span>0. else None)
        return count,span

    @wraps(draw)
    def cel(v,t,d):
        n=t*60.
        if not 3089.78<n<3116.44:
            return draw(v,t,d)
        request=gate.get()
        if request is None:
            return draw(v,t,d)
        center,count,span=request
        # Direct single-frame previews at other times are not exposures.
        sample=(n-center*60.)*count/span+.5*(count-1)
        if not -.000001<=sample<=count-1+.000001 or abs(sample-round(sample))>1e-6:
            return draw(v,t,d)
        x0,y0,z0,_,k0=eye.flow(d,t)
        pen=_Point(v,_amount(n),z0)
        if t==center:
            return draw(pen,t,d)
        # A shorter, centered shutter for the eye cel's camera only. The
        # water, blink, glint and hand continue on their own exact clocks.
        shift=_amount(center*60.)*(1.-.696)
        u=t+shift*(center-t)
        x1,y1,z1,_,k1=eye.flow(d,u)
        a=eye.case(t)[3]*k0
        turn=eye.case(u)[3]*k1-a
        c,s=cos(radians(a)),sin(radians(a))
        dx,dy=(x1-x0)/z0,(y1-y0)/z0
        with v.at(c*dx+s*dy,c*dy-s*dx,z1/z0,turn):
            return draw(pen,t,d)

    cel._iris147=True
    shutter.samples=samples
    eye.makesmile=cel
