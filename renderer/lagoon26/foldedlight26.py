"""Roll the eyelid into two small presses, retain the directional
line of the waves, then turn that line into a quiet wink."""
from paper import *
import lookout26 as mark,viewline as focus,eyelid as eye,rested as live,shutter
from acting_curves import Curve as K
from softstop26 import e
from relay import pool,tint,ray
rub0=eye.rub
angle0=shutter.samples

tight=K(.148,.07,.211,.119,.252,.207,.304,.390,.358,.678,.426,.958,
        .453,1.,.756,1.,.791,.967,.884,.711,.994,.45,1.114,.35,1.204,.342,
        1.295,.381,1.369,.278,1.537,.013,1.594,.0,1.747,.035,1.876,.019,2.035,.061,
        2.089,.278,2.206,.979,2.233,1.,2.38,1.)
def rub(u):
 a=S(u,.155,.249)*(1.-S(u,.38,.466))
 return lerp(rub0(u),tight(u),a)
class Ease(focus.Timing):
 # Reveal half a beat of hair before the lid reaches the scale of the
 # cel. Let the eye reach its final height without crossing it again.
 magnify=K(51.364,.0,51.505,.041,51.605,.151,51.721,.355,
           51.805,.608,51.87,.799,51.93,.927,51.987,.989,52.046,1.)
 origin=(732.,259.)
 headstart,headend=51.525,52.075
 turn,edge_time=51.846,52.447
 startink,inked=51.606,52.374
 dist=K(51.59,507.,51.765,718.,51.896,1041.,
       52.037,1226.,52.181,1518.,52.331,1733.,52.4,1808.)
 hue,rate,sx,feather=.373,.387,.797,301.
 delay=(51.928,52.074)
 fade_sun=(51.832,51.961)
 decline,station=51.838,51.945
 guard=1.162
 glide=.013
 curve,seat=51.935,52.122
def pencil(v,t):
 # Group the strokes as one pair, first tucked in, then breathing out.
 a,b=mark.press(t)
 f=mark.S(t,50.294,50.383)*(1.-mark.S(t,50.634,50.806))
 if f<.001:return
 with v.at(470.+23.*(a+b),57.-17.*(a+b),.928+.133*(a+b),-3.-4.*b):
  for j in range(2):
   with v.at(-6.+21.*j,-2.-11.*j,1.-.231*j):
    mark.tapered(v,((-22.,-49.),(15.,-30.),(19.,14.)),10.6,0xfffa6049,(.533+.398*a+.449*b)*f*(1.-.258*j))
def angle(t):
 n,k=angle0(t)
 if 50.064<t<50.426 or 50.653<t<50.971:
  h=S(t,50.064,50.232)*(1.-S(t,50.327,50.426))+S(t,50.653,50.768)*(1.-S(t,50.855,50.971))
  return max(n,7 if h>.28 else 3),lerp(k,.31,h)
 return n,k
def install():
 mark.install()
 eye.rub=rub
 live.touch=tight
 mark.graphic=pencil
 focus.cue=Ease()
 shutter.samples=angle
