"""Two phrases heard from the side. Keys in actual playback seconds.
The held vowels and the release of the lips have separate curves."""
from paper import *
from acting_curves import Curve as K
from indicate import xy,stamp
INK=0xff162543
MELON=0xfffd553a
BITE=0xfffff9ee
SKIN=0xfffef0de
# A gently voiced i, a full a and then the breath.
FLOW=K(145.05,.75,145.28,.42,145.41,.064,145.544,.533,145.672,.434,
       145.787,.177,145.892,.454,146.013,.177,146.165,.843,146.33,.806,
       146.505,.54,146.604,.137,146.706,.435,146.832,.396,146.972,.195,
       147.114,.928,147.249,.852,147.409,.649,147.544,.34,147.716,.0,
       147.921,0.,148.039,.059,148.286,0.)
BRIGHT=K(145.063,.29,145.327,.45,145.462,.42,145.785,.573,
       146.07,.68,146.371,.798,146.594,.93,146.851,.88,147.069,.91,
       147.433,.791,147.798,1.,148.001,.77,148.291,.80)
O=K(145.31,.05,145.539,.84,145.728,.04,146.02,.08,146.294,.13,146.647,.0,
    146.889,.06,147.12,.24,147.721,.014,148.04,.1)
SKY=K(173.05,.82,173.377,.42,173.45,.04,173.482,.056,173.608,.782,173.726,.631,
      173.845,.166,173.929,.428,174.053,.156,174.212,.695,174.422,.701,
      174.494,.59,174.566,0.,174.647,0.,174.744,.714,174.82,.414,174.936,.66,
      175.128,.95,175.43,.777,175.613,.372,175.832,0.,176.01,0.,176.437,.39)
SHINE=K(173.31,.625,173.584,.71,173.97,.735,174.51,.633,174.596,.358,174.882,.838,
        175.218,1.,175.787,.925,176.325,.78)
ROUND=K(173.32,.021,173.739,.1,173.999,.52,174.212,.389,174.427,.053,
       174.566,.05,174.677,.715,174.853,.032,175.021,.087,175.38,.13,
       175.794,0.,176.38,0.)
def pose(t,whale):
 return tuple(f(t) for f in ((SKY,SHINE,ROUND) if whale else (FLOW,BRIGHT,O)))
