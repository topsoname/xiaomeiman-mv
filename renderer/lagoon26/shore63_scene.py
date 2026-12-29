"""The cat's footfalls share one shallow depression in the existing waterline.

Append after stepfoam34 on Reedwake01, 02 and 03. The planted positions
and the six arrivals still come from the shot. No additional draw pass.
"""
from dataclasses import replace
from functools import lru_cache, wraps
from math import exp, atan2, degrees
import sys

import score6_scene as scene
import score6_wake as wake
import score6_cat as dash
import noon13_stride as stride
import stepfoam34 as sea

step = stride.ramp
bell = stride.bell


def _amount(t):
    return step(t,101.716,101.873)*step(t,104.194,103.923)


@lru_cache(48)
def _response(t):
    terms=[]
    def push(x,width,height):
        if abs(height)>.0001:
            terms.append((x,1./width,height))

    for i,(touch,x) in enumerate(sea.LAND):
        d=t-touch
        if not .0<d<.774:
            continue
        k=sea.KICK[i]*(1.-.093*i/6.)
        # Loading passes from the first pair of pads to the second.
        # They share an impression rather than make four short taps.
        u=step(d,.029,.223)
        center=x+5.+15.*step(d,.0,.098)+13.*u
        load=bell(d,.0,.084,.241)+.88*bell(d,.090,.218,.354)
        push(center,94.*(.814+.186*u),9.25*load*k)
        push(center-14.,94.*(.72+.37*u),-3.36*k*bell(d,.313,.409,.643))

        # Both shoulders of the displaced water broaden and subside.
        # Use the projected travel of the existing first ripple, with
        # the larger return running left in the direction of the swell.
        radius=128.*(d/.701)*(1.476-.476*d/.701)
        life=step(d,.006,.129)*step(d,.774,.209)
        width=94.*(.449+.372*d)
        push(x-49.-radius*.86,width,-4.46*k*life)
        push(x+85.+radius*.86,width,-4.46*k*life*(1.-.824))
    return tuple(terms)


def _disturbance(x,t,offset=.0):
    for p,r,h in _response(t):
        d=(x-p)*r
        if abs(d)<4.:
            offset+=h*exp(-d*d)
    return offset


class _Shoulders:
    """Soften and slightly delay the transfer through the forelegs."""
    def __init__(self,m):
        self.sea=m
        self.t=m.t
        self.u=m.u

    def rail(self,x):
        y=self.sea.rail(x)
        swell=scene.Base.rail(self.sea,x)-wake.lift(x,self.u,self.sea.adjust)
        late=_disturbance(x,self.t-.025)
        return y+_amount(self.t)*(.53*(swell-y)+.243*late)


def _slope(body,x):
    return degrees(atan2(body.rail(x+1.)-body.rail(x-1.),2.))


def install():
    before=scene.Stage.rail
    run=stride.sprint
    if getattr(before,'_shore63',False):
        return

    @wraps(before)
    def surface(m,x):
        y=before(m,x)
        mix=_amount(m.t)
        if not mix:
            return y
        # Remove the old, instant indentation once, preserving the base
        # travelling curve. Shadow, reflection and spray all sample this rail.
        offset=.0
        for p,h in m.trail:
            offset-=h*exp(-((x-p)/49.)**2)
        return y+mix*_disturbance(x,m.t,offset)

    @wraps(run)
    def crossing(m):
        if not _amount(m.t):
            return run(m)
        torso=_Shoulders(m)
        r,q=dash.sprint(torso)
        k=stride.envelope(m.t)
        s=stride.support(torso,r,q,k)

        def contact(p):
            # The wrist takes the remaining travel. Follow the true
            # tangent at the original world mark, not the trunk's tilt.
            x=p.contact[0]
            p=replace(p,tilt=p.tilt+_slope(m,x)-_slope(torso,x))
            return stride.solve(m,r,s,p,k)

        return replace(s,paws=tuple(map(contact,s.paws))),q

    surface._shore63=True
    scene.Stage.rail=surface
    stride.sprint=crossing
    # The middle reel samples the hip trajectory for the flexible tail.
    swish=sys.modules.get('noon31_swish')
    if swish is not None:
        swish.frames.cache_clear()
        swish.delta.cache_clear()
