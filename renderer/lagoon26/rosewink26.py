"""A bright patch travels down from the hairpin and comes to rest.
Reveal the face only once the enlarged eye is in its drawn socket."""
from paper import *
from acting_curves import Curve as K
from relay import pool,tint
import lookout26 as mark,viewline as focus,eyelid as eye,rested as live,foldedlight26 as fw
from softstop26 import e
class Open(fw.Ease):
 magnify=K(51.428,.0,51.548,.077,51.631,.224,51.718,.44,51.789,.662,51.847,.823,
           51.887,.925,51.926,.974,51.964,.996,52.002,1.)
 startink,inked=51.787,52.44
 headstart,headend=51.524,51.989
 turn,edge_time=51.881,52.461
 fade_sun=(51.813,51.949)
 decline,station=51.835,51.944
 curve,seat=51.913,52.092
 origin=(989.,424.)
 delay=(51.937,52.081)
 breath=K(51.839,.0,51.878,.019,51.91,.148,
          51.969,.685,52.032,.972,52.064,1.)
 radial=K(51.84,-73.,51.904,-25.,51.962,96.,52.058,302.,52.172,529.,
          52.301,697.,52.405,801.,52.438,955.)
 glide=.013
def planes(v,t,d,bx,by,w):
 amplitude=d.breath(t)
 if amplitude<.001:return
 x,y,z,a=focus.case(t)
 h=1.-focus.eased(t,d.zoomend-.17,52.482,.46,.412)
 gain=1.+d.glide*2.67*h
 extra=lerp(gain,w/z,S(t,51.881,51.963))
 with v.at():
  v.c.saveLayerAlpha(None,round(255*amplitude))
  with v.at(bx,by,extra):
   v.c.translate(-x,-y)
   focus.stage.framegirl(v,res(t,focus.WINK,focus.WINK+focus.DURATION))
  # Let the aperture quickly uncover the flower and its surrounding
  # strands, then continue outwards to the elbow and knot.
  with v.at(bx-77.,by-24.,.93,0.,1.13):
   focus.brush(v,.0,.0,d.radial(t),226.)
  n=S(t,*d.delay)
  if n<1.:
   with v.at(bx,by,w,0.,w*.732):
    focus.brush(v,0.,19.,d.guard*552.*(1.-n)-n*176.,159.,True)
  v.c.restore()
def install():
 fw.install()
 focus.cue=Open()
 focus.planes=planes
