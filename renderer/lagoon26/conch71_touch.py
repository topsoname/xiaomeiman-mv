"""F. One light touch for focus, then the shutter.
Install last on Shoulder02, Lensroll01, IvoryGate01 and IvoryGate02.
Times in seconds, lengths in 1920-wide design units. Nothing changes
the pressure curve, actual shutter, retreat, audio, title or framing.
"""
from math import sin, pi
import catchlight
import cabinet
import surf6_case

def _indicator(t,start,dt=.3):
    light=_event(t,start,dt)
    if start==184.882 and dt==.215:
        # The body indicator just warms up at half pressure. Preserve
        # the reflection on the cap, and the much larger exposure flare.
        return .54*light
    return light

class _Glint:
    def __init__(self,v):self.v=v
    def __getattr__(self,k):return getattr(self.v,k)
    def star(self,x,y,*args,**kwargs):
        # Let the white point pass through the open space between the
        # strokes. Keep its speed, shape, size and original crest.
        self.v.star(x-14.,y-6.,*args,**kwargs)

def _cue(v,t):
    now=t+catchlight.MARK
    if 184.80<now<185.19:
        # The outer line answers contact and the longer stroke answers
        # the spring. Leave the full three strokes for the second stop.
        for lag,angle,dist,span in ((-.013,-148.,158.,44.),(0.,-121.,169.,64.)):
            u=now-185.015-lag
            if not -.085<u<.098:continue
            phase=.5*pi*u/(.085 if u<0. else .098)
            strength=.435*(1.-sin(phase)**2)
            if strength<.001:continue
            x,y=catchlight.pt(951.,582.,dist+18.*strength,angle)
            v.bar(x,y,span*strength**.78,angle,catchlight.N,8.34*strength**.42)
        return
    if 185.50<now<185.707:
        return _chime(_Glint(v),t)
    return _chime(v,t)

def install():
    global _chime,_event
    if getattr(catchlight,'_conch71_touch',False):return
    _chime=catchlight.chime
    _event=surf6_case.event
    assert _chime is cabinet.chime
    catchlight.chime=cabinet.chime=_cue
    surf6_case.event=_indicator
    catchlight._conch71_touch=True
