"""Let the short cheek curls catch the second gust before the longer nape.

Install after the two SmallWake56 shots. Hair and ink share the original
camera, head attachment, seven wind springs, surface material and exposure.
"""
from copy import copy
from functools import lru_cache, wraps

import numpy as np

import breeze6_pearl as pearl
import zephyrhead as head


def _ease(f, a, b):
    h = max(0., min(1., (f - a) / (b - a)))
    return h*h*h*(10. + h*(6.*h - 15.))


def _gust(f, start, top, end):
    return _ease(f, start, top) * (1. - _ease(f, top, end))


def _tip(skin):
    # Follow the gap between the very last curl and the shaded jaw.
    # The extra midpoints let the curl pass over the cheek without
    # pulling on the shadow. No change to the drawing or boundary vertices.
    xy = skin.coord
    faces = skin.faces.copy()
    pairs = []

    def index(x, y):
        d = (skin.x - x)**2 + (skin.y - y)**2
        j = int(d.argmin())
        if d[j] > .2:
            raise ValueError('Unexpected side portrait topology')
        return j

    # Split the entire row into staggered edges to retain triangle winding.
    for low, high in ((477.6, 483.9), (483.9, 483.9),
                      (490.2, 483.9), (490.2, 490.2),
                      (490.2, 496.6), (496.6, 496.6)):
        a, b = index(low, 518.3), index(high, 512.)
        hit = np.flatnonzero(np.any(faces == a, 1) & np.any(faces == b, 1))
        if len(hit) != 2:
            raise ValueError('Missing cheek edge')
        p = len(xy) + len(pairs)
        pairs.append((a, b))
        extra = faces[hit].copy()
        for row, face in enumerate(hit):
            faces[face, faces[face] == a] = p
            extra[row, extra[row] == b] = p
        faces = np.vstack((faces, extra))
    return np.array(pairs), faces


class _Locks:
    def __init__(self, x, y):
        s = head.smooth
        # The short curls are free between the line of the jaw, blush and
        # earlobe. All coordinates are local to the original head model.
        row = (490., 499., 505.6, 512., 515.1, 518.3, 524.65, 531.)
        a = np.interp(y, row, (399., 430., 445., 459., 469., 490.4, 510., 516.))
        b = np.interp(y, row, (438., 458., 469., 471., 480., 498.1, 524.5, 531.))
        guard = s(x, 413., 455.)*s(y, 363., 422.)*s(x, a, b)*s(y, 573., 530.)
        weight = .73*s(x, 541., 444.) + .27*s(x, 565., 525.)
        self.front = (guard*weight)[:, None]
        self.split = s(y, 425., 498.)
        self.curl = s(y, 519., 455.)
        self.nape = s(y, 297., 512.)
        self.tip = s(x, 956., 1188.)
        clear = s(x, 732., 868.)*s(y, 613., 591.)
        clear *= s(np.hypot(x-738., y-295.), 120., 268.)
        # A fixed patch around the anchored hairpin carries the match cut.
        clear *= s(np.hypot(x-728., y-243.), 107., 158.)
        self.arc = clear * .184 * (.568 + .277*self.nape)
        self.u, self.v = x-714., y-301.

    def motion(self, f):
        # Reuse the same pressure front. The exposed temple, then the
        # lower curl, turn out and return along slightly different arcs.
        a = (head.breeze((f+10.)/60.) - .064)/.804
        b = (head.breeze((f+3.25)/60.) - .064)/.804
        c = (head.breeze(f/60.) - .064)/.804
        enter = _ease(f, 3920., 3938.)
        end = 1. - _ease(f, 3982., 4001.)
        upper = .545*a[0]*enter*end + .455*_gust(f, 3923., 3952., 3991.)
        lower = .545*b[1]*enter*end + .455*_gust(f, 3931., 3960., 3998.)
        rest = 11.5*_gust(f, 3901.3, 3927., 3952.) + 2.5*_gust(f, 3976., 3991., 4007.)
        bend = upper + (lower-upper)*self.split
        x = 37.5*bend - rest*self.curl
        y = (20.3*(lower-upper) - 1.62*bend - .216*rest)*self.curl
        front = np.stack((x, y, .754*x - 1.15*y), -1)*self.front

        # Unroll the bob in depth, keeping some air under the last lock.
        wake = _ease(f, 3932., 3948.) * (1. - _ease(f, 3985., 4010.7))
        high = .35*_gust(f, 3932., 3961., 3999.) + .65*wake*c[1]
        main = .40*_gust(f, 3938., 3968., 4004.) + .60*wake*(c[4]+.15*(c[4]-c[6]))
        outer = .43*_gust(f, 3949., 3978., 4010.7) + .57*wake*c[6]
        outer *= _ease(f, 3938., 3952.)
        line = high + (main-high)*self.nape
        angle = self.arc*(line + (outer-line)*self.tip)
        sn, co = np.sin(angle), np.cos(angle)-1.
        back = np.stack((self.u*co+self.v*sn, -self.u*sn+self.v*co,
                         (-.6*self.nape+.26)*self.u*sn), -1)
        return front + back


@lru_cache(2)
def _dress(skin):
    copy_skin = copy(skin)
    pairs, faces = _tip(skin)
    extra = np.mean(skin.coord[pairs], 1)
    copy_skin.idx = faces.ravel().tolist()
    copy_skin.uv = skin.uv + [head.sk.Point(*xy) for xy in extra]
    locks = _Locks(*np.vstack((skin.coord, extra)).T)

    def place(q):
        pos = skin.place(q)
        points = np.vstack((pos, np.mean(pos[pairs], 1)))
        return points + locks.motion(60.*q.t) @ q.head.r.T

    copy_skin.place = place
    return copy_skin


def install():
    prior = pearl.Skin.act
    if getattr(prior, '_bloom327', False):
        return

    @wraps(prior)
    def act(self, v, q):
        if 3901.3 < 60.*q.t < 4010.7:
            return prior(_dress(self), v, q)
        return prior(self, v, q)

    act._bloom327 = True
    pearl.Skin.act = act
