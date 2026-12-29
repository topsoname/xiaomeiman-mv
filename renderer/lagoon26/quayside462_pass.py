"""#462 F. Show a narrow, unbroken strip of timber between hem and legs.

Append to the night wharf reels after mooring38 and shoelast38. Keep the
seat plane, pose, heel, bolt positions and all animation on the original rig.
"""
from copy import copy
from functools import wraps


def install():
    import mooring38 as wood
    import shoelast38 as shoes
    import wharf

    draw = wood.Wood.stringer
    light = shoes.Reflected.__init__
    if getattr(draw, '_quayside462', False):
        return

    class Beam(wharf.Seat):
        def uv(self, x, y, z):
            # The lower arris and its reflected line share the same drop.
            # The top, end ties, planks and the rest of the pier use the old seat.
            if y in (1047., 1054.):
                y += 18.
            return super().uv(x, y, z)

    @wraps(draw)
    def stringer(self):
        if not self.s.night or not 9767.7 < self.here < 9972.3:
            return draw(self)
        rail = copy(self)
        rail.s = Beam(self.s.camera, True)
        rail.p = rail.s.uv
        return draw(rail)

    @wraps(light)
    def reflected(self, u, grade):
        light(self, u, grade)
        if 9767.7 < self.tick < 9972.3:
            # The exposed portion begins a little lower in the old penumbra.
            self.glaze = self.glaze.set(deep=1.18)

    stringer._quayside462 = True
    wood.Wood.stringer = stringer
    shoes.Reflected.__init__ = reflected
