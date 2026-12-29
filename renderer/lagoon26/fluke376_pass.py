"""A cloud swimming into its flukes. Append after each birth cel's base stack.

Floss77_01 + Floss77_02 keep #239. DawnFluke61_03 keeps #61 without #239.
All timing below uses fractional 60 Hz frames, including shutter samples.
"""
from copy import copy
from functools import wraps

import numpy as np
import butterfluke61 as whale
from paper import S

BIRTH = 41
FIRST = 2352.65
LAST = 2376.72


def _lead(f):
    """Follow the first stroke through the back half of the silhouette."""
    if not FIRST < f < 2373.28:
        return 0.
    release = .14*S(f, 2366.26, 2361.46) + .86*S(f, 2373.28, 2365.23)
    return 20.65*S(f, FIRST, 2360.43)*release


def _fan(f, side):
    if side > 0:
        return 10.9*S(f, 2354.64, 2369.17)*S(f, 2376.31, 2370.32)
    return 10.9*.87*S(f, 2357.68, 2370.77)*S(f, LAST, 2370.97)


def install():
    form, dorsal = whale.form, whale.dorsal
    patch, two = whale.patch, whale.two
    if getattr(form, '_fluke376', False):
        return
    if whale.pick != BIRTH:
        raise RuntimeError('fluke376_pass requires butterfluke61 birth variant 41')

    @wraps(form)
    def follow(t, w, k):
        d, j, a, fan, origin, axis = form(t, w, k)
        lead = _lead(t*60.)
        if lead and k == BIRTH and whale.pick == BIRTH:
            # Both half-contours share their last vertebra. The forward
            # landmarks and the candy stick stay on their original curves.
            station = np.r_[np.linspace(0., 1., j+1), np.linspace(1., 0., len(d)-j-1)]
            u = np.clip((station-.516)/.439, 0., 1.)
            d = d - lead*(u*u*(3.-2.*u))
        return d, j, a, fan, origin, axis

    @wraps(dorsal)
    def attached(w):
        points = dorsal(w)
        if whale.pick != BIRTH:
            return points
        f = w.v.t*60.
        lead = _lead(f)
        if lead:
            # The fin appears through a contour changing from sugar to skin.
            # Track its upper surface station so the reveal stays at f2366.
            fraction = .30 + .444*S(f, 2366.86, 2354.75) + .071*S(f, 2367.15, 2372.66)
            points = points.copy()
            points[:, 0] -= lead*fraction
        return points

    @wraps(patch)
    def bank(f, i, k):
        p, light = patch(f, i, k)
        if whale.pick != BIRTH or k != (BIRTH-10)%3 or not FIRST < f < LAST:
            return p, light
        angle = _fan(f, i)
        if not angle:
            return p, light
        # Work in #61's final bone frame, before camera projection. Keep
        # each control at its full spatial radius about the 18-unit hinge.
        u = np.clip((p[:, 1]-19.)/128., 0., 1.)
        opening = np.deg2rad(angle)*(.66 + (1.-.66)*u*u*(3.-2.*u))
        c, s = np.cos(opening), np.sin(opening)
        x, y = p[:, 0]-18., p[:, 1]
        bent = p.copy()
        bent[:, 0] = 18. + x*c - y*s
        bent[:, 1] = y*c + x*s
        # Roll slightly away as the two tips spread, then let them
        # settle independently into the established swimming cycle.
        roll = opening*i*(.338 + .232*S(f, 2365.5, 2373.4))
        c, s = np.cos(roll), np.sin(roll)
        y, z = bent[:, 1].copy(), p[:, 2]
        bent[:, 1], bent[:, 2] = y*c-z*s, z*c+y*s
        return bent, light

    @wraps(two)
    def sky(self, f, k):
        if k == BIRTH and whale.pick == BIRTH and 2353.43 < f < 2369.43:
            q = .918*(S(f, 2353.43, 2360.68)*S(f, 2369.43, 2360.68))
            self = copy(self)
            self.mid = whale.mix(self.mid, 0xff9fcdf3, q)
            self.low = whale.mix(self.low, 0xff638fca, q*.862)
        return two(self, f, k)

    follow._fluke376 = True
    whale.form, whale.dorsal = follow, attached
    whale.patch, whale.two = bank, sky
