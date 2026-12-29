"""Carry the same sky into the original Shiba print."""
from functools import wraps
import firstshore as bridge
import postmarks as light
from paper import S,U

class Water:
    def __init__(self,v):
        self.v=v
    def __getattr__(self,key):
        return getattr(self.v,key)
    def box(self,x,y,w,h,c,*args,**kw):
        if (x,w,h,c)==(-612.,1260.,770.,U):
            # The overlap plane fills the gap only until the two seas meet.
            kw['a']*=1.-S(self.v.t,59.785,60.057)
        return self.v.box(x,y,w,h,c,*args,**kw)
def choice(k):
    previous=light.yellow
    if getattr(previous,'_shore40',False):return
    @wraps(previous)
    def yellow(v,u,strength=1.):
        if 59.527<v.t<60.411 and u>50.:
            # The pier camera's exposure clock shares the epoch used by
            # the incoming print. The moving highlights use local time.
            u=v.t-bridge.T
        return previous(v,u,strength)
    yellow._shore40=True
    light.yellow=yellow
    if k==1:return
    base=bridge.shore
    @wraps(base)
    def shore(v):
        if 59.785<v.t<60.411:
            return base(Water(v))
        return base(v)
    bridge.shore=shore

def install():
    choice(2)
