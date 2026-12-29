"""White kitten at the rail. The tail follows a beat behind the turn.

Install after rp_scene and the current reel's clock/sea overlays. Only the
live turn is retimed. The negative, expression and seated pose stay intact.
"""
from cmath import rect
from math import radians
import rp_photos as portrait

_START, _END = 5096., 5178.

def _ease(n,a,b):
    t=max(0.,min(1.,(n-a)/(b-a)))
    return t*t*t*(10.+t*(6.*t-15.))

def _hold(n,a,b,c,d):
    return _ease(n,a,b)*_ease(n,d,c)

def _fan(n,lines):
    # Each whisker stays in its original socket. The near fan foreshortens
    # a little as she looks up. The far fan lifts as her gaze comes across.
    for i,(root,mid,tip,width) in enumerate(lines):
        if i<3:
            q=.111*_hold(n-.52*i,5096.,5112.,5118.,5145.)
            length=1.-q*(.81+.095*i)
            angle=8.*(1.-length)
        else:
            j=i-3
            f=n+.64*(2-j)
            q=(.58*_hold(f,5097.,5113.,5121.,5142.)
               +1.16*_hold(f,5121.,5142.,5160.,5178.))
            # Fold toward the middle, so the upper whisker also keeps
            # its distance from the base of the ear.
            bend=(-.28,.34,1.)[j]
            length=1.-.016*q*max(0.,bend)
            angle=-6.32*q*bend
        if not q:
            yield root,mid,tip,width
        else:
            z=rect(length,radians(angle))
            yield root,root+(mid-root)*z,root+(tip-root)*z,width

def install(enabled=True):
    old=portrait.flag,portrait.Pier
    link=getattr(old[1],'_whim87',None)
    if not enabled:
        if link is not None:
            portrait.flag,portrait.Pier=link
        return
    if link is not None:return

    class Listening(old[1]):
        _whim87=old
        def show(self,v,*args,**kwargs):
            self._frame87=v.t*60.
            return super().show(v,*args,**kwargs)
        def whiskers(self):
            n=getattr(self,'_frame87',0.)
            lines=super().whiskers()
            return _fan(n,lines) if _START<n<_END else lines

    def plume(v,origin,motion=0.,curl=0.,spread=0.,scale=1.):
        n=v.t*60.
        if _START<n<5176.:
            # Keep the exposed tip on the seaward side of the reflection
            # while her eyes lead. Uncoil during the blink and settle.
            w=_hold(n,5096.,5121.,5128.,5176.)
            motion-=.08*w
            curl-=.39*w
            spread+=.60*w
        return old[0](v,origin,motion,curl,spread,scale)

    portrait.flag,portrait.Pier=plume,Listening
