"""Let the stitch skim the sea and lift the paper from the same point.

Append after oa_scene, on SunSail02 only. No new element is drawn. The
existing two-link swing, printed shade and submerged glint keep their cues.
"""
from copy import copy
from functools import wraps
from math import atan2, degrees, sqrt, tan
import foreshore as lamps
import oa_lantern as light
from paper import S

# Position and velocity are specified at 60 Hz, including shutter fractions.
START = 9577.62
CATCH = 9602.76

def _course(make):
    """A C2 spline clamped to the travelling thread's actual position and speed."""
    t = CATCH / 60.
    end = make(t, 0).star
    vel = (make(t+.02/60., 0).star - make(t-.02/60., 0).star) / .04
    first = 783.+445j
    rim = 783.+666j
    low = 610.+782j
    a, b = 9587.80, 9595.95
    h, k, r = 1./(a-START), 1./(b-a), 1./(CATCH-b)
    A, B = 2.*(h+k), 2.*(k+r)
    p = 3.*((rim-first)*h*h + (low-rim)*k*k)
    q = 3.*((low-rim)*k*k + (end-low)*r*r) - r*vel
    det = A*B - k*k
    va, vb = (B*p-k*q)/det, (A*q-k*p)/det
    return ((START,first,0j), (a,rim,va), (b,low,vb), (CATCH,end,vel))


def _fly(track,n):
    for (a,z,d),(b,next_z,next_d) in zip(track,track[1:]):
        if n <= b:
            p = (n-a)/(b-a)
            q = 1.-p
            return z+p*p*(3.-2.*p)*(next_z-z) + (b-a)*p*q*(q*d-p*next_d)
    return track[-1][1]


def _attach(m,n):
    # Project back up the two links from the star. The cable must still
    # pass through the old point at the top edge, even during the catch.
    k = S(n,9592.71,9597.04)
    m.width *= k
    m.height *= k
    m.gain *= k
    m.wire *= S(n,9597.37,9601.88)
    hook = m.center.real - m.center.imag*tan(m.a)
    m.knot = m._shore39_tip - k*(m.star-m.knot)
    cable = m.knot - hook
    m.axis = cable / abs(cable)
    m.a = atan2(cable.real,cable.imag)
    m.angle = -degrees(m.a)
    m.center = m.knot - m.axis*m.height*(m.light.h+11.5)
    m.star = m._shore39_tip


class _Water:
    """Move just the clipped reflection, within the existing sea-plane save."""
    def __init__(self,v,shift):
        self.v = v
        self.shift = shift

    def __getattr__(self,key):
        return getattr(self.v,key)

    def clip(self,*args):
        self.v.clip(*args)
        self.v.c.translate(0.,self.shift)


def install():
    if getattr(lamps,'_shore39',False):
        return
    if not getattr(lamps,'_oa_torch',False):
        raise RuntimeError('Append shore39_pendant after oa_scene.')
    init, path, spark = lamps.Lamp.__init__, lamps.comet, light.spark
    track = _course(lamps.Lamp)
    shade = lamps.Lamp.draw

    @wraps(init)
    def pendant(m,t,j):
        init(m,t,j)
        n = t*60.
        if not j and START < n < CATCH:
            m._shore39_tip = _fly(track,n)
            if n>9590.8:
                _attach(m,n)

    @wraps(path)
    def travel(t,p):
        if hasattr(p,'_shore39_tip'):
            return p._shore39_tip
        return path(t,p)

    @wraps(spark)
    def reflected(v,z,r,phi,j=0):
        n = v.t*60.
        if not j and 9585. < n < 9609.5:
            h = 697.+129.*S(v.t-159.801,-.082,.756)
            low = z.imag + 12. - h
            d = S(n,9585.,9590.)*(1.-S(n,9603.,9609.5))
            v = _Water(v, d*.5*(low+sqrt(low*low+287.)))
        return spark(v,z,r,phi,j)

    @wraps(shade)
    def draw(m,v,reading=1.):
        n = m.t*60.
        if not m.j and 9593. < n < 9605.:
            # Start revealing the cord as the star leaves the lower hoop.
            # Keep the rib opening, the printed text and the star on the
            # original time. Only the draw function's thread reads m.u.
            m = copy(m)
            m.u += .052*S(n,9593.,9596.)*(1.-S(n,9600.43,9604.77))
        return shade(m,v,reading)

    lamps.Lamp.__init__ = pendant
    lamps.Lamp.draw = draw
    lamps.comet = travel
    light.spark = reflected
    lamps._shore39 = True
