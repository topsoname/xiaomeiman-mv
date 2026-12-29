"""The launch negatives use the same independent exposure as frame 354.72.
The house and the helmsman are on one colour plate, the sea another."""
from paper import *
import baynegative as plate
import sys,quayprint28
import seawalk26 as light
import swash55 as launch
from relay import wavelet
from types import FunctionType
pick=6
exposure=5.912
u0=.122+.381*(exposure-4.388)
def plateboat(v,u,day=False):
    return launch.passby(v,u,day,13)
# Keep the old public drawing entry point untouched, even during nested
# shots. The optical print has its own immutable shutter registration.
expose=FunctionType(light.cabin.__code__,dict(light.cabin.__globals__,draw=plateboat),
                  name='expose',argdefs=light.cabin.__defaults__)
def harbour(v,x,y,z,*args,**kwargs):
    if pick==0:return original(v,x,y,z,*args,**kwargs)
    with v.at(x,y,z):
        expose(Paper(v.c,exposure,v.k),1.293 if pick==1 else u0,True)
class Marks:
    def __init__(self,v):self.v=v
    def __getattr__(self,k):return getattr(self.v,k)
    def bar(self,x,y,n,a,color,w,*args,**kw):
        if pick>=3 and a==.0:
            if (x,y,n) in ((490.,571.,187.),(460.,581.,103.)):return
            if pick>=5:
                if x==531. and 570.<y<572.:return
                if x==436. and 578.<y<579.:return
                if x==626. and 563.<y<564.:
                    return wavelet(self.v,636.,571.,27.,4.38,L,.855)
                if x==551. and 467.<y<468.:
                    return wavelet(self.v,568.,468.,24.,4.9,L,.7)
                if x==616. and 627.<y<628.:
                    return wavelet(self.v,631.,629.,27.,6.,J,.63)
                if x==521. and 636.<y<637.:return
                if x==426. and 644.<y<645.:return
                if (x,y,n)==(555.,611.,94.):
                    if pick==5:return wavelet(self.v,575.,610.,36.,5.18,C,.932)
                    if pick==6:
                        wavelet(self.v,572.,609.,31.,6.6,C,.944)
                        wavelet(self.v,554.,612.,29.,3.45,C,.654)
                        return
                    return
                if (x,y,n)==(450.,623.,151.):
                    if pick==6:
                        wavelet(self.v,476.,618.,32.,5.8,0xffffd292,.964)
                        wavelet(self.v,423.,622.,44.,4.8,C,.634)
                        wavelet(self.v,486.,630.,27.,3.88,L,.773)
                        return
                    return wavelet(self.v,446.,626.,71.,5.62,C,.832)
                if (x,y,n)==(507.,648.,125.):
                    return wavelet(self.v,526.,651.,53.,6.62,C,.792)
                if (x,y,n)==(379.,683.,145.):
                    return wavelet(self.v,409.,676.,55.,6.15,C,.723)
            if pick>=4 and (x,y,n)==(555.,611.,94.):
                return wavelet(self.v,571.,611.,43.,4.1,C,.664)
        return self.v.bar(x,y,n,a,color,w,*args,**kw)
def install():
    global original
    if plate.boat is harbour:return
    original=plate.boat
    before=plate.lighthouse
    plate.boat=harbour
    plate.lighthouse=lambda v:before(Marks(v))
    quayprint28.forget()
    if 'reelfield30' in sys.modules:
        m=getattr(sys.modules['reelfield30'],'material',None)
        if hasattr(m,'cache_clear'):m.cache_clear()
