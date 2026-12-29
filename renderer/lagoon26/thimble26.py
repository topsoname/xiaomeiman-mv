"""The second detent. A held viewfinder, a pair of marks and a clean flash."""
import instamoment as studio
import fable26 as rig
from softstop26 import e
from paper import *
from acting_curves import Curve as K
from indicate import xy

old_breath=studio.breath
old_detail=rig.faceplate
def breath(t,a,p,b):
 if a==70.306 and p==70.427:
  return (112./134.)*e(t,70.345,70.433,70.581)
 return old_breath(t,a,p,b)
def detent(v,q,t):
 old_detail(v,q,t)
 if not 70.272<v.t<70.475:return
 key=rig.box.Plate(q.box,409.)
 x,y=xy(key(538.24,rig.digit.CAP+q.drop))
 for i,(angle,distance,extent,width) in enumerate([(-11.,44.,24.4,4.62),(22.,39.,15.3,4.12)]):
  t=v.t-.012*i
  head=S(t,70.272,70.386)
  tail=S(t,70.367,70.475)
  z=distance+9.*head+extent*tail
  s=extent*(head-tail)
  a=S(t,70.277,70.34)*(1.-S(t,70.404,70.456))
  if s>.03 and a>.002:
   with v.at(x-6.,y,1.,angle):
    v.line(.0,-z,.0,-z-s,P,width,a)
def install():
 rig.install()
 studio.breath=breath
 rig.faceplate=detent
 studio.POSITION=K(67.003,612.,67.58,607.,68.169,585.,68.61,557.,68.926,555.,69.327,554.,
    69.621,534.,69.913,516.,70.164,514.75,70.419,514.)
