"""Give the mail boat room between prints without moving the lighthouse cue."""
from dataclasses import replace
from functools import wraps
from math import tanh

from paper import S
import accordions
import crosswake
import seafold


def install():
    before=seafold.position
    if getattr(before,'_shortsea439',False):
        return
    old_size=seafold.weight
    old_window=accordions.right
    old_wake=crosswake.wake

    @wraps(before)
    def position(t):
        f=60.*t
        if not 11498.4<f<11542.4:
            return before(t)
        # Leave the day print slightly earlier. Spend that lead in the gap.
        # The five stations along the keel still follow the live water.
        return before(t)+72.*S(f,11498.4,11521.)*(1.-S(f,11526.35,11542.4))

    @wraps(old_size)
    def weight(t):
        z=old_size(t)
        if not 11498.5<60.*t<11544.65 or z<=1.315:
            return z
        # Round off the nearest part of the approach. The projected paper
        # shadow and pennant focus both take this same distance from rock().
        return 1.315+.037*tanh((z-1.315)/.037)

    @wraps(old_window)
    def right(t):
        window=old_window(t)
        f=60.*t
        if not 11500.<f<11544.60:
            return window
        # Retain the hinge and the original single opening. Re-evaluate its
        # depth, height and tilt together while the boat is in front.
        leave=S(f,11500.,11524.)*(1.-S(f,11530.5,11544.60))
        g=window.size-.063*leave
        return replace(window,size=g,y=758.-111.*g,tilt=6.7*(1.-g))

    @wraps(old_wake)
    def wake(v,x,z,t,ang,beat):
        f=60.*t
        # Surface and wind keep their own clocks. The stern wash relaxes
        # as the boat coasts. All four channels are back before f11544.84.
        coast=.16*S(f,11522.6,11531.)*(1.-S(f,11535.2,11544.62))
        return old_wake(v,x,z,t,ang,beat*(1.-coast))

    position._shortsea439=True
    seafold.position=position
    seafold.weight=weight
    accordions.right=right
    crosswake.wake=wake
