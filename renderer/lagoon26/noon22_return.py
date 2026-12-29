"""Moonjar01. Continue the moon's reflection through the water meniscus.

The cue at the lip and all airborne paths are those of the original jar.
Install after nightquay + harbor6_cut + bay7_moon.
"""
from functools import wraps
import numpy as np
from paper import C, P, S, event, mix, polygon
from relay import pool
import starwell as jar
import jarcamera as camera

FIRST = jar.SEND[0] - .284
LAST = jar.SEND[0] - .063
FLOOR = 16.6
TINT = .652
REPLY = .61


def tangent(path):
    # Match the full, moving projection, including how the jar rolls.
    def p(t):
        return path(camera.camera(t,3),jar.SEND[0],3,0.,0,.284)
    end = p(LAST)
    h = .00001
    speed = (p(LAST+h)-p(LAST-h))/(2.*h)
    return end - speed*((LAST-FIRST)/3.), end


def point(q, control, end):
    # Leave the water with zero relative velocity. The lens is already
    # pulling up and to the right. Both handles therefore start together.
    u = (q.t-FIRST)/(LAST-FIRST)
    start = np.array([0.,q.m.h])
    v = 1.-u
    return start*v*v*(1.+2.*u) + 3.*control*v*u*u + end*u**3


def mark(t):
    # Keep the slope of the original shrinking splash before opening back
    # out to the same size and speed as the leading light at the neck.
    dt = t-FIRST
    p = (FIRST-jar.CATCH-.119)/(.33-.119)
    initial = 56.*(1.-S(p))
    rate = 56.*6.*p*(1.-p)/(.33-.119)
    bottom = 2.*(initial-FLOOR)/rate
    r = FLOOR+(initial-FLOOR)*max(.0,1.-dt/bottom)**2
    r += (21.4-FLOOR)*S(t,FIRST+bottom,LAST)
    r += 9.3*event(t-jar.SEND[0],-.128,.31)
    a = S(t,FIRST,LAST)
    tilt = -17.+(jar.CATCH-jar.START)*51.+31.*S(t-jar.CATCH,.0,.291)
    theta = tilt*(1.-a)+(180.+92.*(t-jar.AT))*a
    return r,theta,1.07+.09*a


class Surface:
    def __init__(self,v):
        self.v = v
    def __getattr__(self,name):
        return getattr(self.v,name)
    def star(self,x,y,*a,**kw):
        # Only the two nested strokes at the exact centre change hands.
        if x!=0.:
            return self.v.star(x,y,*a,**kw)


class Leader(Surface):
    def __init__(self,v,q):
        super().__init__(v)
        self.t = q.t
        self.origin = jar.outpath(q,jar.SEND[0],3,.0,0,.284)
    def matches(self,x,y):
        return x==self.origin[0] and y==self.origin[1]
    def star(self,x,y,*a,**kw):
        if not self.matches(x,y):
            return self.v.star(x,y,*a,**kw)
        r,theta,ratio = mark(self.t)
        f = S(self.t,FIRST+.001,FIRST+.136)
        hue = mix(P,0xfff19640,TINT*event(self.t,FIRST,.133))
        self.v.star(x,y,r,hue,1.,theta,ratio)
        self.v.star(x,y,.574*r,C,1.-f,theta,ratio)
        self.v.dot(x,y,.193*r,C,f)
    def dot(self,x,y,*a,**kw):
        if not self.matches(x,y):
            return self.v.dot(x,y,*a,**kw)


def install():
    old = camera.rings
    if getattr(old,'_noon22',False):
        return
    flight, path, gift = jar.exhale, jar.outpath, jar.drift
    curve = tangent(path)

    @wraps(old)
    def rings(v,q):
        return old(Surface(v) if FIRST<q.t<LAST else v,q)

    @wraps(flight)
    def release(v,q):
        if q.push is not None and FIRST<q.t<LAST:
            return flight(Leader(v,q),q)
        return flight(v,q)

    @wraps(path)
    def rise(q,when,i,lag,seed,span=.29):
        if seed==0 and lag==0. and i==3 and when==jar.SEND[0] and q.push is not None and FIRST<q.t<LAST:
            return point(q,*curve)
        return path(q,when,i,lag,seed,span)

    @wraps(gift)
    def answer(v,m,t,i,x,y,r,a=1.):
        # The last drop collected by day is still just beneath the surface
        # on the left. Dip slightly as the first ring reaches that point.
        if i==5 and REPLY and 130.945<v.t<131.325:
            pulse = REPLY*event(v.t,130.945,.38)
            down = REPLY*event(v.t,130.945,.198)
            up = REPLY*event(v.t,131.081,.244)
            r *= 1.-.13*down+.053*up
            y += 6.8*down-2.9*up
            with v.at():
                v.clipshape(polygon(m.silhouette(jar.INNER+3.)))
                pool(v,x,y,1.96*r,1.59*r,P,.397*pulse)
        return gift(v,m,t,i,x,y,r,a)

    rings._noon22=True
    camera.rings = rings
    jar.exhale, jar.outpath, jar.drift = release, rise, answer
