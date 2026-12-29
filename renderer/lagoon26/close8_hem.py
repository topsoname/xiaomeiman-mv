"""Keep the aft corner of the sailor collar inside the red disc.
Use the existing chest projection and sleeve occlusion during both gusts
and on the camera lift.  The in-front scarf and its two paths stay intact."""
import dayblouse, sunhands

class _Front(dayblouse.Plate):
    def mark(self, v, ops, c=dayblouse.NAVY):
        if ops[0] == (898.,646.) and ops[1][-2:] == (982.,832.):
            # Preserve the very same upper Bezier, including its existing
            # subdivision.  Its shoulder is still in view at the next cut.
            cut=self.path([(1015.,759.),(970.,799.),
                           (961.,807.,939.,822.,914.,832.),
                           (830.,870.),(830.,900.),(1015.,900.),()])
            with v.at():
                v.clipshape(cut,True)
                return super().mark(v,ops,c)
        return super().mark(v,ops,c)

def install():
    Base=sunhands.Jacket
    if getattr(Base,'_close8_back_corner',False):return
    class Jacket(Base):
        _close8_back_corner=True
        def __init__(self,q):
            super().__init__(q)
            if 7.03<q.t<13.99:
                p=self.torso
                self.torso=_Front(p.actor,p.z,p.move,p.n)
    sunhands.Jacket=Jacket
