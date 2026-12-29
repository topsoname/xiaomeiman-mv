"""Let the metal back emerge as the portrait moves into the front glass.

The quay is farther away. Bring it into focus behind the reveal, with
the foot of the lens already close to it before the kitten looks up.
All clocks are measured from the original 181.666 s pivot.
"""
from contextlib import contextmanager
from dataclasses import replace
from functools import wraps

from indicate import keys
from paper import S, sk, rect4
import shorefocus as shore

# Advance the start of the pull, then spend the extra time on the
# shoulder of the move. Preserve the dancer, lettering and cat's gaze.
_A, _B = 2.81, 3.59
_EASE = (
    (.04, 0., 0.), (4.8, .452*_A, .127*_A), (10.1, _A, 0.),
    (15.05, .686*_A, -.31), (22.1, -.248*_B, -.385),
    (27.87, -.816*_B, -.272), (30.7, -_B, -.106),
    (34.61, -.988*_B, .22), (43., 0., 0.),
)


def height(f):
    """Constant dolly velocity, eased to rest over the last 15 frames."""
    speed = 168. / (36.4 - .37 - 7.5)
    if f <= 21.4:
        return 168. - speed*(f - .37)
    t = max(0., (36.4 - f) / 15.)
    return speed*15.*t**3*(1. - .5*t)


@contextmanager
def back_plane(v, rect, radius, opacity=1., edge=sk.TileMode.kDecal):
    blur = radius > .008
    if not blur and opacity >= 1.:
        yield
        return
    p = sk.Paint()
    if blur:
        p.setImageFilter(sk.ImageFilters.Blur(radius, radius, edge))
    p.setAlphaf(opacity)
    v.c.saveLayer(rect4(*rect), p)
    try:
        yield
    finally:
        v.c.restore()


def install():
    path = shore.camera_path
    coast = shore.seaside
    case = shore.camera_case
    if getattr(path, '_mooring302', False):
        return

    @wraps(path)
    def move(u):
        f = u*60.
        exact = path(u)
        if not .04 < f < 43.:
            return exact
        delta = keys(f, _EASE)
        plate = .876*S(f, .39, 8.91)*(1. - S(f, 9., 21.14))
        track = path(u + delta/60.)
        housing = path(u + (delta + plate)/60.)
        glass = path(u + delta*.96/60.)
        return replace(track, turn=exact.turn, red=glass.red, lens=glass.lens,
                       body=housing.body)

    @wraps(case)
    def housing(v, *args, **kw):
        f = (v.t - 181.666)*60.
        if f < .04 or f >= 18.6:
            return case(v, *args, **kw)
        blur = 7.4*(1. - S(f, 5., 18.6))
        with back_plane(v, (-631., -380., 1262., 770.), blur):
            return case(v, *args, **kw)

    @wraps(coast)
    def seaside(v, u, r=1.):
        f = u*60.
        if f < 0. or f >= 36.4:
            return coast(v, u, r)
        y = height(f)
        opacity = S(f, .12, 22.35)
        if not opacity:
            return
        blur = 10.4*(1. - S(f, 0., 34.25))
        with v.at(0., y - 484.*(1. - r)):
            # Give the quay its actual offset for the contact shadow.
            with back_plane(v, (-28., 527., 1976., 912.), blur, opacity, sk.TileMode.kClamp):
                return coast(v, u, 1. - y/484.)

    move._mooring302 = True
    shore.camera_path = move
    shore.seaside = seaside
    shore.camera_case = housing
