"""Optional final tuck at the far jaw key. Install after noon36_turn."""
from functools import wraps

import skia as sk
import crossover


def install():
    if getattr(crossover, '_noon36_seam', False):
        return
    old = crossover.matte

    @wraps(old)
    def matte(frame):
        p = old(frame)
        if frame != 11382:
            return p
        # Follow the underside of the jaw to where it meets the ink of
        # the hair. Keep the falling lock, collar and eye on their own
        # exposures. This leaves the final shadow on just one cel.
        jaw = sk.Path()
        jaw.addPoly([(571., 751.), (532., 738.), (507.5, 715.),
                     (506.7, 700.), (505., 697.), (505., 692.),
                     (534., 705.), (583., 721.)], True)
        return sk.Op(p, jaw, sk.PathOp.kDifference_PathOp)

    crossover.matte = matte
    crossover._noon36_seam = True
