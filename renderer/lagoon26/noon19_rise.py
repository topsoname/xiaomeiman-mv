"""A side-saddle reach as the whale clears the crest.

Let the passenger reach into the wind just before the petal arrives,
straighten her elbow on contact, then settle back into the saddle.
The fingertip follows the original target exactly. The grip on the
kitten, waist, skirt, seat, legs and moving shadow keep their supports.
"""
from functools import lru_cache,wraps
import cv2
import numpy as np
import rideleg,indicate,motion,stormcollar
from paper import sk,sampler

START=174.265
END=175.905
ORIGIN=173.39
LEVER=abs(indicate.I-indicate.A)/abs(indicate.I-indicate.E)
turn=indicate.turn

def arc(t,a,b,c):
    if t<=a or t>=c:
        return 0.
    s=(t-a)/(b-a) if t<b else (c-t)/(c-b)
    return s*s*(3.-2.*s)

def sweep(t):
    # The shoulder comes forward before the chest. Leave a single, smaller
    # recovery on the way down the swell, under the existing smile.
    reach=2.034*arc(t,START,174.614,174.975)-.531*arc(t,174.936,175.331,175.732)
    chest=-3.274*arc(t,174.299,174.674,175.102)+1.19*arc(t,174.993,175.414,END)
    return reach,chest

@lru_cache(16)
def placement(t):
    reach,slope=sweep(t)
    p=indicate.pose(t-ORIGIN)
    # Solve from the fingertip back. Extend the elbow, keeping the existing
    # bend at the wrist and the original contact at the edge of the cuff.
    extend=(reach-slope)*LEVER
    point=indicate.Pose(p.a,p.b+extend,p.c+extend)
    return p.tip-point.tip*turn(slope),slope,point

def inverse(t):
    p,a,_=placement(t)
    r=turn(-a)
    return p*r, 1.-r  # _Field.pose stores the negative of these coordinates.

class Spine(motion._Field):
    """Compose the rig in moving torso coordinates before sampling the cel.
    Preserve all existing expressions, gusts, live cloth and ink detail.
    A single resample avoids visible softening at the lashes and necktie.
    """
    def __init__(self,rig):
        self.channels=rig.fields
        super().__init__((0,0,1128,768),rig.size,8)
        # Full weight on cuff, face and roots. Blend out above the wrists.
        self.edge_x.fill(1.)
        self.edge_y.fill(1.)
        w=motion._ease(700.,454.,self.y)
        # The kitten rests on her lap. Carry its head with the cradle,
        # not with the changing slope of the nearby shoulder.
        ease=motion._ease
        low=self.y-.255*np.maximum(self.x-368.,0.)
        cradle=ease(580.,489.,self.x)
        held=.223*ease(620.,578.,self.y)+.777*ease(501.,415.,low)
        w+=cradle*(held-w)
        x=self.x*w
        y=self.y*w
        self.pose(lambda t:inverse(t)[0].real,w,0.)
        self.pose(lambda t:inverse(t)[0].imag,0.,w)
        self.pose(lambda t:inverse(t)[1].real,x,y)
        self.pose(lambda t:inverse(t)[1].imag,-y,x)
        self.bake()
        self.joins=[]
        self.buf=np.empty((1128*768,2),np.float32)
        self.delta=np.empty_like(self.base)
        self.live=np.empty_like(self.base)
        for f in self.channels:
            x,y,w,h=f.rect
            if x<0 or y<0 or x+w>1128 or y+h>768:
                raise ValueError('Aeronaut requires a larger motion field')

    def evaluate(self,t,work):
        self.delta.fill(0.)
        for f in self.channels:
            self.delta[f.sl]+=f.evaluate(t,f.buf)-f.base
        xy=super().evaluate(t,work)
        cv2.remap(self.delta,xy,None,cv2.INTER_LINEAR,dst=self.live,
                  borderMode=cv2.BORDER_CONSTANT)
        xy+=self.live
        return xy

@lru_cache(1)
def model():
    rig=motion._Rig('aeronaut')
    rig.fields=[Spine(rig)]
    return rig

def draw(v,legs):
    t=v.t
    d,s,p=placement(t)
    rideleg.hidden(v)
    rideleg.show(v,legs)
    # Inverse field is exactly zero at the seat and skirt. Only the sleeve
    # matte belongs to the upper body.
    r=turn(s)
    m=sk.Matrix.MakeAll(r.real,-r.imag,d.real,r.imag,r.real,d.imag,0.,0.,1.)
    edge=sk.Path(indicate.armhole())
    edge.transform(m)
    with v.at():
        v.clipshape(rideleg.oldlegs(),True)
        v.clipshape(edge,True)
        rig=model()
        img=stormcollar.unloop('aeronaut')
        shade=sk.Paint(AntiAlias=True,ColorFilter=sk.ColorFilters.Blend(0xff152544,sk.BlendMode.kSrcIn))
        with v.at(.33,1.72):
            rig.render(v.c,t,img,1128,1394,shade,sampler('best'))
        rig.render(v.c,t,img,1128,1394,sk.Paint(AntiAlias=True),sampler('best'))
    with v.at(d.real,d.imag,1.,s):
        indicate.draw(v,p)

def install():
    original=rideleg.compose
    if getattr(original,'_noon19',False):return
    @wraps(original)
    def ride(v,legs):
        if not START<v.t<END:
            return original(v,legs)
        return draw(v,legs)
    ride._noon19=True
    rideleg.compose=ride
