"""A glance back at the girl on the sill.

Append to SillPaw03 and SillPaw04. Keep the established blink, four
footfalls, painted reflections and the final handoff to the clock.
No new raster plates. Coordinates are the original 1920-unit paper.
"""
from dataclasses import replace
from functools import wraps
from math import atan2, cos, sin, radians

from paper import S, R
import sunwatch
import windowcat


# Angular corrections in degrees, four frames apart over the
# rising shoulder. The blink carries the dip. Keep the nose nearly
# level for her smile. Leave a second lift to lead into the camera tilt,
# fully back on the original pose by 1378, before the album exposure.
_PITCH = (1.776, 7.418, 12.161, 13.715, 14.583, 16.711, 18.043,
          14.827, 8.855, 4.4, 3.33, 2.98, 1.43)


def _incline(frame):
    """Uniform cubic B-spline with zero value and velocity at both ends."""
    q = (frame - 1322.) * .25
    total = 0.
    for i, pitch in enumerate(_PITCH):
        d = abs(q - i)
        if d < 1.:
            total += pitch * (4. - 6.*d*d + 3.*d*d*d)
        elif d < 2.:
            total += pitch * (2. - d)**3
    return total / 6.


def _sightline(r, n):
    # The girl is already looking down when the eye opens. Her iris
    # centre stays near (304, 470) in this shot. The mirrored cat
    # faces screen-left. Turn the eye back into the new local basis
    # so the same gaze does not overshoot as the neck continues up.
    amount = S(n, 1322., 1327.) * (1. - S(n, 1367., 1378.))
    if not amount:
        return 0., 0.
    theta = radians(r.turn)
    x = 1920. - r.origin[0] - r.zoom * (r.head[0] + 27.5*cos(theta) + .72*sin(theta))
    y = r.origin[1] + r.zoom * (r.head[1] + 27.5*sin(theta) - .72*cos(theta))
    bearing = atan2(y - 470., x - 304.) + theta
    return (1.95*cos(bearing) - 1.54)*amount, (.91 - 1.95*sin(bearing))*amount


# The two trailing strips and their gold and umber edges, in gait.draw
# and seawalk26.loose. The collar itself and the knot move with the head.
_EDGES = (((-36., 32.), R), ((-36., 35.), R),
          ((-42., 32.), 0xffffca82), ((-41., 40.), 0xffb52a28))


class _Visitor:
    def __init__(self, v, eye, angle):
        self.v = v
        self.eye = eye
        self.angle = angle

    def __getattr__(self, name):
        return getattr(self.v, name)

    def at(self, *args, **kw):
        # roselight26.peep uses this placement for the single profile
        # pupil under its eyelid clip. Carry the existing catches with it.
        if len(args) == 5 and abs(args[0]-1.54) < .0001 and abs(args[1]+.91) < .0001:
            dx, dy = self.eye
            return self.v.at(args[0]+dx, args[1]+dy, *args[2:], **kw)
        return self.v.at(*args, **kw)

    def curve(self, ops, c, *args, **kw):
        if self.angle and ops and (ops[0], c) in _EDGES:
            with self.v.at(-36., 37., 1., self.angle):
                self.v.c.translate(36., -37.)
                return self.v.curve(ops, c, *args, **kw)
        return self.v.curve(ops, c, *args, **kw)


def install():
    path, draw = windowcat.cue, sunwatch.visitor
    if getattr(path, '_daydream115', False):
        return

    @wraps(path)
    def cue(t):
        pose = path(t)
        n = 60.*t
        if not 1314. < n < 1378.:
            return pose
        r, phase, face, lid = pose
        a = _incline(n)
        # Lift round the collar attachment. The original neck bridge,
        # shoulder and paw constraints are evaluated on this rig as usual.
        head = (r.head[0] - .058*a, r.head[1] - .509*a)
        return replace(r, head=head, turn=r.turn-a), phase, face, lid

    @wraps(draw)
    def visitor(v, t):
        n = 60.*t
        if not 1314. < n < 1378.:
            return draw(v, t)
        a = _incline(n)
        # Part of the turn reaches the silk a little later than the knot.
        drag = a - _incline(n-3.5)
        slack = .591*a + .294*drag*(1. - S(n, 1370., 1378.))
        eye = _sightline(cue(t)[0], n)
        return draw(_Visitor(v, eye, slack), t)

    cue._daydream115 = True
    windowcat.cue, sunwatch.visitor = cue, visitor
