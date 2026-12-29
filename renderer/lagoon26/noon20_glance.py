"""Keep the profile smile on the moving cheek as the tail comes round."""
from functools import wraps
from math import radians,degrees,atan2
from paper import S
import purring,waterside as coast

START=55.284
END=59.316
T0=55.034

def glance(u):
    # She is still following the gull. First the tip of the tail touches
    # her hand, then she dips her chin slightly and lets the smile settle.
    return coast.look(u)-.988*S(u,2.732,3.207)*(1.-S(u,3.243,3.94))

def lip(u):
    return 2.16,S(u,2.82,3.361)

def face(u,d):
    # In this patch the two lace channels have full weight. Invert the
    # backward sampling map to place vector ink on the same moving cheek.
    w=radians(2.24)*d.head*glance(u)
    h=complex(.99,-7.8)*coast.breathe(u)*d.breath
    pivot=424.+346j
    scale=1./(1.-w*1j)
    return pivot+(h-pivot)*scale,scale

class Profile:
    """The ink pass after the body contains one smile and three ear curves."""
    def __init__(self,v,u,d):
        self.v=v
        self.u=u
        self.d=d
    def __getattr__(self,n):
        return getattr(self.v,n)
    def curve(self,points,*args,**kw):
        if points[0]!=(357.1,250.7):
            return self.v.curve(points,*args,**kw)
        offset,unit=face(self.u,self.d)
        inside,s=lip(self.u)
        stroke=[(357.1,250.7),(362.,250.8,366.8+s*4.,249.2-s*1.7,369.8+s*3.,246.1-s*2.1),
                (369.5+s*3.,251.6-s*2.,362.1+s*3.,255.,357.1,253.9),()]
        p=offset+inside*unit
        with self.v.at(p.real,p.imag,abs(unit),degrees(atan2(unit.imag,unit.real))):
            return self.v.curve(stroke,*args,**kw)

def install():
    original=purring.ear
    if getattr(original,'_noon20',False):return
    pose=coast.pose
    @wraps(pose)
    def respond(v,u,*a,**kw):
        if not START<v.t<END or abs(v.t-u-T0)>.0001:
            return pose(v,u,*a,**kw)
        d=a[0] if a else kw.get('d',coast.PIER)
        if glance(u)==coast.look(u):
            return pose(v,u,*a,**kw)
        r=coast.body(d)
        f=r.fields[0]
        if f.keyed[1] is not coast.look:raise ValueError('Unrecognized profile track')
        # Borrow the same channel for one exposure only. Drop the cached
        # frame afterwards, including when making a thumbnail at equal u.
        f.keyed[1]=glance
        r.last=None
        try:
            return pose(v,u,*a,**kw)
        finally:
            f.keyed[1]=coast.look
            r.last=None
    @wraps(original)
    def ear(v,u,scene):
        if scene=='day' and START<v.t<END and abs(v.t-u-T0)<.0001:
            return original(Profile(v,u,coast.PIER),u,scene)
        return original(v,u,scene)
    ear._noon20=True
    coast.pose=respond
    purring.ear=ear
