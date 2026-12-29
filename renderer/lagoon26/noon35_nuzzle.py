"""A tiny arch against the hand, after the first two pads touch.

Headrest01. The existing hair, paw, eyes, fingers and delayed tail each
keep their timing. Add two weight channels to the moving-head lattice, so
the ink is still sampled just once together with the old performance.
"""
from functools import wraps
import numpy as np
import motion
from acting_body import ramp
from acting_curves import Curve

# Frame numbers on the 60 Hz cut. The first little dip follows the ring
# finger, the slower answer peaks while the cat's eyes are shut.
PRESS=Curve(5993.44,0.,5997.,.15,6001.52,.616,6006.84,1.,6012.6,.868,
            6022.,.813,6027.,.669,6032.,.419,6038.,.077,6043.,-.082,6052.13,0.)
BACK=Curve(5993.44,0.,5997.41,0.,6001.66,.07,6007.5,.315,6016.2,.847,
           6021.9,1.,6029.3,.731,6034.23,.364,6041.75,.058,6046.91,-.017,6052.13,0.)

def bind(r):
 # This is the field carrying the entire head. Recognize it by coverage,
 # independent of whether another face pass has already added its cheeks.
 f=next((p for p in r.fields if p.rect[0]<660 and p.rect[1]<=5
         and p.rect[0]+p.rect[2]>981 and p.rect[1]+p.rect[3]>361),None)
 if f is None:return
 x=f.x
 y=f.y
 s=ramp
 def spot(cx,cy,w,h,d):
  return np.exp(-((x-cx)/w)**2-((y-cy+d*(x-cx))/h)**2)

 # Contact is under the inner two fingers. Leave clear the upper edge
 # where the index casts its small warm shadow and the tail below it.
 edge=spot(903.,273.,60.,62.,.27)*s(145.,221.,y)*s(329.,294.,y)*s(771.,810.,x)
 press=edge*s(960.,925.,x)*s(239.,275.,y-.17*(x-903.))*s(315.,286.,y)
 f.pose(lambda t:PRESS(t*60.),-3.76*press,1.26*press)

 # The high point stays rounded, fixed at the shoulder and the tail.
 # Only the leg fold carries the gesture down to the tucked hind paw.
 front=691.+50.*s(103.,156.,y)
 u=np.clip((x-front)/(916.-front),0.,1.)
 crest=np.maximum(0.,np.sin(np.pi*u))**1.22
 high=crest*s(37.,68.,y)*s(276.,127.,y-.11*(x-751.))
 side=spot(825.,176.,102.,137.,-.32)*s(299.,247.,y)*s(77.,120.,y)*s(front,773.,x)*s(929.,879.,x)
 tuck=s(729.,779.,x)*s(296.,251.,y)*s(144.,189.,y)*s(918.,865.,x)
 f.pose(lambda t:BACK(t*60.),1.96*side-.86*tuck,-12.4*high-4.24*tuck)

def install():
 previous=motion.perform
 if getattr(previous,'_noon35_nuzzle',False):return
 @wraps(previous)
 def perform(r,n):
  previous(r,n)
  if n=='crown':bind(r)
 perform._noon35_nuzzle=True
 motion.perform=perform
 if getattr(motion._rig,'cache_clear',None):motion._rig.cache_clear()
