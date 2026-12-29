"""A pair of inked crescents, from the open eyes to the closed smile.
All curves use corresponding points so a disappearing iris cannot float
outside the lid when the kitten squints against the flower.
"""
from paper import *
from flutter6_hand import INK,K
from motion_eyes import _clear_ink,_surface
import cv2

ARRIVE=71.489
CLOSE=K(71.531,.0,71.558,.111,71.588,.53,71.624,1.,
        71.725,1.,71.773,.761,71.814,.207,71.865,.0)

EYES=(
 (((340.23,311.54),(350.,272.,399.,226.,405.,264.),
    (407.,280.,396.,298.,380.,311.),
    (364.,307.,355.,310.,340.23,311.)),
  ((340.91,309.43),(353.,278.,380.,276.,396.3,307.),
    (387.,301.,377.,296.,368.,296.),
    (359.,296.,350.,301.,340.91,309.)),
  ((335.,315.),(330.,272.,377.,228.,409.,245.),(414.,299.),
     (381.,318.),(338.,317.)),
   (323,230,416,320),
   ((389.,268.,17.6,24.,24.),(356.,295.,16.,31.,41.))),
 (((465.,342.),(474.,301.,502.,271.,529.,288.),
    (551.,301.,573.,342.,539.,368.),
    (553.,339.,547.,317.,530.,299.),
    (542.,332.,518.,351.,503.,359.),
    (489.,348.,476.,344.,465.,342.)),
  ((460.8,341.),(474.,320.,493.,317.,510.,322.),
    (528.,327.,540.,345.,544.,363.),
    (536.,352.,530.,342.,517.,336.),
    (508.,331.,501.,330.,492.,330.),
    (478.,330.,467.,336.,460.8,341.)),
  ((451.,346.),(457.,281.,495.,269.,548.,277.),
   (572.,297.,566.,365.,540.,373.),(499.,364.),(455.,349.)),
   (447,260,574,376),
   ((508.,303.,23.6,27.7,24.),(477.,332.,16.,25.,35.)))
)

def blink(out,t):
 if not ARRIVE<t<71.904:return
 sf=_surface(out)
 c=sf.getCanvas()
 v=Paper(c,t)
 for j,(open_eye,crease,mask,bounds,spots) in enumerate(EYES):
  stamp=t-j*.0036
  close=CLOSE(stamp)
  a=S(stamp,ARRIVE,71.543)*(1.-S(stamp,71.853,71.898))
  if a<.001:continue
  left,top,right,bottom=bounds
  path=shape(*(tuple(lerp(x,y,close)for x,y in zip(s,r))for s,r in zip(open_eye,crease)),())
  area=out[top:bottom,left:right]
  old=area.copy() if a<1. else None
  _clear_ink(c,shape(*mask,()),area,left,top)
  v.path(path,INK)
  # The glints go behind the eyelids as a pair, leaving a simple arc.
  opena=1.-S(close,.341,.789)
  if opena>.001:
   with v.at():
    v.clipshape(path)
    for x,y,w,h,r in spots:
     x=lerp(x,(369.,499.)[j],close*.584)
     y=lerp(y,(285.,331.)[j],close)
     with v.at(x,y,1.-.47*close,r,1.-.76*close):
      v.oval(.0,.0,w,h,C,opena)
  if old is not None:cv2.addWeighted(area,a,old,1.-a,.0,dst=area)
