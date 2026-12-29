"""A smaller second breath in the outstretched hold, after the clasp is over."""
from math import sin, cos, radians
import numpy as np
import nautical
import suncurve as stage


def _arc(f):
    # Use the hand's existing clock: the right hand on screen still leads.
    start, crest, dip, end = 12521., 12597., 12689., 12810.
    if not start < f < end:
        return 0.

    def ease(x):
        return x*x*(3.-2.*x)

    early, late = .65, 2.9
    if f < crest:
        return -early*ease((f-start)/(crest-start))
    if f < dip:
        return -early+(early+late)*ease((f-crest)/(dip-crest))
    return late*(1.-ease((f-dip)/(end-dip)))


def _settle(a):
    v = _arc(a.t*60.)
    if not v:
        return
    # Keep the sleeve, shoulder and elbow anchors. Rotate on the original
    # hinge in mirrored character space, carrying the whole palm frame.
    angle = radians(v*(.94-.06*a.s))
    axis = stage.unit(np.cross(a.upper, a.fore))
    c, s = cos(angle), sin(angle)

    def roll(p):
        return p*c+np.cross(axis,p)*s+axis*(axis@p)*(1.-c)

    a.fore = roll(a.fore)
    a.wrist = a.elbow+stage.FORE*a.mirror*a.fore
    a.long = roll(a.long)
    a.rad = roll(a.rad)
    a.palm = roll(a.palm)


def install():
    previous = nautical.Arm
    if getattr(previous, '_stillwind167', False):
        return

    class Settled(previous):
        _stillwind167 = True

        def __init__(self, *args, **kw):
            super().__init__(*args, **kw)
            _settle(self)

    nautical.Arm = Settled
