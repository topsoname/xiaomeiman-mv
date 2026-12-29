"""At the moonlit pier she feels the cat's cheek against her forearm.

Append after nearside265_pass and windtide46 on Snug81_02 [9825, 9885).
Frame numbers are at 60 fps. Coordinates are local to the together cel.
"""
from functools import lru_cache, wraps

import cv2
import numpy as np

import motion
import purring
import windtide46
from stagebody import Bone, Rxyz, bend, local, project, smooth


ROOT = local(523., 685., 2.)
NECK = local(432., 352., -7.)
ARM = local(557., 446., 15.)
ELBOW = local(565., 667., -53.)
HAND = local(632., 915., 17.)


def _ease(n, a, b):
    v = max(0., min(1., (n - a) / (b - a)))
    return v*v*v * (10. + v * (-15. + v*6.))


def _arc(n, a, b, c, d):
    return _ease(n, a, b) * (1. - _ease(n, c, d))


def _mix(a, b, t):
    return a + (b - a)*np.asarray(t)[..., None]


class _Answer:
    def __init__(self, n):
        # The kitten leans first. Give slightly at the elbow, then ease
        # toward it through the shoulder. Keep the chin on the moon.
        touch = _arc(n, 9832.5, 9842.3, 9854., 9870.3)
        chest = _arc(n, 9835., 9850.4, 9856.3, 9879.6)
        ear = _arc(n, 9839.1, 9855.3, 9858.4, 9880.1)
        lag = _arc(n, 9843.4, 9859.1, 9860.9, 9884.2)
        self.body = Bone(ROOT, Rxyz(2.95*chest, .38*1.73*chest, 1.73*chest), ROOT)
        self.crown = self.body.joint(NECK, Rxyz(3.24*ear, .18*.22*ear, .22*ear))
        self.tip = self.body.joint(NECK, Rxyz(3.24*lag, .18*.22*lag, .22*lag))

        # Two rigid links, with the wrist on the planks at every sample.
        # Let the cuff gather up the upper arm, leaving space for the ear.
        give = .385*touch + .615*chest
        pole = ELBOW - ARM + np.asarray([-13.5*give, 0., 0.])
        self.upper, self.lower, mid, _, error = bend(
            ARM, ELBOW, HAND, self.body(ARM), HAND, pole)
        assert error < 1e-5, error
        along = self.body(ARM) - mid
        self.gather = 4.*give*along / np.linalg.norm(along)

    def place(self, x, y):
        x, y = np.broadcast_arrays(x, y)
        part = smooth(y, 455., 666.)
        z = 15.*(1. - part) - 53.*part + 70.*smooth(y, 667., 905.)
        limb = local(x, y, z)
        bent = _mix(self.upper(limb), self.lower(limb), smooth(y, 598., 701.))
        hem = smooth(y, 518., 612.) * smooth(y, 713., 654.)
        bent += hem[..., None]*self.gather

        sleeve = 497. + .21*np.clip(y - 583., 0., 300.)
        arm = (smooth(y, 467., 544.) * smooth(x, sleeve - 31., sleeve + 19.)
               * smooth(y, 897., 804.) * smooth(x, 660., 631.))
        torso = smooth(y, 700., 519.) * (1. - .91*smooth(x, 350., 274.)*smooth(y, 398., 630.))
        torso *= 1. - smooth(x, 644., 681.) * smooth(y, 399., 547.)
        cloth = _mix(np.stack((x, y), axis=-1), project(self.body(local(x, y, 12.))), torso)
        posed = _mix(cloth, project(bent), arm)

        # The flower, profile and jaw ride together. Delay only the tips of
        # the bob. Its existing wind is added by the original motion rig.
        head = local(x, y, -8.)
        top = _mix(self.crown(head), self.tip(head), smooth(x, 542., 819.) * .77)
        neck = smooth(y, 376. + 50.*smooth(x, 495., 642.), 294. + 78.*smooth(x, 525., 679.))
        return _mix(posed, project(top), neck)


@lru_cache(24)
def _pose(n):
    return _Answer(n) if 9832.5 < n < 9884.2 else None


class _Motion(motion._Field):
    def __init__(self, size):
        super().__init__((150, 0, 948, 943), size, 8)
        self.u = self.x.astype('d')
        self.v = self.y.astype('d')
        # The top curl has clear space above it. Carry its whole arc.
        self.fade = self.edge[..., None]
        self.pose(lambda _: 0., 0., 0.)

    def evaluate(self, t, work):
        pose = _pose(t*60.)
        if pose is None:
            return self.base
        x, y = self.u, self.v
        # Inverse projection before the single native sample of the cel.
        for _ in range(3):
            p = pose.place(x, y)
            x = x + (self.u - p[..., 0])
            y = y + (self.v - p[..., 1])
        self.low[..., 0] = x - self.u
        self.low[..., 1] = y - self.v
        self.low *= self.fade
        self.low[self.v >= 897.] = 0.
        w, h = self.dims
        field = work[:w*h].reshape(h, w, 2)
        cv2.resize(self.low, (w, h), dst=field, interpolation=cv2.INTER_CUBIC)
        field += self.base
        return field


@lru_cache(1)
def _actor():
    def bind(rig):
        motion._bind(rig, 'together')
        motion.perform(rig, 'together')
        rig.fields.append(_Motion(rig.size))
    return motion._Rig('together', bind=bind)


class _Smile:
    """Her profile's last ink stroke shares the kitten's ear drawing."""
    def __init__(self, view, pose):
        self.view = view
        self.pose = pose

    def __getattr__(self, key):
        return getattr(self.view, key)

    def curve(self, ops, *args, **kw):
        if ops and ops[0] == (357.1, 250.7):
            q = np.fromiter((item for row in ops for item in row), float).reshape(-1, 2)
            p = self.pose.place(*q.T).ravel()
            moved = []
            j = 0
            for row in ops:
                moved.append(tuple(p[j:j + len(row)]))
                j += len(row)
            ops = moved
        return self.view.curve(ops, *args, **kw)


def install():
    original = motion._Rig.render
    if getattr(original, '_lean339', False):
        return
    ear = purring.ear
    plane = windtide46.plane

    @wraps(original)
    def play(self, canvas, t, *args, **kw):
        if self.name == 'together' and _pose(t*60.) is not None:
            return original(_actor(), canvas, t, *args, **kw)
        return original(self, canvas, t, *args, **kw)

    @wraps(ear)
    def smile(v, u, scene):
        pose = _pose(v.t*60.) if scene == 'dusk' else None
        return ear(_Smile(v, pose) if pose is not None else v, u, scene)

    @wraps(plane)
    def root(n, name):
        points, world = plane(n, name)
        pose = _pose(n)
        if pose is None:
            return points, world
        # Follow the sleeve at the two hidden anchors. Leave the depth of
        # each fold and both free ends in the existing wind simulation.
        shift = pose.place(603., 558.) - (603., 558.)
        fade = 1. - smooth(np.linspace(0., 1., points.shape[1]), .19, .61)
        return points + shift*fade[None, :, None, None], world

    play._lean339 = True
    motion._Rig.render = play
    purring.ear = smile
    windtide46.plane = root
