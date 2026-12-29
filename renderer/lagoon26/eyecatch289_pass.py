"""Hold the turning portrait just long enough for the kitten to see her.

Append to Tuck82_08, Tuck82_09 and the first two UnderPier57_05 blocks.
Only the vertical rise behind the camera and the portrait opacity change.
"""
from functools import wraps

from indicate import keys
import lensmount
import notice
from paper import S, arrive
import shorefocus


# Advances relative to frame 10900, in frames. The kitten almost waits
# with its eyes just above the case, then rises the rest of the way.
_RISE = (
    (14., 0., 0.),
    (20., 6.28, .38),
    (25., 8.40, .40),
    (28.5, 9.65, .18),
    (32.5, 8.77, -.81),
    (36.2, 5.69, -.77),
    (44., 2.76, -.19),
    (59.75, 0., 0.),
)


def install():
    original = shorefocus.see
    negative = lensmount.negative
    if getattr(original, '_eyecatch289', False):
        return

    @wraps(original)
    def see(v, t, style=2):
        f = 60. * v.t - 10900.
        if not 19.25 < f < 59.75 or abs(v.t - lensmount.START - t) > 1.e-7:
            return original(v, t, style)

        # Only change the 444-unit lift in notice.Take. Leave the blink,
        # lateral lean, muzzle, ear flex, breathing and shutter gaze on the
        # original clock. The pads remain hidden at this point.
        q = notice.Take(t, style)
        early = t + keys(f, _RISE) / 60.
        delta = 444.j * (arrive(t, .183, 1.248) - arrive(early, .183, 1.248))
        q.head += delta
        q.body += delta
        q.tie += delta
        with v.at():
            v.clip(-396, -616, 793, 441)
            notice.neck(v, q)
            notice.head(v, q)

    @wraps(negative)
    def reflection(v, u, k, opacity=1.):
        # Keep the existing optical projection, iris, plate and light streak.
        # The image clears the centre as the first glint arrives.
        if .397 < u < .711 and abs(v.t - lensmount.START - u) < 1.e-7:
            opacity = (1. - S(60. * v.t - 10900., 31.6, 42.62)) ** 1.3
        return negative(v, u, k, opacity)

    see._eyecatch289 = True
    shorefocus.see = see
    lensmount.negative = reflection
