"""Calm on the last blink. Hair, eye, smile, then wrists. The elbow
stays out of the last word until the column has cleared."""
from paper import *
from acting_curves import Curve as K
from relay import pool,tint
import lookout26 as mark,viewline as focus,eyelid as eye,rested as live,foldedlight26 as fw,rosewink26 as bloom,shutter
from softstop26 import e

class Drop(bloom.Open):
 magnify=K(51.434,.0,51.538,.045,51.653,.235,51.727,.417,51.803,.656,51.852,.816,
           51.906,.947,51.949,.989,51.997,1.)
 startink,inked=51.735,52.463
 headstart,headend=51.594,51.995
 turn,edge_time=51.878,52.435
 fade_sun=(51.818,51.951)
 decline,station=51.841,51.954
 curve,seat=51.923,52.125
 origin=(883.,366.)
 delay=(51.952,52.036)
 breath=K(51.873,.0,51.914,.129,51.946,.339,51.993,.71,52.047,.93,52.118,1.)
 radial=K(51.804,59.,51.925,296.,52.008,385.,52.161,554.,52.287,773.,52.461,1259.)
 glide=.011
 zoomend=52.054
 guard=1.391
 yaw=.924
def planes(v,t,d,bx,by,w):
 amplitude=d.breath(t)
 if amplitude<.001:return
 x,y,z,a=focus.case(t)
 h=1.-focus.eased(t,d.zoomend-.17,52.464,.46,.412)
 gain=1.+d.glide*2.67*h
 extra=gain+.025*(1.-S(t,51.853,52.161))
 with v.at():
  v.c.saveLayerAlpha(None,round(255*amplitude))
  with v.at(bx,by,extra):
   v.c.translate(-x,-y)
   focus.stage.framegirl(v,res(t,focus.WINK,focus.WINK+focus.DURATION))
  with v.at(bx-216.,by-142.,.853,0.,1.18):
   focus.brush(v,.0,.0,d.radial(t)-211.,316.)
  n=S(t,*d.delay)
  if n<1.:
   with v.at(bx,by,w,0.,w*.733):
    focus.brush(v,0.,19.,d.guard*552.*(1.-n)-n*176.,177.,True)
  v.c.restore()
def close(v,t):
 a,b=mark.press(t)
 f=S(t,50.292,50.386)*(1.-S(t,50.625,50.786))
 if f<.001:return
 # The accents curve away from the outermost lash, separated by a
 # cushion of white at each squeeze. Only one pair is ever visible.
 with v.at(469.+9.*a+22.*b,53.-13.*a-22.*b,1.+.15*a+.17*b,-6.+9.*b):
  for i in range(2):
   with v.at(32.*i,-21.*i,1.-.271*i,-7.*i):
    mark.tapered(v,((-19.,-41.),(9.,-31.),(14.,12.)),10.61,R,(.467+.352*a+.457*b)*f*(1.-.19*i))
def exposure(t):
 n,amount=fw.angle(t)
 if 51.48<t<52.131:
  a=S(t,51.48,51.681)*(1.-S(t,51.954,52.131))
  return max(n,7 if a>.1 else 5),lerp(amount,.398,a)
 return n,amount
previous=focus.makesmile
def easeink(v,t,d):
 # On the change of apparent scale give up some of the pupil's solid
 # ink just as her fringe comes in. No white halo in the closed pose.
 opacity=1.-.187*e(t,51.813,51.927,52.056)
 if opacity>.998:return previous(v,t,d)
 with focus.density(v,opacity):previous(v,t,d)
def opening(v,t,d):
 p=res(t,focus.WINK,focus.WINK+focus.DURATION)
 # Settle the paper behind the letters before giving the sky its
 # full color, so the outer tip is never split by the moving rim.
 k=S(t,51.896,52.406)
 opacity=.142*S(t,51.986,52.197)+.858*S(t,52.207,52.421)
 v.all(mix(C,L,opacity))
 v.dot(958.,521.,lerp(1153.,513.+27.*p,k),C)
def install():
 fw.install()
 focus.cue=Drop()
 focus.reveal=opening
 focus.planes=planes
 focus.makesmile=easeink
 mark.graphic=close
 shutter.samples=exposure
