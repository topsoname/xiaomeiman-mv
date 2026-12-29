"""The supporting hand in the night flight. Install last on Sailor01 and Blackberry01.

The kitten rests over the thumb. Give the other fingers the same readable
grouping as the later whale ride. Work in cel coordinates before arm tuck,
paw pressure, tail follow-through and light, leaving the silhouette intact.
"""
from functools import wraps
from paper import sk, shape
from motion_eyes import _surface
import motion


def _cradle(out):
    surface = _surface(out)
    canvas = surface.getCanvas()
    paint = sk.Paint(AntiAlias=True, Color=0xfffff3e5, BlendMode=sk.BlendMode.kSrcATop)
    # Trade the shorthand crease for the three curves. Neither patch
    # reaches the edge of the hand or the kitten's front paws.
    canvas.drawPath(shape((366.2,562.1),(377.6,562.6),(387.5,574.4),(388.2,587.2),
                          (374.3,586.5),(364.2,571.6),()), paint)
    canvas.drawPath(shape((357.76,580.),(360.4,581.4),(365.7,591.3),(363.6,596.1),
                          (358.4,593.3),(357.1,586.),(357.18,582.8),()), paint)
    # Unequal arcs around the kitten, shortening towards the little
    # finger. The middle separation clears the line of the tail.
    paint.setColor(0xff172644)
    canvas.drawPath(shape((356.92,555.63),(361.89,566.21,378.15,568.95,389.54,577.97),
                          (374.94,574.24,361.48,569.65,355.78,559.94),()), paint)
    canvas.drawPath(shape((353.77,574.74),(361.21,585.63,373.83,588.32,385.63,597.51),
                          (372.55,593.86,359.04,588.48,353.88,579.51),()), paint)
    canvas.drawPath(shape((357.63,597.76),(363.07,605.44,372.48,606.99,380.75,613.34),
                          (370.86,611.92,362.33,606.64,358.77,602.17),()), paint)


def install():
    previous = motion.animate_face
    if getattr(previous, '_noon48_palm', False):
        return
    @wraps(previous)
    def ink(name, t, out, outside, mirrored=False):
        result = previous(name, t, out, outside, mirrored)
        if name == 'swim' and 145.0 < t < 148.15 and not outside(349.,550.,398.,621.):
            _cradle(out)
        return result
    ink._noon48_palm = True
    motion.animate_face = ink
    motion._rig.cache_clear()
