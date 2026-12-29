"""ZephyrPearl01. Catch one falling bead, then follow the returning cloud.
Only the aim of the existing eyes changes. The two blinks, roll, forehead
contact and path of the spray all use the original drizzlemate clock.
"""
from dataclasses import dataclass, fields, replace
from functools import cached_property
import drizzlemate as cat
from harbour import Head
from peepstage import Bust
from paper import S, lerp


def _watch(t, home):
    # Acquire as the drop leaves the cloud. The head continues along its
    # existing arc, so lead the change in head direction by a few frames.
    catch = S(t, 34.505, 34.657)
    turn = S(t, 34.723, 34.892)
    bead = complex(-.343 + .266*turn, home.imag - .158 + .042*turn)
    gaze = lerp(home, bead, catch)

    # Switch to the leeward spray under closed lids. The cloud is still
    # above and to the right when her face turns back against the wind.
    settle = S(t, 35.141, 35.365)
    away = S(t, 35.557, 35.799)
    spray = complex(.599 - .304*settle + .436*away,
                    home.imag - .114*(1.-settle))
    gaze = lerp(gaze, spray, S(t, 34.92, 35.))
    return lerp(gaze, home, S(t, 35.803, 35.84))


class _Eyes(Head):
    def __init__(self, pose, focus):
        super().__init__(pose)
        self.focus = focus

    def eye(self, v, s, level):
        # The nearby drop lies between the two eye axes. Use the same
        # iris drawing, clipping shape, glints and lids on both sides.
        pose = replace(self.q, target=self.q.target - s*self.focus)
        Head(pose).eye(v, s, level)


@dataclass(frozen=True)
class _Kitten(Bust):
    focus: float = 0.

    @cached_property
    def head(self):
        return _Eyes(self.pose, self.focus)


def install():
    old = cat.at
    if getattr(old, '_shore34', False):
        return

    def at(t):
        p, b = old(t)
        if not 34.505 < t < 35.84:
            return p, b
        pose = replace(b.pose, target=_watch(t, b.pose.target))
        # Focus arrives after the first change of direction. Release it
        # only once the eyes are fully shut.
        q = S(t, 34.529, 34.761)*(1.-S(t, 34.935, 35.021))
        if q == 0.:
            return p, replace(b, pose=pose)
        focus = q*.496*(1.-.092*S(t, 34.8, 34.915))
        parts = {f.name: getattr(b, f.name) for f in fields(Bust) if f.name != 'pose'}
        return p, _Kitten(pose=pose, focus=focus, **parts)

    at._shore34 = True
    cat.at = at