def lips(v,a,joy,purse,whale=False):
 # The silhouette passes the lips by a sliver of warm paper. This keeps
 # the teeth and the dark interior of the mouth inside the face.
 if whale:
  nose=479.56+237.65j
  height=37.51
  lip=481.69+244.16j
  reach=522.6+244.4j
  offset=5.39
  power=1.13
 else:
  nose=424.73+224.69j
  lip=426.87+230.25j
  height=29.03
  reach=458.8+231.21j
  offset=5.07
  power=1.
 top=lip+(1.-a)*1.04-1.55*purse-.72j*joy
 bot=top+(.73 if whale else 1.38)*a+1j*height*a
 # Continue the same line all the way into the collar. Let the shape
 # round behind the chin. A warm wedge turns the underside into the neck.
 if whale:
  lower=474.85+308.76j
  base=519.3+325.94j
  throat=553.69+362.33j
  arc=[stamp(lower-1.24+15.1j,base-15.12-2.82j,base),
       stamp(base+21.22+3.61j,throat-9.39-19.33j,throat)]
  clear=[(538.,317.),(558.,357.),(519.,359.),(460.,331.)]
  cover=[(562.,363.),(563.,318.),(529.71,288.2)]
  fold=[(507.,323.),(521.,329.,545.,327.,561.,324.),
        (553.,332.,548.,337.,540.,342.),(524.,339.)]
 else:
  lower=427.74+284.73j
  base=466.2+297.76j
  throat=509.52+331.08j
  arc=[stamp(lower-.49+14.88j,base-16.21-.92j,base),
       stamp(base+20.7+1.05j,throat-17.6-29.08j,throat)]
  clear=[(492.,292.),(510.,325.),(489.,326.),(407.,304.)]
  cover=[(517.,331.5),(521.,311.),(508.,293.),(466.,259.)]
  fold=[(454.,295.2),(474.,299.,493.,298.,513.,295.),
        (504.,303.,497.,308.,490.,313.),(477.,310.)]
 start=stamp(nose-.34+3.5j,top-2.78j,top)
 margin=stamp(top+(bot-top)*.276+1.21*a,bot-(bot-top)*.196+.66*a,bot)
 belly=bot+.51*(lower-bot)+complex(.92*(1.-a),0.)
 hollow=stamp(bot+complex(-.76-1.19*a,3.92),belly+.66-4.62j,belly)
 edge=stamp(belly-.51+4.32j,lower+.39-4.26j,lower)
 left=[xy(nose),start,margin,hollow,edge]+arc
 x=nose.real-16.
 y=nose.imag
 path=shape((x,y+1.),(nose.real+4.6,y+1.),
          (top.real+12.,top.imag+8.),*clear,())
 v.c.drawPath(path,sk.Paint(AntiAlias=True,BlendMode=sk.BlendMode.kClear))
 plane=shape(*left,*cover,xy(reach),xy(nose+5.11-1.27j),())
 v.path(plane,0xfffdefdc if whale else SKIN)
 with v.at():
  v.clipshape(plane)
  v.curve(fold+[()],0xfff4cbae,a=.425)
 v.curve(left,INK,2.78*power)
 # Laughter raises the corner. The small tilt is shared with her smile
 # when she catches the flower, regardless of how far the jaw opens.
 upper=top+offset
 down=bot+offset+.47
 rise=(4.55*a+1.18*purse-1.5*joy)
 corner=upper+power*(17.3+10.4*joy+4.62*a-6.9*purse)+1j*rise
 L=corner-upper
 cap=stamp(upper+.29*L+(2.-5.25*a)*1j,corner-.25*L+(2.28-3.57*a)*1j,corner)
 if a<=.022:
  v.curve([xy(upper),cap],INK,2.23)
  return
 curve=stamp(corner-.246*L+height*a*.79j,
        down+.235*L+1.39j*a,down)
 leftedge=stamp(down+(upper-down)*.18-1.53*a,upper+(down-upper)*.33+.78*a,upper)
 mouth=shape(xy(upper),cap,curve,leftedge,())
 v.path(mouth,INK)
 with v.at():
  v.clipshape(mouth)
  with v.at(*xy(down+.61*L-3.08j*a),power,-27.):
   v.oval(0,0,39.,max(.24,1.35*height*a/power),MELON,S(a,.032,.23))
  b=2.86+1.38*a
  v.curve([xy(upper-.2-5.1j),xy(upper+.91+b*1j),
     stamp(upper+.42*L+(b-2.45*a)*1j,corner-.29*L+.17j,corner-.13*L-.24j),
     xy(corner-2.-5.82j),()],BITE,a=S(a,.083,.29))
 v.path(mouth,INK,2.27)
def draw(v,whale=False):
 lips(v,*pose(v.t,whale),whale)

def hinge(r,whale=False,amount=1.):
 from acting_body import ramp,bell,hinge as lower
 if whale:
  x0,y0=595.,258.
  f=r.patch((406,161,675,397),4)
  shape=SKY;light=SHINE
  upper,lowered=244.,302.
  back=591.;hold=519.
 else:
  x0,y0=537.,237.
  f=r.patch((360,144,610,370),4)
  shape=FLOW;light=BRIGHT
  upper,lowered=231.,276.
  back=539.;hold=474.
 x,y=f.x,f.y
 w=ramp(upper,lowered,y)*ramp(back,hold,x)*ramp(lowered+79.,lowered+32.,y)
 # The ear is the pole. When the chin lifts, the throat stays on the body.
 lower(f,x0,y0,w,6.24*amount,lambda t:.87-.57*shape(t-.012)-.43*shape(t-.041))
 m=bell(x,y,hold+13.,upper-13.,51.,44.)
 f.pose(lambda t:light(t-.052)-.56,2.11*m,-6.02*m)
