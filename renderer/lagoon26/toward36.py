"""See a glint on the hoop. Orient the pinnae with the saccade,
settle the folded ear before the nose catches up to it. The two
ears pivot under the original cheek. No global scale/warp."""
from dataclasses import dataclass,replace
from paper import *
import haberdashery as h
import pinwhorl as rim
import harbour
import numpy as np
from indicate import xy
from math import radians, sin, cos
@dataclass(frozen=True)
class Direction:
 reach:float=1.
 left:float=1.
 focus:float=1.
 whisk:float=1.
 shade:float=1.
 pace:float=1.
 follow:float=1.
 offset:float=0.
 def tweak(self,**kw):return replace(self,**kw)
B=Direction()
style=B

def acting(u,g,d):
 if d is None:return g
 f=(h.ZERO+u)*60.
 if f<=7352.0 or f>=7424.69:return g
 # Ease down with the smile. The already open right eye and the ear on
 # the same side answer the moving reflection. Neither moves to a beat.
 r=f-d.offset
 left=S(r,7353.7,7366.)*(1.-S(r,7377.6,7390.))
 right=S(r,7354.,7367.2)*(1.-S(r,7373.55,7385.4))
 front=S(r,7374.7,7385.3)*(1.-S(r,7388.,7402.5))
 tip=S(r,7377.1,7389.9)*(1.-S(r,7394.,7409.5))
 lift=S(r,7374.48,7382.96)*(1.-S(r,7395.11,7422.84))
 spot=S(r,7399.,7419.)
 w=S(r,7377.,7391.)*(1.-S(r,7406.,7423.4))
 k=S(f,7352.0,7356.)*(1.-S(f,7420.26,7424.69))
 # positive k brings both ears closer to the crown. On the far ear an
 # outward rotation in depth directs the crease towards screen right.
 near=k*d.left*(-2.86*left+4.27*tip+1.93*w)
 far=k*d.reach*(-3.16*right+5.35*front+1.66*w)
 # Ease the original iris into the new target; the iris is cropped by the
 # existing moving lids. Follow the return to the left as the pin floats off.
 landing=S(r,7374.82,7381.28)*(1.-S(r,7381.28,7391.9))
 poise=S(r,7375.6,7387.)*(1.-S(r,7388.2,7401.58))
 lead=(.364-.382j)*landing+(.234-.247j)*poise
 gaze=g.target+d.focus*k*lead-d.follow*spot*lift*(.743-.263j)
 wake=d.whisk*w*k
 bank=k*d.pace*(-.99*S(r,7377.21,7388.9)+.83*S(r,7389.,7404.4)+.16*S(r,7404.4,7420.))
 return replace(g,near=g.near+near,far=g.far+far,target=gaze,
    roll=g.roll+bank,wind=g.wind+.607*wake,lean=g.lean-.946*wake)
def install():
 if getattr(h,'_toward36',False):return
 h._toward36=True
 base=h.expression
 def act(u):return acting(u,base(u),style)
 h.expression=act
