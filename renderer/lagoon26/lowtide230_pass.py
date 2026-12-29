"""A single, quiet refocus from the moon to the water in the night duet.

V48 plus this pass, on the native noon25 / noon50 pose stack.  The upper
joints act in the moving shoulder frame. The planted wrist, camera, seat,
existing ribbons and moonlight are still resolved by their original passes.
There is no image-space transformation of the rendered figure or background.
"""
from functools import lru_cache, wraps
from math import sin, cos, radians

from motion import _ease as ease
from paper import Paper, sk, sampler, S
import motion
import purring
import wharf
import noon25_witness as gaze
import noon50_lilt as lilt


def _pitch(t):
    # The light clears the moon at f9904 and meets the water at f9932.4.
    # Finish the turn in the first ring, before the camera leaves the pair.
    n = 60. * t
    a, x, y = gaze.head(t)
    earlier = .8 * S(n, 9900., 9924.)
    lead = gaze.head(t + earlier / 60.)[0]
    follow = S(n, 9902.2, 9938.2) ** 1.19
    arc = lead - a - 18.6 * follow

    # A second pivot behind the ear, 13 units above the original joint,
    # carried in its local frame. Tuck the chin, keeping the nape full.
    A = radians(a)
    B = A + radians(arc)
    dx = 13. * (sin(A) - sin(B))
    dy = 13. * (cos(B) - cos(A))
    return a + arc, x + dx - 5. * follow, y + dy - 3.4 * follow


def _kitten(t):
    # A shorter, earlier turn. The independent ear flick and tail keep
    # their old key poses around the instant the star hits the sea.
    return -15.5 * S(60. * t, 9901., 9934.7) ** 1.12, 0., 0.


def _bind(rig):
    lilt._bind(rig)
    shoulder = next(f for f in rig.fields if isinstance(f, lilt._Shoulders))

    # Compose the difference of two inverse joint transforms on the same
    # lattice as her mouth and temple. The original ink is sampled once.
    # The small curl at the crown needs clear space to travel to the left.
    f = motion._Field((159, 0, 924, 463), rig.size, 4)
    rig.fields.insert(rig.fields.index(shoulder), f)
    shoulder.attached = (*shoulder.attached, f)
    x, y = f.x, f.y
    jaw = 1. - ease(339., 389., x)
    rear = ease(436., 591., x)
    locks = ease(535., 818., x)
    neck = ease(356. + 24. * rear + 34. * locks + 12. * jaw,
                302. - 74. * rear + 28. * jaw, y)

    neck *= 1. - (1. - ease(356., 396., x)) * ease(326., 344., y)

    # Keep the profile and the pin together, let progressively freer hair
    # follow the roll in depth. No turn reaches the striped collar below.
    top = ease(38., 133., y)
    crown = ease(441., 669., x)
    reach = neck * (.632 + .368 * top) * (1. - .207 * ease(500., 833., x))
    fall = ease(1., 57., y) * neck * (.51 + .49 * top)
    fall *= 1. - .68 * ease(414., 683., x) - .19 * ease(620., 852., x)
    for weight, delay in ((1. - crown, 0.), (crown * (1. - locks), .046),
                          (crown * locks, .147)):
        f.edge_x = f.edge * reach * weight
        f.edge_y = f.edge * fall * weight
        gaze.hinge(f, gaze.GIRL, gaze.head, -1., delay)
        gaze.hinge(f, gaze.GIRL, _pitch, 1., delay)

    # Extend the existing cat-head rig. The ribbons and the underside
    # of the chin have separate support. Carry the two whisker roots
    # without borrowing any of the wind-blown red tie behind them.
    g = next(f for f in rig.fields if f.rect == (630, 527, 312, 236))
    sill = 590. - 37. * ease(645., 735., g.x)
    fur = ease(sill, sill + 17., g.y) * ease(704., 641., g.y)
    near = .21 * ease(718., 678., g.x) * ease(692., 673., g.y)
    far = .595 * ease(815., 843., g.x) * ease(874., 858., g.x) * ease(690., 662., g.y)
    # Keep both whisker tips local, including once the baked sleeve
    # and its ribbon have passed beyond the visible right edge.
    cheek = ease(655., 679., g.x) * ease(695., 682., g.y) * ease(577., 602., g.y + .43 * (g.x - 675.))
    whiskers = (near + far) * ease(652., 682., g.x) * ease(588., 621., g.y)
    gaze.hinge(g, gaze.CAT, gaze.muzzle, -fur * cheek)
    gaze.hinge(g, gaze.CAT, _kitten, fur * cheek + (1. - fur) * whiskers)


@lru_cache(maxsize=1)
def _player():
    return motion._Rig('together', bind=_bind)


class _Marks:
    """Use forward joint transforms for the two hand-inked details."""
    def __init__(self, v):
        self.v = v

    def curve(self, points, *args, **kwargs):
        v = self.v
        if points[0] == (357.1, 250.7):
            pivot = gaze.GIRL
            angle, x, y = _pitch(v.t)
            dx, dy = lilt._neck(v.t)
            x += dx
            y += dy
        else:
            pivot = gaze.CAT
            angle, x, y = _kitten(v.t)
        with v.at(pivot[0] + x, pivot[1] + y, 1., angle):
            v.c.translate(-pivot[0], -pivot[1])
            return v.curve(points, *args, **kwargs)


def _seated(v, u):
    from backpleat import sea_collars
    pix, surface, _ = wharf.plate()
    c = surface.getCanvas()
    c.clear(0)
    q = Paper(c, v.t)
    with q.at():
        mask = sk.Path()
        turn = sk.Matrix.RotateDeg(_kitten(v.t)[0], sk.Point(*gaze.CAT))
        purring.old_ear().transform(turn, mask)
        for edge in (wharf.edge(), purring.unhook(), mask):
            q.clipshape(edge, True)
        _player().render(c, v.t, sea_collars(3), 1024., 1536.,
                         sk.Paint(AntiAlias=True), sampler('linear'))
    purring.ear(_Marks(q), u, 'dusk')
    purring.rump(q)
    purring.tail(q, purring.wrap(u, 'dusk'))
    return pix, surface


def install():
    prior = gaze.stage
    if getattr(prior, '_lowtide230', False):
        return
    if not getattr(prior, '_noon50_lilt', False):
        raise RuntimeError('Apply noon25_witness and noon50_lilt before lowtide230_pass')

    @wraps(prior)
    def stage(v, u):
        # Do not release the pose until the foreground has cleared the
        # right edge. The condition is on exposure time, also at 4K.
        if 9900.49 < 60. * v.t < 9967.6 and abs(v.t - u - 163.01) < .0001:
            return _seated(v, u)
        return prior(v, u)

    stage._lowtide230 = True
    gaze.stage = stage
