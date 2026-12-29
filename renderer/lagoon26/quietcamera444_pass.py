"""Let the red pennant clear the curved horizon before the linen rises.
Append after weft272_pass + lash349_pass on V71 DawnStar89_05 through _08.
All times use original continuous 60 Hz frame coordinates, including shutter.
"""
from functools import wraps
import daytide
from paper import S

_OPEN = 9330.42
_READ = 9345.36
_FREE = 9368.42


def install():
    view = daytide.Daybreak
    original, course = view.__init__, view.liner
    if getattr(original, '_quietcamera444', False):
        return

    @wraps(original)
    def camera(self, t):
        original(self, t)
        f = t*60.
        if _OPEN < f < _FREE:
            # Open the iris a little sooner, on the original optical axis.
            # No change to the face performance or the reflected sun's track.
            leave = 1.-S(f, _READ, _FREE)
            self.mag *= 1.+.116*S(f, _OPEN, _READ)*leave

    @wraps(course)
    def approach(self):
        pose = course(self)
        f = self.t*60.
        if not _OPEN < f < _FREE:
            return pose
        x, y, angle, k = pose
        # The ship plane leads the pull. Let the source zoom catch up while
        # its pennant holds. The wake and both weft edges share this pose.
        leave = 1.-S(f, _READ, _FREE)
        k *= 1.+.30*S(f, _OPEN, _READ)*leave**4
        return x, y, angle, k

    camera._quietcamera444 = True
    view.__init__, view.liner = camera, approach
