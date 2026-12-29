"""One smile stroke follows the two existing winks. The eyelid cels keep their timing."""
from functools import wraps

from paper import N, S
import wx_solar


REST=[(-29,23),(-22,56,22,56,29,23)]


def smile(f):
    # The original right and left lids start closing at 27.099 and 28.441 s.
    right=f<1680.
    u=f-(1625.94 if right else 1706.46)
    if not -1.46<u<33.08:
        return
    lift=S(u,-1.46,7.94)*(1.-S(u,14.71,29.86))
    linger=S(u,2.,10.10)*(1.-S(u,17.72,33.08))
    k=(.74*lift+.26*linger)*(.82 if right else 1.)

    # Pull the nearer corner a little higher. The bottom of the U stays
    # within one design unit of the original as the eye opens again.
    x,y=-29.-8.1*k,23.-1.8*k
    a,b=-22.-2.*k,56.+2.4*k
    c,d=22.+8.25*k,56.+1.93*k
    X,Y=29.+13.3*k,23.-6.3*k
    if right:
        return [(x,y),(a,b,c,d,X,Y)]
    return [(-X,Y),(-c,d,-a,b,-x,y)]


class Smile:
    def __init__(self,v,stroke):
        self.v=v
        self.stroke=stroke
    def __getattr__(self,name):
        return getattr(self.v,name)
    def curve(self,ops,c,sw=0,a=1):
        if c==N and sw==9 and ops==REST:
            ops=self.stroke
        return self.v.curve(ops,c,sw,a)


def install():
    prior=wx_solar.previous_sun
    if getattr(prior,'_sunwink436',False):
        return
    @wraps(prior)
    def sun(v,t):
        stroke=smile(t*60.)
        return prior(Smile(v,stroke) if stroke else v,t)
    sun._sunwink436=True
    wx_solar.previous_sun=sun
