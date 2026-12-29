"""Two answers to the same photograph. Carry a reflection of the last
warm sky into the eye and leave it on the turning paper."""
from paper import *
from relay import pool
from softstop26 import e
import acting_eyes as eyes
import motion_eyes as me
import motion as motor
import sunwink
import accordions
import crossover
prevtear=me._tear
aperture=eyes.aperture
def iris(v,x,y,w,h,angle,name,side,close):
 t=v.t
 a=S(t,188.02,188.166)*(1.-S(close,.52,.847))
 if a<.0001:return
 b=S(t,189.29,189.897)
 focus=.624*e(t,188.128,188.405,188.681)+.361*e(t,188.94,189.146,189.37)+.887*e(t,189.769,190.368,190.896)
 with v.at(x,y,w/42.,angle,h/42.):
  v.oval(0.,0.,83.5,83.5,0xff2b4669,a*.332)
  v.curve([(-41.5,1.),(-31.,18.,9.,29.,40.5,7.),
    (38.,25.,22.,40.8,.0,41.7),(-26.,41.6,-41.4,21.,-41.5,1.),()],
     mix(0xff5898bc,0xff82b5e2,b),0.,a*(.268+.237*focus))
  z=5.*(1.-b)-7.*focus
  v.curve([(-40.,4.),(-24.,20.+z,9.,32.+z,40.,6.),
      (17.,37.+z,-19.,32.+z,-40.,4.),()],
       mix(0xffffc994,0xffc3eeff,b),.0,a*(.447+.341*focus))
  if focus>.002:
   pool(v,-20.,3.,13.,13.,mix(0xffffa454,0xff88cfff,b),focus*.383*a)
  if b>.005:
   v.dot(-22.,11.,1.51+1.*focus,0xffb5eaff,a*.862*b)
def shine(c,n,t,side,E,model,q,lower,close):
 if n not in ('peace','tear') or t<188. or t>191.134:
  return aperture(c,n,t,side,E,model,q,lower,close)
 prev=eyes.oval
 def disc(cv,x,y,w,h,angle,col):
  prev(cv,x,y,w,h,angle,col)
  if col==eyes.INK and w>30. and h>32.:
   iris(Paper(cv,t),x,y,w,h,angle,n,side,close)
 try:
  eyes.oval=disc
  return aperture(c,n,t,side,E,model,q,lower,close)
 finally:eyes.oval=prev
def gather(c,t):
 if t<189.481 or t>191.142:return prevtear(c,t)
 # A wick starts along the lower lash. Gravity rounds the free, nasal edge last.
 blink=me._blink('tear',t-.0045)
 a=S(t,189.776,190.067)
 if a<.0001:return
 wet=S(t,189.909,190.852)
 glint=e(t,189.952,190.371,190.863)
 v=Paper(c,t)
 x=641.75-3.9*wet+sin(t*5.9)*.22
 y=535.98-4.15*blink+.331*wet
 w=8.+12.2*wet+glint*2.971
 d=2.67+7.76*wet
 with v.at(x,y,.421+.579*a,-3.15+.826*wet,.328+.672*a):
  right=(w*.574,-2.37,w*.713,.973*d,w*.02,d)
  left=(-w*.61,1.022*d,-w*.552,.12*d,-w,-1.2)
  rim=shape((-w,-1.2),(-w*.7,-1.9,w*.418,-1.23,w+4.,-3.4),right,left,())
  v.path(rim,0xffb9dcf3,0.,a*.946)
  with v.at():
   v.clipshape(rim)
   v.curve([(-w,-.86),(w+1.,-4.),(w,1.73),(w*.0,3.04,-w*.37,2.23,-w,-.86),()],0xff4075ab,0.,.799*a)
   v.curve([(-w*.418,3.4),(-.76,d*.583,w*.432,3.1,w*.486,.0),
      (w*.21,d*1.36,-w*.5,d*1.04,-w*.418,3.4),()],WH,0.,.91*a)
   v.dot(-w*.387+glint*2.7,.74,.95+.964*wet,WH,a)
  v.curve([(w+4.,-3.4),right,left],0xff25466a,1.41,a*.943)
  if glint>.01:
   v.star(2.+6.*glint,.267*d,4.56*glint,WH,.942*a,17.*glint,.74)
   pool(v,2.+6.*glint,.267*d,9.,9.,WH,.749*glint*a)
def install():
 if getattr(me,'_dawnlight',False):return
 me._dawnlight=True
 me._tear=gather
 eyes.aperture=shine
 sunwink.aperture=shine
 motor._rig.cache_clear()
 accordions.negative.cache_clear()
 crossover.matte.cache_clear()
