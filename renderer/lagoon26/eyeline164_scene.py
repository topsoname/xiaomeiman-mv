"""Match the wink to the rising water inside her hands.

Append after LightCut54_01 only. The two finger poses and their articulation,
the camera, words and both glints remain on the score. The little opening is
entirely between the 3243 and 3300 exposures in the photographic strip.
"""
from functools import wraps
from paper import S
from reflection import density
import throughhands as lake
import daygate26 as gate

def exposure_time(t):
    # Move only the two complementary mattes. Finish the acceleration
    # while the perimeter still lies outside her dress. Then give the
    # colour of the sea a longer shoulder as it catches up to the clock.
    u=max(0., min(1., (t-54.166)/.124))
    opening=u**3*(10.+u*(6.*u-15.))
    advance=11./60.
    b=54.780-advance
    u=max(0., min(1., (t-b)/(54.963-b)))
    settle=.72*S(t,b,54.963)+.28*u**3*(10.+u*(6.*u-15.))
    return t+advance*opening*(1.-settle)

def install(enabled=True):
    prev=getattr(lake.portrait,'_eyeline164',None)
    if prev is not None:
        if not enabled:
            lake.portrait,lake.coast,lake.hands=prev
        return
    if not enabled:
        return
    figure,water,palms=lake.portrait,lake.coast,lake.hands

    @wraps(figure)
    def portrait(v,t,p):
        if not 54.20<t<54.968:
            return figure(v,t,p)
        q=exposure_time(t)
        if q<=54.368:return figure(v,t,p)
        # Keep the wink and the second glint at their original positions.
        if q<54.920:
            w=1.-.291*S(q,54.575,54.87)
            v.c.saveLayerAlpha(None,round(255*w))
            try:
                lake.stage.framegirl(v,p)
                lake.stage.exposure(v,p)
                lake.iris(v,q)
            finally:v.c.restore()
        # Both sides of the lyric leave on their original beat.
        a=1.-S(t,54.586,54.961)
        if a>.001:
            lake.stage.opening(v,a)
            lake.stage.second(v,a)

    @wraps(water)
    def coast(v,t,*args,**kwargs):
        return water(v,exposure_time(t) if 54.20<t<54.968 else t,*args,**kwargs)

    @wraps(palms)
    def hands(v,t,x,y,r,pan):
        if not 54.20<t<54.968:
            return palms(v,t,x,y,r,pan)
        q=exposure_time(t)
        if q<=54.494:return
        a=S(q,54.494,54.568)
        if a<.001:return
        # A call to palms(v,q,...) would also move the wrists forward and
        # start opening the frame early. Keep every joint on the native rig.
        h,theta=gate.rangefinder.camera(t)
        # The lens is parked until the last glint. For a newly exposed
        # sample before the projection cache use its first held registration.
        board=gate.active.sample(max(t, (gate.active.first+1)/60.))
        pose=gate.hand.pose(t)
        sea=S(q,54.664,54.986)
        light=S(t,54.776,55.152)
        settle=1.-S(t,54.883,55.108)
        if q<54.92:v.c.saveLayer(None,None)
        try:
            with density(v,a),v.at():
                v.disc(x,y,r)
                for j,ops in enumerate(gate.palm.finger_shapes(t)):
                    dx,dy=(-.49,-.72*settle)if j else(-.37,-3.52*settle)
                    m=gate.rig.transform(board['lower' if j else 'upper'],430.,390.)
                    with v.at():
                        v.c.concat(m)
                        with v.at(6.,592.,h/1254.,theta):
                            v.c.translate(-627.+dx,-1254.+dy)
                            gate.drawn(v,t,j,pose,ops,sea,light)
            if q<54.92:lake.iris(v,q,True)
        finally:
            if q<54.92:v.c.restore()
    portrait._eyeline164=figure,water,palms
    lake.portrait,lake.coast,lake.hands=portrait,coast,hands
