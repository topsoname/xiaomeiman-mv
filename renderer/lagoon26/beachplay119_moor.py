"""Leeward02. The passing tail rests in a gently hooked little finger.

Install last, after shortpile38 and satinheel38. Only the daylight
1024-wide sitting cel is touched; the night reprise has its own acting.
"""
from functools import lru_cache, wraps
import numpy as np
from paper import S, sk, shape
import purring as cat

class _Pier(np.ndarray):
    """Mark only the articulated daytime pose, never the shared rest angles."""


def ease(x,lo,hi):
    t=np.clip((x-lo)/(hi-lo),0.,1.)
    return t*t*(3.-2.*t)

@lru_cache(None)
def bend():
    x=cat.FRACTION
    return np.stack((
       ease(x,.05,.28)*(1.-ease(x,.28,.56)),
       ease(x,.21,.51)*(1.-ease(x,.57,.85)),
       ease(x,.54,.83)*(1.-ease(x,.88,1.05)),
       ease(x,.70,1.0)
    ))

def touch(n,a,b,c,d):
    return S(n,a,b)*(1.-S(n,c,d))

def curl(angles,n):
    # Bend the 80 original links in place. Tail tip arrives after the base.
    # The stroke root, length and the dark fur boundary stay with the rig.
    def p(i):
        v=n-i
        return 1.09*S(v,3441.,3465.)-.5*S(v,3470.,3498.)-.26*touch(v,3470.,3492.,3493.,3513.)
    seat=touch(n,3464.,3477.,3479.,3493.)
    weights=(-10.*p(-2), -5.18*p(0)-3.18*seat, 11.5*p(1), 9.*p(3))
    return (angles+np.asarray(weights)@bend()).view(_Pier)


def far(v):
    # Limited matte: only the original near pad is removed. The ring
    # finger remains planted against the deck with a single dark edge.
    erase=shape((661.,942.),(684.,935.,716.,937.,734.,951.),(744.,955.),(744.,970.),(661.,970.),())
    pen=sk.Paint(AntiAlias=True,Color=0xffffffff,BlendMode=sk.BlendMode.kDstOut)
    v.c.drawPath(erase,pen)
    v.curve([(667.,938.),(686.,932.,699.,934.,710.,937.),
             (724.,940.,735.,952.,744.,954.8),
             (737.,956.,722.,947.,710.,944.),(668.,944.),()],cat.FUR)
    v.curve([(667.,940.),(687.,936.,696.,936.,709.,938.7),
             (723.,940.,737.,953.,745.6,954.5),(746.,957.5),
             (730.,956.,718.,945.,707.,943.),(668.,946.),()],cat.INK)


def little(v,n):
    # Index, middle and ring still touch the slat. The nearest pad
    # parts slightly while the tail slides in, bending at its last joint.
    scale=.61
    lift=touch(n,3454.,3468.,3473.,3488.)
    rise=S(n,3462.,3479.)
    lag=S(n,3468.,3486.)
    settle=touch(n,3470.,3488.,3493.,3513.)
    j=3.62*lift+scale*(7.55*rise+1.83*settle)
    d=2.41*lift+scale*(5.21*lag+.67*settle)
    retreat=1.62*lift+scale*(10.1*lag+3.82*settle)
    x=730.-retreat
    y=953.-d
    m=702.-.31*retreat
    w=1.04*lift+2.32*scale*rise
    # Dark first. Overlap every interior outline to remove AA doubles.
    outer=[(661.,946.),(667.,944.,671.,940.,678.,935.4-w),
           (689.,938.15-w,m-7.,936.7-j,m,937.3-j),
           (m+10.,937.-j,x-4.,y-6.7,x+1.36,y-3.18),
           (x+6.77,y+.8,x+4.44,y+6.67,x-1.96,y+6.85),
           (x-9.,y+6.29,m+1.,954.32-j,m-3.,954.46-j),
           (m-11.,954.5-j,676.,958.90,661.,959.01),()]
    inner=[(661.,936.),(669.,936.,675.,934.5-w,678.,935.4-w),
           (685.,939.44-w,693.-.5*retreat,940.31-j,m,940.56-j),
           (m+9.,940.83-j,x-6.,y-5.74,x-.78,y-1.04),
           (x+2.44,y+1.49,x+.48,y+3.64,x-3.12,y+3.43),
           (x-10.,y+2.56,m+4.,950.86-j,m-4.,951.18-j),
           (m-11.,951.05-j,676.,954.79,661.,954.79),()]
    # The existing reflection turns into the palm. The pad itself
    # stays one clear cream silhouette against the dark fur.
    shade=[(661.,944.48),(671.,945.92,680.,946.74-.18*j,689.,945.80-.64*j),
           (679.,948.91-.36*j,670.,949.79,661.,950.20),()]
    v.curve(outer,cat.INK)
    v.curve(inner,cat.FUR)
    v.curve(shade,0xfff0ae78,.0,.382)


def install():
    import shortpile38
    wrap0,tail0=cat.wrap,cat.tail
    if getattr(wrap0,'_beachplay119',False):
        return
    if shortpile38.wrap is not wrap0:
        raise RuntimeError('Install beachplay119_moor after the Leeward02 stack')

    @wraps(wrap0)
    def wrap(u,scene='day'):
        ph=wrap0(u,scene)
        n=(u+55.034)*60.
        if scene=='day' and 3439.<n<3559.:
            return curl(ph,n)
        return ph

    @wraps(tail0)
    def tail(v,ph):
        if not isinstance(ph,_Pier):return tail0(v,ph)
        n=v.t*60.
        if not 3446.<n<3559.:return tail0(v,ph)
        # Reveal the split cel before the tail reaches the board. Interpolate
        # the little finger's own edge in premultiplied colour, without
        # applying the holdout opacity twice. Nothing else crosses this patch
        # before the reveal has finished, seven frames ahead of contact.
        k=S(n,3446.,3457.)
        if k<1.:
            info=sk.ImageInfo.Make(100,56,sk.ColorType.kRGBA_8888_ColorType,sk.AlphaType.kPremul_AlphaType)
            buf=np.empty((56,100,4),dtype=np.uint8)
            if not v.c.readPixels(info,buf,400,655,920):
                return tail0(v,ph)
            old=buf.astype('f')
        far(v)
        tail0(v,ph)
        little(v,n)
        if k<1. and v.c.readPixels(info,buf,400,655,920):
            buf[:]=np.rint(old*(1.-k)+k*buf.astype('f'))
            v.c.writePixels(info,buf,400,655,920)
    wrap._beachplay119=True
    cat.wrap=shortpile38.wrap=wrap
    cat.tail=tail
