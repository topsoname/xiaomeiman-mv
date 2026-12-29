"""The red blossom above the last word sails over the crest, then
falls behind the front rim of the bottle. Lengths are in screen pixels.
"""
from paper import *
from melody import Score,ZERO
from music import hit
from acting_curves import Curve as K
import seaglass as j

SLOW=K(103.86,1688.,103.964,1710.,104.029,1716.,104.144,1665.,104.28,1510.,
   104.427,1349.,104.496,1298.,104.561,1280.8,104.603,1278.,104.675,1274.)
TOSS=K(103.86,91.,103.948,98.,104.048,118.,104.146,105.,104.33,72.,
  104.414,68.9,104.479,72.6,104.536,91.,104.567,117.,104.594,160.,104.632,246.,104.74,567.)
LOCK=104.619
def scale(t):
 return 1.23+.027*hit(t)
def flight(t):
 u=t-ZERO
 p=S(t,103.886,104.024)
 ox=1612+190*S(u,1.9,3)
 oy=158-67*sin(u*3.35)
 r=42*fly(u,1.57,.41)
 if t<=103.886:return ox,oy,r,u*99
 z=scale(t)
 age=t-j.CONTACT[0]
 a,b,q=j.approach(0,age)
 h=S(t,104.562,104.614)
 x=lerp(lerp(ox,SLOW(t),p),1328+a*z,h)
 y=lerp(lerp(oy,TOSS(t),p),549+b*z,h)
 size=lerp(r-3.6*event(t,104.073,.605),(32.+9*q)*z,S(t,104.463,104.606))
 spin=lerp(u*99,age*147+432.,S(t,104.074,104.597))
 return x,y,size,spin
def petal(v):
 t=v.t
 if t<=103.886:
  Score(t).petal(v)
  return
 z=scale(t)
 with v.at(1328,549,z):
  if t>=104.614:
   age=t-j.CONTACT[0]
   a,b,q=j.approach(0,age)
   j.gift(v,a,b,j.TYPES[0],32.+9*q,age*147,True)
  else:
   x,y,r,a=flight(t)
   j.gift(v,(x-1328)/z,(y-549)/z,j.TYPES[0],r/z,a-432.,True)
def blue(v,first=True):
 v.all(L)
 v.dot(1331,587,457,C)
 j.handle(v)
 j.collect(v,1328,549,scale(v.t),v.t,first)
 j.notes(v)
def crest(t):
 g=res(t,104.176,104.732)
 k=lerp(sc(g),g,.67)
 y=lerp(-313.,1466.,k)
 return [(x,y+274.*cos((x-1551.)/485.+.512*(k-.5))) for x in range(-12,1945,10)]
def descend(v):
 t=v.t
 if t<104.735:
  m=Score(t)
  v.all(C)
  m.lines(v)
  m.front(v,petal=False)
  if t>104.176:
   edge=crest(t)
   # Leave a narrow ribbon of clear sky between old and new. The writing
   # never touches the opening, even when white meets white in the disk.
   with v.at():
    v.clipshape(polygon(edge+[(1944.,-502.),(-11.,-502.)]))
    v.all(L)
    with v.at():
     v.clipshape(polygon([(x,y-73.) for x,y in edge]+[(1944.,-502.),(-11.,-502.)]))
     blue(v,t>=LOCK)
    v.poly([(x,y-25.55) for x,y in edge],C,8.9)
 else:blue(v)
 if t<LOCK:petal(v)
