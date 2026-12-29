"""A quiet reply to the black cat on the sill.

After WinkCat01 / Highlight01. Use the profile cel's drawing coordinates
before projection, so the chin, hand contact, iris and wind stay in place.
The cat blinks at 22.06. She lets the corner lift and keeps a trace of
the smile as her eyes return to the sky.
"""
from dataclasses import replace
from functools import wraps

from acting_curves import Curve
from paper import S
import baylight as bay

_BEAT=Curve(21.919,.0,22.077,.103,22.208,.379,22.353,.855,22.491,1.,
    22.722,.982,22.932,.941,23.101,.821,23.249,.408,23.442,.0)

# Grow a single tapered stroke from inside the resting ink. The support
# hand and the tip of the mouth nearest it are not redrawn.
_REST=(
 (403.9,394.91),(406.24,396.49,407.3,398.03,410.5,400.41),
 (408.93,400.69,407.15,398.8,404.31,397.43),
 (403.34,396.85,402.11,394.82,403.9,394.91))
_FIRST=(
 (403.,393.89),(406.49,396.8,410.22,398.81,414.58,399.84),
 (413.13,401.84,409.86,402.15,405.,398.17),
 (403.2,397.08,401.9,394.47,403.,393.89))
_TURN=(
 (402.78,393.49),(408.51,397.73,413.71,399.67,420.14,395.89),
 (416.9,401.04,411.81,403.98,404.7,397.95),
 (402.6,397.63,401.38,393.81,402.78,393.49))
_HELD=(
 (402.74,393.46),(410.82,399.55,419.66,399.46,429.41,388.98),
 (425.32,397.79,415.96,405.85,404.7,397.95),
 (402.6,397.63,401.38,393.81,402.74,393.46))
_CELS=((.0,_REST),(.26,_FIRST),(.61,_TURN),(1.,_HELD))
_ARC=tuple(tuple(Curve(*(v for k,pose in _CELS for v in (k,pose[j][i])))
                 for i in range(len(row)))for j,row in enumerate(_REST))

def _corner(v,k):
 if k<=0.:return
 outline=tuple(tuple(control(k) for control in row)for row in _ARC)
 v.curve((*outline,()),bay.INK,0.,S(k,.0,.163))

class _Cheek:
 """Carry the three original blush lines on the rising cheek."""
 def __init__(self,v,amount):
    self.v=v
    self.amount=amount
 def __getattr__(self,n):return getattr(self.v,n)
 def line(self,x,y,u,w,color,*args,**kwargs):
    if color==0xfffa553b and 480.<=x<=515.:
        d=self.amount*(.56+.44*S(x,481.,510.))
        x+=.19*d;u+=.22*d;y-=.86*d;w-=d
    return self.v.line(x,y,u,w,color,*args,**kwargs)

def install():
 if getattr(bay,'_noon46_answer',False):return
 previous=bay.eye
 @wraps(previous)
 def answer(v,t):
    if not 21.867<t<23.442:return previous(v,t)
    strength=_BEAT(t)
    lift=4.37*_BEAT(t+.052)
    blush=1.96*_BEAT(t+.008)
    # Only bow the lower lid; the pupil, glints, upper lashes and
    # previously authored glance still belong to the original renderer.
    source=bay.MODELS
    art=source['lean',0]
    delta=(0.,-.29,0.,-1.,0.,-.86,0.,-.21)
    edge=tuple(x+y*lift for x,y in zip(art.lower,delta))
    try:
        bay.MODELS={**source,('lean',0):replace(art,lower=edge)}
        previous(_Cheek(v,blush),t)
    finally:bay.MODELS=source
    _corner(v,strength)
 bay.eye=answer
 bay._noon46_answer=True
