"""Follow the flower first, then the turning point of the hand. A little
anticipation in the ear continues into the slow upward tilt of the head."""
from micaedge32 import *
import micaedge32 as m
from dataclasses import dataclass, replace
@dataclass(frozen=True)
class Intent(Door):
 notice:float=84.741
 dart:float=.081
 follow:float=.057
 rest:float=.267
 eye:float=.816
 yaw:float=10.
 pitch:float=-3.2
 roll:float=-4.1
 flick:float=2.6
 later:float=.0
 bow:float=.0
 taper:float=.0
 clearband:bool=True
n=Intent(**vars(m.tests[6].mod(depth=337.,tint=.677,left=10.,spread=.085,band=.984,clear=85.147,air=.566,more=.264)))
tests=[None,m.tests[6],n,
 n.mod(notice=84.79,dart=.071,follow=.053,rest=.226,yaw=11.5,pitch=-3.3,roll=-7.6,flick=3.81,bow=.381),
 n.mod(notice=84.781,dart=.062,follow=.072,rest=.343,eye=.793,yaw=7.,pitch=-1.92,roll=-3.6,flick=2.14,bow=.474,ahead=-.023,curve=1,depth=363.,clear=85.069),
 n.mod(notice=84.713,dart=.095,follow=.061,rest=.28,eye=.596,yaw=6.1,pitch=-1.77,roll=-4.2,flick=2.86,ahead=-.012,curve=2,depth=321.,tint=.716,clear=85.052),
 n.mod(notice=84.761,dart=.067,follow=.079,rest=.278,eye=.92,yaw=9.74,pitch=-3.5,roll=-5.2,flick=4.13,bow=.524,ahead=.005,curve=0,depth=371.,clear=85.108),
 n.mod(notice=84.819,dart=.102,follow=.066,rest=.321,eye=.856,yaw=12.,pitch=-3.2,roll=-8.3,flick=3.61,bow=.268,curve=1,depth=364.,ahead=-.037)]
def attention(G,t,k):
 focus=t-k.notice
 if not 83.82<t<85.445:return G
 art=1.-S(focus,0.,k.dart)
 orient=1.-S(focus,k.follow,k.rest+k.follow)
 # The catch in the raised ear settles before the weight. Both motions
 # retarget the articulated head and do not stretch the exposed picture.
 first=sin(pi*S(focus,-.016,.154))
 after=sin(pi*S(focus,.058,.339))
 late=sin(pi*S(focus,.14,.465))
 ease=sin(pi*S(focus,-.219,.023))
 gaze=G.target+k.eye*(art-.131*first)-1j*(.44*art+.166*first+.092*after)
 return replace(G,target=gaze,yaw=G.yaw+k.yaw*orient-.57*late,
     pitch=G.pitch+k.pitch*orient-.92*after,roll=G.roll+k.roll*orient+k.bow*late,
     near=G.near+k.flick*(first-.25*after-.25*ease),
     far=G.far-k.flick*.63*(after-.225*late),
     lift=G.lift+.264*ease+.116*first,blush=G.blush-.114*orient)
def begin(preset):
 m.begin(preset)
 real=model.skiff.pose
 def actor(u):
  g=real(u);P=selected[0]
  return attention(g,u+dawn.SNAP,P)if isinstance(P,Intent) else g
 model.skiff.pose=actor
 prior=dawn.proof
 def expose(v,t,u,r,i):
  P=selected[0]
  if not isinstance(P,Intent)or not P.clearband or t>85.265:
   return prior(v,t,u,r,i)
  with v.at():
   v.disc(.0,.0,radius(t,P))
   prior(v,t,u,r,i)
 dawn.proof=expose
 glass=dawn.dial_layer
 def dial(v,t,r):
  glass(v,t,r)
  P=selected[0]
  if 85.193<=t<85.259 and isinstance(P,Intent)and P.clearband:surround(v,t,P)
 dawn.dial_layer=dial
def install():begin(tests[3])
