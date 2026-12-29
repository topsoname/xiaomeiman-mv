"""Unmask only the two long edges as a circular lens opens onto the film."""
from functools import wraps
from paper import S
import rp_gate as gate

class Lip:
    def __init__(self,v,d):
        self.v=v
        self.gap=d
    def __getattr__(self,key):return getattr(self.v,key)
    def clip(self,x,y,w,h,r=0):
        if h==944. and y==-472. and w>2500.:
            # Let the last two pixels of the sprocket edge clear the matte
            # while the strip is still settling, without scaling the film.
            return self.v.clip(x,y-self.gap,w,h+2.*self.gap,r)
        return self.v.clip(x,y,w,h,r)
def choice(k):
    previous=gate.strip
    if getattr(previous,'_shore40',False):return
    @wraps(previous)
    def strip(v,t):
        if not 88.<t<88.114:return previous(v,t)
        distance=3.24*S(t,88.0,88.093)
        previous(Lip(v,distance),t)
        if k==2:
            p,s,r,y=gate.film(t)
            # Both registration marks belong to the stationary gate,
            # beyond the unrolled film. Respect their original dissolve.
            with v.at(960.,y,s,r):gate.roll.guide(v,t,p)
    strip._shore40=True
    gate.strip=strip
def install():choice(2)
