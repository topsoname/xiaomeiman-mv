"""Pause the fifth print in view before its swimmer crosses the paper.

Append after wake254_pass in the four overlapping V76 reels. The print and
the whale use the same projection. Their exposure, crossfade, body rig,
release order, moon, rider and other cards still belong to the original shot.
"""
from functools import wraps
import album
import wake254_pass as wake
from paper import S, lerp

SETTLE = 10391.65
RETURN = 10411.9
# Design coordinates of the held photograph at 1920 wide.
CX, CY, WIDTH, ROLL = 118.*60./11., 163.2*60./11., 59.85*60./11., 8.4


def _slide(source, x, y, width, roll):
    depth = 340.*album.F/width
    return album.Slide(4, (x-960.)*depth/album.F, (y-540.)*depth/album.F,
                       depth, 340., source.yaw, source.pitch, roll,
                       footprint=source.footprint)


def install():
    original = wake.selected
    if getattr(original, '_liftprint465', False):
        return

    @wraps(original)
    def selected(n, u):
        m = original(n, u)
        # #254 queries the release pose for the animal even after the
        # backing has begun to fall. The album clock still runs in both.
        at = max(n, (171.79+u)*60.) if n == wake.WAKE else n
        if not wake.PULL < at < RETURN:
            return m
        if at < wake.WAKE:
            src = album.pose(4, u)
            x, y = src.point()
            a = S(at, wake.PULL, SETTLE)
            return _slide(m, lerp(x, CX, a), lerp(y, CY, a),
                          lerp(340.*album.F/src.z, WIDTH, a), lerp(src.roll, ROLL, a))

        # Follow the original planes out of the hold. Horizontal and
        # vertical returns overlap so the nose keeps travelling to the left.
        anchor = m if n == wake.WAKE else original(wake.WAKE, u)
        x0, y0 = anchor.point()
        x, y = m.point()
        sx = 1.-S(at, 10399.4, 10410.4)
        sy = 1.-S(at, 10400.7, RETURN)
        sz = 1.-S(at, 10399., 10411.)
        zoom = 1.+(WIDTH*anchor.z/(340.*album.F)-1.)*sz
        return _slide(m,
                      x0+(CX-x0)*sx+(x-x0)*zoom,
                      y0+(CY-y0)*sy+(y-y0)*zoom,
                      (340.*album.F/m.z)*zoom,
                      m.roll+(ROLL-anchor.roll)*sz)

    selected._liftprint465 = True
    wake.selected = selected
