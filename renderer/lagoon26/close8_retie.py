"""Use the same aft-collar paper pattern inside the second viewfinder.
The body acts on an earlier pose clock here.  Bound the gate by film time
so the paper does not change when the viewfinder goes past that pose."""
import sunhands
from close8_hem import _Front

def install():
    Base=sunhands.Jacket
    if getattr(Base,'_close8_viewfinder',False):return
    class Jacket(Base):
        _close8_viewfinder=True
        def back(self,v):
            p=self.torso
            if not 67.115<v.t<69.98 or isinstance(p,_Front):
                return super().back(v)
            self.torso=_Front(p.actor,p.z,p.move,p.n)
            try:
                return super().back(v)
            finally:
                self.torso=p
    sunhands.Jacket=Jacket
