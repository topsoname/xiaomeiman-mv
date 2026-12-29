"""Corner of the near eye on the held peace drawing.

Append to Blossom58_02 and Clover58_01, _02 and _03. Only the local clearing polygon changes.
Retain the original crop, iris, eyelid, lashes, blink timing and pose.
"""
from functools import lru_cache, wraps
import motion_eyes as eyes


@lru_cache(maxsize=2)
def _paper(points):
    # Three tips of the old open lash used to outlive the new moving one.
    # The two small turns at the bottom follow the hair instead of cutting
    # straight through its tapered end. Keep the other rim exactly as inked.
    return eyes._path(((373.,478.), (374.8,449.4), (382.,451.), (390.,448.))
                      + points[3:-1]
                      + ((385.,501.), (379.8,495.5), (376.,489.9), (373.,482.2)))


def install():
    draw = eyes._draw_eye
    if getattr(draw, '_eyelace142', False):
        return

    @wraps(draw)
    def near(c, name, eye, t, out, assets, close, side):
        if (name == 'peace' and side == 0 and 187.70 < t < 189.615
                and eye.clear[:3] == ((376,475), (376,455), (390,448))
                and eye.clear[-1] == (378,495)):
            assets = (assets[0], _paper(eye.clear), *assets[2:])
        return draw(c, name, eye, t, out, assets, close, side)

    near._eyelace142 = True
    eyes._draw_eye = near
