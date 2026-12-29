"""The turning flower tugs the stalk once, then the stalk springs free.

Append after corolla32 on ForgetMeNot02. No petal or camera retiming.
All distances are in the original dial space of branch eight.
"""
from functools import lru_cache,wraps
from math import atan2,exp,sin,cos
import stitch_bloom as wheel
from bicolor32 import state
from flowerturn32 import gesture,turn
from paper import S,N

FIRST=6600.4
LOOSE=6611.55
LAST=6619.84
ROOT=277.

def direction(f,k):
    # Project the real moving button back onto the turning rosette.
    t=f/60.
    x,y,*_=gesture(f,k)
    origin,r=wheel.medallion(t)
    sway=1.-S(t,109.46,110.039)
    r*=1.-.046*sway
    d=complex(x-origin,y-(518.+11.*sway))
    joint=d*500./r/turn(160.+7.*(t-wheel.FOCUS))-ROOT
    return atan2(joint.imag,joint.real)

@lru_cache(1)
def launch(k):
    h=.001
    return direction(LOOSE,k),(direction(LOOSE+h,k)-direction(LOOSE-h,k))/(2.*h)

def inclination(f,k):
    n=f-LOOSE
    if n<=0.:return direction(f,k)*S(f,FIRST,6602.82)
    # Preserve both angle and angular speed on the release frame.
    a,v=launch(k)
    frequency=.317
    damping=.116
    return exp(-damping*n)*(a*cos(frequency*n)+(v+damping*a)*sin(frequency*n)/frequency)

def spring(v,f,k):
    a=1.127*inclination(f,k)
    length=118.+13.8*S(f,6603.31,LOOSE+1.)
    fold=S(f,LOOSE-.05,LAST)
    span=length*(1.-fold)
    h=sin(a)*span
    x=cos(a)*span
    bow=7.95*S(f,FIRST,6603.16)*(1.-S(f,6603.16,6610.1))
    v.curve([(ROOT,0.),(ROOT+.353*span,-bow*.32,ROOT+.745*x,.407*h-bow,ROOT+x,h)],
            N,5.*(1.-.24*fold),1.-S(f,LOOSE-.63,LAST))

def install():
    old=wheel.branches
    if getattr(old,'_noon42_stem',False):return

    @wraps(old)
    def branches(v,*args):
        f=v.t*60.
        k=state[0]
        if not FIRST<f<LAST or not k:return old(v,*args)
        index=0
        previous=v.line
        def line(x,y,X,Y,c,w=3,a=1):
            nonlocal index
            if x==ROOT and y==Y==0. and c==N and w==5.:
                index+=1
                if index==9:
                    return spring(v,f,k)
            return previous(x,y,X,Y,c,w,a)
        v.line=line
        try:return old(v,*args)
        finally:v.line=previous

    branches._noon42_stem=True
    wheel.branches=branches
