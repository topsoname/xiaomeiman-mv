"""Complete the empty seventh print when the camera finally turns to her.

Append to the existing portrait chain after paperwake26. Track the same wet
eyes through the pullback. The reverse, sea and ferry use their original pass.
"""
import i_close
import paperwake26 as wake
from accordions import Window
from indicate import turn,xy
from paper import C,N,R,S,lerp,res


class _Seventh(Window):
    def frame(self,v,t,j,stamp=True):
        super().frame(v,t,j,False)
        if not stamp or self.ink<.001 or self.oblique<.001:
            return
        # The rule and the five-petal mark are on the paper itself.
        # Set the same number in a heavier cut for the smaller projection.
        alpha=S(t,190.805,190.896)
        if alpha<=.001:
            return
        with self.plane(v,-2.92*self.ink):
            v.latin('07',-246.5,310.,50.,N,'monob',.12,alpha)
            v.line(-193.5,309.,191.,309.,N,3.1,alpha)
            v.flower(243.,309.,26.*alpha,R,C,-11.+32.*(t-191.))


def _develop(t):
    a=wake.left(t)
    if t<=wake.BEGIN or t>=191.27 or a.inside:
        return a
    # Delay the first hint of the turn by at most eight milliseconds.
    # At edge-on both the hinge position and its velocity have caught up.
    u=res(t,190.973,191.211)
    delay=.008*(16.*u*u*(1.-u)*(1.-u))
    yaw=wake.left(t-delay).yaw if delay else a.yaw
    # Let the main pullback end ahead of the turn. Keep the eyes on the
    # dolly path while the edge of the paper becomes quite still.
    target=lerp(1./wake.R,1.057,wake.rail(t,wake.BEGIN,190.947,.251))
    target-=.013*S(t,190.947,191.086)
    ds=(target-a.size)*(1.-S(t,191.053,191.090))
    h=S(t,wake.BEGIN,191.025)
    axis=complex(-154.+25.*h,5.*h)
    offset=axis*turn(-4.9*S(t,wake.BEGIN,191.221))*wake.R*ds
    g=1.-S(t,190.985,191.266)
    v=S(t,wake.BEGIN,191.219)
    pull=complex(-90.,100.)*(.25*v*(1.-v)*g)
    x,y=xy(complex(a.x,a.y)+pull-offset)
    return _Seventh(x,y,a.size+ds,yaw,a.tilt,a.roll,S(t,190.761,190.891))


def _portrait(v,t):
    if 190.575<t<190.969:
        # The free ends of the scarf clear the bottom rule before the ink
        # arrives. The eyelids, hair and tears stay on their original clock.
        h=1.-S(t,190.610,190.841)
        with v.at():
            v.disc(-142.*h,67.*h,270.5+265.*h)
            return wake.face(v,t)
    return wake.face(v,t)


def install():
    if wake.room.left is _develop:
        return
    previous=i_close.borderframe

    def fade(v,n,c=N,k=1.):
        # Hand the number from the finder to the lower margin of the print.
        if n==7 and 190.68<v.t<190.921:
            k=min(k,1.-S(v.t,190.717,190.838))
        return previous(v,n,c,k)

    wake.card.left=wake.room.left=_develop
    wake.card.face=wake.room.face=_portrait
    i_close.borderframe=fade
