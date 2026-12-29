"""Keep the kitten's rounded tail as the arm tucks in. Append after close7_collar.

The sky pose has two overlapping lattices, one for the tail and one for
the girl's supporting arm. At the peak of the tuck their sum folds at the
very tip. Read the existing motion of both, keep the base beside the hand,
and let the end take its direction from the original sweep.
"""
from functools import wraps
from math import atan2, sin, cos
import numpy as np
import motion
from paper import S

def _bind(rig):
    by_rect = {f.rect:f for f in rig.fields}
    swing = by_rect[222,418,206,283]
    tuck = by_rect[218,298,621,486]
    sweep, carry = swing.evaluate, tuck.evaluate
    # Both fields contain this small rectangle in the original cel.
    xs, ys = 248, 428
    x = np.arange(xs, 384, dtype=np.float32)[None,:]
    y = np.arange(ys, 588, dtype=np.float32)[:,None]
    def roi(field):
        i,j,_,_ = field.rect
        return np.s_[ys-j:588-j, xs-i:384-i]
    def point(a,i,j):
        return a[j-ys,i-xs]
    a,b = roi(swing),roi(tuck)
    ease = motion._ease
    weight = ease(248.,273.,x)*ease(439.,459.,y)*ease(588.,541.,y)
    reach = (.307+.693*ease(498.,568.,y))[:,:,None]
    taper = ease(489.,554.,y)
    limit = 354. - 12.*taper - x
    seen = None

    def swinging(t,work):
        nonlocal seen
        grid = sweep(t,work)
        seen = (t,grid) if 146.308 < t < 147.932 else None
        return grid

    def carrying(t,work):
        nonlocal seen
        grid = carry(t,work)
        if seen is None or seen[0] != t:
            return grid
        s = seen[1][a] - swing.base[a]
        seen = None
        q = grid[b] - tuck.base[b]
        old = s + q
        # Fit a rotation to the shoulder of the tail and its free end.
        # Keep a little of the bend through the middle of the old stroke.
        dx,dy = point(old,346,578)
        arm = point(q,374,550)
        tx,ty = point(s,307,494) + .307*arm
        theta = atan2(-84.,-28.) - atan2(-84.+dy-ty,-28.+dx-tx)
        c,h = cos(theta)-1.,sin(theta)
        u,w = x-346.+dx,y-578.+dy
        arc = np.stack((dx+u*c-w*h,dy+w*c+u*h),axis=-1)
        bend = s[:,307-xs:308-xs] + reach*arm
        target = .61*arc + .39*bend
        # Use the already moving outline as the boundary. A screen-fixed
        # cutoff here can pull the nose into the gap on the opposite beat.
        target[:,:,0] = np.minimum(target[:,:,0],limit)
        part = weight*ease(364.-16.7*taper,352.-16.8*taper,x+old[:,:,0])
        gate = S(t,146.308,146.56)*(1.-S(t,147.653,147.932))
        grid[b] += (target-old)*(gate*part)[:,:,None]
        return grid
    swing.evaluate = swinging
    tuck.evaluate = carrying

def install():
    prior = motion.perform
    if getattr(prior,'_shore38_tail',False):
        return
    @wraps(prior)
    def perform(rig,name):
        prior(rig,name)
        if name == 'swim':
            _bind(rig)
    perform._shore38_tail = True
    motion.perform = perform
    motion._rig.cache_clear()
