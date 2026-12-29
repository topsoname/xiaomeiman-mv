"""Sill at daybreak. Give the advancing hind paw the space just
vacated by the forepaw, using the same roll as the quay and the sand.
Both occlusion and cast shadows consume windowcat.cue before the cel.
"""
from dataclasses import replace
from functools import wraps

import windowcat
from noon9_stride import clearance


def follow(r,phase):
    # Nine visible exchanges, near pair first and last. Enter the first
    # rear swing on take-off, leave the last fore swing on landing.
    if not .5+.612 < phase < 4.5+.251+1.:
        return r
    adjusted=clearance(r)
    if phase<.251+1. or phase>5.+.612:
        # Outside those exchanges the far side is still in the peep,
        # or already beginning the next, unseen stride under the cut.
        return replace(adjusted,paws=r.paws[:2]+adjusted.paws[2:])
    return adjusted


def install():
    original=windowcat.cue
    if getattr(original,'_noon58',False):
        return
    @wraps(original)
    def tread(t):
        pose=original(t)
        if not 19.93<t<23.05:
            return pose
        r,phase,face,blink=pose
        return follow(r,phase),phase,face,blink
    tread._noon58=True
    windowcat.cue=tread
