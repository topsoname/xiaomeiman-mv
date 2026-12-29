"""A closing gaze and a closing aperture. The pin leads by several frames,
then returns to the optical axis before changing colour in the sun.
"""
import cabinet
import aureole
import heliograph
from paper import S,event
from dataclasses import dataclass
@dataclass(frozen=True)
class Acting:
    start:float=186.444
    settle:float=186.544
    asym:float=.005
    blink:float=1.
    jaw:float=.633
    pitch:float=2.05
    recenter:float=.583
    wink:bool=False
def setup(c):
    global previous,flower
    if not globals().get('previous'):
        previous=cabinet.portrait
        flower=aureole.blossom
    def lower(t):
        f,r,q=previous(t)
        if not 186.401<t<186.917:return f,r,q
        gone=1.-S(t,186.811,186.917)
        # Hold the direction of the gaze. Let both eyes crinkle before
        # the chin comes in. A later jaw follows a slightly leading blink.
        first=S(t,c.start,c.settle)*gone
        second=S(t,c.start+c.asym,c.settle+c.asym)*gone
        jaw=S(t,c.start+.029,c.settle+.045)*gone
        q.jaw+=(c.jaw-q.jaw)*jaw
        l,h=q.lids
        q.lids=(l*(1.-c.blink*first),h*(1.-c.blink*second*(.082 if c.wink else 1.)))
        q.pitch+=c.pitch*jaw
        q.tilt-=1.6*second
        q.eye+=complex(-.442,-.121)*S(t,186.403,186.499)*gone
        return f,r,q
    def land(t):
        z,r,a=flower(t)
        # The camera axis has no visible edge to crash into. Ease into
        # the central disk instead of skimming a moving notch.
        if 186.638<t<187.21:
            shift=S(t,186.638,186.896)*c.recenter
            z-=complex((z.real-aureole.CX)*shift,(z.imag-aureole.CY)*shift*.512)
        return z,r,a
    cabinet.portrait=lower
    aureole.blossom=heliograph.blossom=land
def install():setup(Acting())
