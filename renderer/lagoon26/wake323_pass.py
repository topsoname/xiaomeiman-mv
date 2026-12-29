"""The opening kitten notices the button before reaching for it.

Keep the chest, whisker roots, sightline and expression in the original
performance. Only the ear next to the release turns into the red accent.
"""
from dataclasses import replace
from functools import wraps

import harbour


def _sweep(f, start, end):
    t=max(0.,min(1.,(f-start)/(end-start)))
    return t*t*t*(10.+t*(6.*t-15.))


class _Notice:
    """A swivel about the existing ear base, before perspective projection."""
    def __init__(self, face, f):
        # Substitute this cue for the inward perk on this side. The
        # opposite ear and the head keep their original arcs.
        self.rest=harbour.Head(replace(face.q,near=0.))
        w=_sweep(f,158.55,170.96)*(1.-_sweep(f,171.11,191.15))
        self.turn=harbour.Rxyz(15.2*w,-25.1*w,-23.2*w)

    def ears(self, side):
        cup=self.rest.ears(side)
        pivot=cup.move(harbour.vec(0.,0.,0.))
        def swing(points):
            return (cup.move(points)-pivot)@self.turn.T+pivot
        return harbour.Board(swing,cup.z)


def install():
    ink=harbour.Head.ear
    if getattr(ink,'_wake323',False):
        return

    @wraps(ink)
    def ear(self, v, s, w):
        f=60.*v.t
        if s==-1 and 158.55<f<191.15:
            return ink(_Notice(self,f),v,s,w)
        return ink(self,v,s,w)

    ear._wake323=True
    harbour.Head.ear=ear
