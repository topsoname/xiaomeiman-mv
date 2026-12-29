"""The two existing loops ride down the spar with the arriving cloth.
For SunSail01 after oa_scene + shore19_scene. No sheet or mast changes.
"""
from functools import wraps
from math import radians, cos, sin
import canvasail as cloth
import skiff
from paper import N, P, R, S, lerp


LEVELS = (-466., -204.)


def _frame(u):
    return (skiff.SHEET + u)*60.


def _eyes(sheet):
    return tuple(sheet.point(.993,2.*(h+307.)/408.) for h in LEVELS)


def _open(n,i):
    # The low loop can engage as soon as the hem clears the mast.
    # Give the high one time to pass under the red pennant.
    return S(n,9486.72,9490.08) if i else S(n,9490.53,9493.90)


def _draw(v,boat,n):
    x,y,z,theta,u = boat.boat
    axis = z*complex(cos(radians(theta)),sin(radians(theta)))
    points = _eyes(cloth.Sheet(u,boat.boat))
    settle = S(n,9495.75,9499.2)
    slack = 1.-S(n,9490.,9496.)
    with v.at(x,y,z,theta):
        for i,point in enumerate(points):
            w = _open(n,i)
            if w < .001:
                continue
            # Project each eyelet back into deck space while it descends.
            # The line passes behind the reinforced paper edge.
            eye = (point-complex(x,y))/axis
            u0 = lerp(eye.real,-27.,settle)
            v0 = lerp(eye.imag,LEVELS[i],settle)
            hook = max(-489.,v0-3.45*slack)
            if slack > .0002:
                bow = .5*(hook+v0)+4.62*slack
                v.curve([(u0,v0),(.43*u0+9.,bow,16.,hook)],N,4.*w)
            else:
                v.line(u0,v0,16.,hook,N,4.*w)
            v.line(12.,hook,22.,hook,R,7.*w)
            v.dot(u0+1.,v0,5.65*w,P)


class _Stitches:
    def __init__(self,v,sheet,n):
        self.v = v
        self.n = n
        self.eyes = _eyes(sheet)

    def __getattr__(self,key):
        return getattr(self.v,key)

    def dot(self,x,y,r,c,a=1.,sw=0.):
        if c in (P,N):
            for i,pos in enumerate(self.eyes):
                if abs(pos-complex(x,y))<.001:
                    # The lower eye turns toward us after the last return.
                    tint = S(self.n,9488.15,9491.09) if i else _open(self.n,i)
                    a = max(a,tint)
        return self.v.dot(x,y,r,c,a,sw)


def install():
    previous = skiff.Skiff.ferrule
    if getattr(previous,'_shore39_luff',False):
        return
    seam = cloth.selvage

    @wraps(previous)
    def ties(h,v):
        n = _frame(h.u)
        if 9486.72 < n < 9505.26:
            return _draw(v,h,n)
        return previous(h,v)

    @wraps(seam)
    def stitches(v,t,how=1):
        n = _frame(t.a.u)
        if 9488.15 < n < 9505.26:
            v = _Stitches(v,t.a,n)
        return seam(v,t,how)

    ties._shore39_luff = True
    skiff.Skiff.ferrule = ties
    cloth.selvage = stitches
