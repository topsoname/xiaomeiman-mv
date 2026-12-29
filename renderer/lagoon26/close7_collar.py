"""Restore the tied-collar cues on three wind poses, preserving their timing.

The animated plates contain both the back flap and the lower curls. On
the large reaching pose a high curl can sit only a few pixels above the
white piping. Keep the gust under that silhouette while the independent
hair animation travels past it. Nothing is redrawn after compositing.
"""
from functools import wraps
import numpy as np
import motion
import stormcollar

# Local to stormcollar.wind. The front ribbon has one delayed channel
# and one ripple, the back flaps have four delayed bends and two ripples.
_CHANNELS={'swim':((4,2),),'sail':((4,2),),'aeronaut':((4,2),(1,1))}

def _beneath_curls(field):
    x,y=field.x,field.y
    ease=motion._ease
    # Trace the clearance on the flat cel and taper through the blue
    # material. Do not widen the lower boundary or alter the sleeve.
    before=ease(372.,412.,y+.117*(x-575.))
    upper=np.interp(x,[529.,547.,564.,588.,609.,625.,637.,655.,676.,695.,710.,743.],
                      [362.,367.,379.,382.,381.,384.,382.,374.,376.,380.,371.,346.])
    width=31.+17.*ease(622.,709.,x)
    after=ease(upper,upper+width,y)
    start=ease(545.,582.,x)
    gain=(1.-start)+start*np.minimum(1.,after/np.maximum(1.e-5,before))
    for layer in field.maps:
        layer*=gain[:,:,None]

def install():
    old=stormcollar.wind
    if getattr(old,'_close7_collar',False):
        return
    @wraps(old)
    def wind(rig):
        first=len(rig.fields)
        result=old(rig)
        channels=_CHANNELS.get(rig.name)
        if channels is None:
            return result
        # Only the local maps collected by stormcollar.wind are keyed
        # first. The mixer emits two harmonic weights per ripple before
        # the time curves. Match that layout once, before rig.bake().
        patches=rig.fields[first:]
        if [(len(f.keyed),len(f.freq)) for f in patches]!=list(channels):
            raise ValueError('Unrecognized stormcollar binding for '+rig.name)
        for f,(poses,ripples) in zip(patches,channels):
            if len(f.maps)!=poses+2*ripples:
                raise ValueError('Incomplete stormcollar patch for '+rig.name)
            f.maps[:]=f.maps[poses:]+f.maps[:poses]
        if rig.name=='sail':
            _beneath_curls(patches[0])
        return result
    wind._close7_collar=True
    stormcollar.wind=wind
    motion._rig.cache_clear()
