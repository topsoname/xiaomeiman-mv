"""A small weight transfer on the sailor collar.

The eartip, line of sight and both paws keep their marks. The upper chest
settles a little behind the original look, first up, then over the shoulder.
Append to the original moonwatch shot after the installed acting tracks.
"""
from copy import copy
from functools import lru_cache,wraps
from math import atan2,degrees,pi
import cv2,numpy as np,skia as sk
import skycat as cat, moonwatch as moon, listen_turn as cue
from acting_body import hinge,ramp
from paper import S,shape

def envelope(t):
    # Full strength through the moment of contact with the bottle.
    # Unwind only in the tails of the pre-existing rack focus.
    return S(t,128.407,128.673)*(1.-S(t,130.946,131.166))

@lru_cache(128)
def perch(t):
    blend=envelope(t)
    if not blend: return 0.,0.,0.
    u=t-moon.ZERO-.096
    x=.211*cue.cx(u+.047)+.517*cue.cx(u)+.272*cue.cx(u-.067)
    y=.218*cue.cy(u+.028)+.401*cue.cy(u-.017)+.381*cue.cy(u-.082)
    yaw=degrees(atan2(x-334.,143.))*1.16
    reach=S(u,1.81,2.723)*(1.-S(u,2.828,3.30))
    return yaw*blend,(y-427.)*.52*blend,reach*blend

def brace(rig):
    # The existing breeze and the sternum share a single cel sample.
    # Let the proximal arch of the foreleg take the weight while the
    # two distal arcs keep their original contacts on the collar.
    field=rig.patch((170,409,482,622),4)
    x,y=field.x,field.y
    row=y+.195*(x-350.)
    wrist=ramp(567.,519.,row)*ramp(576.,532.,y)
    toes=1.-ramp(383.,404.,x)*ramp(515.,546.,y)
    sternum=ramp(446.,493.,y+.09*(x-349.))*wrist*toes
    sternum*=ramp(190.,308.,x)*ramp(446.,401.,x)
    elbow=ramp(305.,353.,x)*ramp(406.,380.,x)*ramp(499.,532.,y)*ramp(557.,535.,y)
    def turn(t): return perch(t)[0]
    hinge(field,346.,572.,sternum,1.,turn)
    field.pose(lambda t:perch(t)[1],np.zeros_like(sternum),sternum)
    field.pose(turn,.342*elbow,-.299*elbow)

class Ruff:
    """Round the rear pole of each supporting ring where the jaw lifts."""
    def __init__(self,world,center,yaw,amount):
        self.world=world
        self.center=center
        self.amount=amount
        self.depth=18.*S(yaw,78.,163.)*(1.-S(yaw,194.,211.))

    def fabric(self,points,*ink):
        scale=cat.PIXEL
        x,y=self.center
        u=points[:,:,0]/scale
        left=u.min(axis=1)
        center=(u.max(axis=1)+left)*.5
        rear=np.maximum(.0,(center[:,None]-u)/(center-left)[:,None])
        line=y+points[np.arange(len(points)),u.argmin(axis=1),1]/scale
        h=line-475.
        target=278.7+1.08*h+.015*h*h
        join=(scale*self.amount*ramp(428.,464.,line))[:,None]*rear
        points[:,:,0]+=np.minimum(.0,target-left-x)[:,None]*join
        # Keep cheek and ruff at the same depth as the face turns away.
        points[:,:,2]+=self.depth*join
        self.world.fabric(points,*ink)

@lru_cache(1)
def skull():
    return cat.key(np.linspace(-pi,pi,105)[None,:],cat.cheeks()[:,0,None]).reshape(-1,3)

def hem(v,view,center,blend):
    # Intersect the actual projected cheek with the clipping edge of the
    # tied scarf. Finish just the portion of the line behind the lowered chin.
    profile=(skull()@view.R[:2].T+center).astype(np.float32)
    p=cv2.convexHull(profile).reshape(-1,2)
    x=p[:,0]
    d=p[:,1]-(495.+(315.-x)*21./163.)
    e=np.roll(d,-1)
    links=(d*e<=0.)&(np.abs(d-e)>.0001)
    if not links.any(): return
    cross=d[links]/(d-e)[links]
    start=float((x[links]+cross*(np.roll(x,-1)[links]-x[links])).min())
    if start>=314.: return
    a=S(314.-start,0.,4.)
    tip=min(311.,start-1.35)
    v.curve([(tip,494.66+(315.-tip)*21./163.),(312.,495.46)],cat.INK,3.28,blend*a)

def shade(c,t,blend):
    # Reflected cool shade on the cream stripes, a much softer warm
    # occlusion under the tied band. Both lie entirely on opaque paint.
    def soft(ops,color,alpha):
        pen=sk.Paint(AntiAlias=True,Color=color,BlendMode=sk.BlendMode.kMultiply)
        pen.setAlphaf(alpha*blend)
        c.drawPath(shape(*ops),pen)
    soft([(368.,582.),(384.,571.,390.,568.,406.,573.),(424.,577.,439.,575.,451.,564.),
          (455.,565.,466.,564.,474.,560.),(481.,566.,449.,574.,443.,580.),
          (429.,594.,398.,579.,368.,590.),()],0xff485993,.139+.031*perch(t)[2])
    soft([(313.,513.),(335.,511.,375.,496.,395.,494.),(399.,498.,399.,500.,402.,503.),
          (382.,502.,329.,526.,308.,522.),()],0xff865075,.105)

def install():
    import motion
    wind0,show0,ink0=moon.wind,cat.show,moon.original
    if getattr(wind0,'_noon41',False): return

    @wraps(wind0)
    def wind(rig):
        brace(rig)
        wind0(rig)

    @wraps(show0)
    def show(v,pose):
        blend=envelope(v.t)
        if not blend: return show0(v,pose)
        view,center=pose
        layer=copy(view)
        layer.neck=lambda world,c:view.neck(Ruff(world,c,view.yaw,blend),c)
        show0(v,(layer,center))
        hem(v,view,center,blend)

    @wraps(ink0)
    def ink(c,t):
        ink0(c,t)
        blend=envelope(t)
        if blend: shade(c,t,blend)

    wind._noon41=True
    moon.wind,cat.show,moon.original=wind,show,ink
    motion._rig.cache_clear()
