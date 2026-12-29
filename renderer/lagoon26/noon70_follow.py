"""The first flower after the shutter falls toward the girl's hair.
The kitten has already opened its eyes when they pick the flower up.
Only the surface of the airborne face turns. Keep the jump and the
grip on their original trajectories. The print predates the turn.
"""
from functools import lru_cache
from math import radians
import motion
import petalcatch as cat
import flutter6_pose as pose
from paper import S,sk,sampler,imagefile
from acting_body import hinge,ramp
from indicate import xy


# Last eyelid in-between is 71.904. The cut to the pillow finishes at
# 72.675. Continuation past RESTORE uses exactly the plain jumping cel.
EYE=71.91
EXIT=72.675


def carry(t):
    return .71*S(t,71.960,72.336)+.29*S(t,72.180,72.482)

def swivel(t):
    return .72*S(t,71.985,72.367)+.28*S(t,72.193,72.505)

def search(t):
    return .87*S(t,EYE,72.019)+.13*S(t,72.052,72.269)-.48*S(t,72.269,72.483)

def mount(r):
    degrees,pitch,lead=11.63,26.55,3.4
    down,delay,anchor=4.39,.034,117.
    f=r.patch((225,0,947,489),3)
    x,y=f.x,f.y
    above=ramp(347.,335.,y-1.25*(x-239.))
    bridge=ramp(191.,378.,x)*above*ramp(931.,749.,x)*ramp(0.,99.,y)
    # Follow the diagonal gap beside the lifted arm. The cheek and
    # whiskers remain free, the bent paw and neck knot stay at rest.
    chin=ramp(475.,402.,y)
    free=ramp(397.,342.,y-.59*(x-267.))
    mid=ramp(313.,368.,x)
    back=ramp(544.,663.,x)
    jaw=chin*mid+free*(1.-mid)
    clear=ramp(390.,242.,y)
    turn=bridge*(jaw*(1.-back)+clear*back)
    # Retain the original twitch. The ear on the far side should tip
    # on its own root, not stretch around the full radius of the face.
    trailing=ramp(294.,209.,y)*ramp(308.,391.,x)
    side=ramp(449.,274.,y)*ramp(555.,701.,x)
    ear=trailing+(1.-trailing)*side
    hinge(f,440.,338.,turn*(1.-ear),-degrees,swivel)
    late=lambda t: swivel(t-delay)
    hinge(f,440.,338.,turn*ear,-degrees,late)
    pivot=ramp(530.,689.,x)
    f.pose(late,0.,radians(degrees)*anchor*pivot*turn)

    # The nose and the smile turn down together, just after the gaze.
    # Settle without a second glance during the bright transition.
    pad=ramp(273.,362.,x)*ramp(661.,554.,x)*ramp(477.,425.,y)*ramp(134.,244.,y)*above
    muzzle=ramp(1.,.22,((x-407.)/122.)**2+((y-390.)/89.)**2)
    f.pose(carry,-1.75*pad,(pitch+down*muzzle)*pad)
    # Retain the ordinary upturned whiskers as the muzzle tips, with the
    # outside pair floating clear of the recovering paw.
    edge=ramp(334.,278.,x)*ramp(222.,241.,x)*ramp(363.,306.,y-.69*(x-258.))*ramp(228.,271.,y)*above
    f.pose(carry,.55*edge,5.81*edge)
    a=ramp(1.,.17,((x-372.)/49.)**2+((y-308.)/54.)**2)
    b=ramp(1.,.16,((x-499.)/58.)**2+((y-336.)/55.)**2)
    f.pose(search,-(1.10*a+1.15*b),lead*(a+b))

@lru_cache(maxsize=1)
def unit(late):
    def bind(r):
        if late:
            motion._bind(r,'jump')
            motion.perform(r,'jump')
        else:
            pose.follow(r)
        mount(r)
    r=motion._Rig('jump',bind)
    if not late:r.name='flutter6_reach'
    return r


def draw(v):
    t=v.t
    late=t>=pose.RESTORE
    z,h,a=(cat.pounce if late else pose.pounce)(t)
    if late:
        img=imagefile('jump')
        quality='best' if h*v.k>img.height()*1.07 else 'linear'
    else:
        img=pose.surface(t)
        quality='linear'
    with v.at(*xy(z),-1.,a,1.):
        v.c.translate(-.5*h,-.5*h)
        unit(late).render(v.c,t,img,h,h,sk.Paint(AntiAlias=True),sampler(quality),True)


def install():
    orig=cat.reach
    if getattr(orig,'_noon70',False):return
    def look(v):
        if EYE<v.t<EXIT:return draw(v)
        return orig(v)
    look._noon70=True
    cat.reach=look
