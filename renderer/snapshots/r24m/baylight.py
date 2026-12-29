"""The second window. Contact is solved from the sill towards the face.
The camera moves along the sill once and is at rest through the vocal.
All coordinates are native to the profile model."""
from stagebody import *
from acting_curves import Curve as K
from motion_eyes import _blink
from math import exp
from indicate import turn,xy
INK=0xff152545
PEARL=0xfffff1df
SALMON=0xfff8cfae
from motion_eyes import _ribbon,EYES
from acting_eyes import cubic,wing,light,MODELS
from acting_ink import oval
from acting_curves import axes
def line(v):
 # Preserve the apricot underside of the jaw. The cheek line
 # becomes finer as it turns away from the palm.
 v.curve([(417.,474.),(437.,484.,477.,493.,518.,491.),
          (490.,495.,456.,493.,436.,486.),(427.,482.,421.,479.,417.,474.)],INK)
 # Turn the rim inside the original pinna. Keep the dependent curve of
 # the lobule away from the glossy lock, which is next to the temple.
 v.curve([(605.,400.),(614.,351.),(652.,330.,719.,330.,730.,356.),
   (738.,386.,726.,419.,689.,439.),
   (672.,446.,645.,454.,627.,447.),
   (623.,431.,637.,394.,627.,366.),(623.,375.,615.,390.,605.,400.)],INK)
 v.curve([(620.,402.),(644.,361.,677.,343.,704.,357.),
   (730.,371.,721.,409.,692.,427.),(674.,439.,646.,454.,626.,441.),
   (620.,430.,618.,418.,620.,402.)],PEARL)
 v.curve([(637.,399.),(643.,377.,666.,358.,686.,367.),
   (696.,371.,698.,381.,694.,394.),
   (696.,380.,682.,365.,657.,380.),
   (645.,386.,642.,393.,637.,399.)],INK)
 v.curve([(646.,390.),(663.,381.,678.,396.,663.,408.),
   (670.,396.,657.,388.,646.,390.)],INK)
 v.curve([(640.,414.),(651.,415.,655.,409.,657.,404.),
   (656.,411.,652.,416.,640.,414.)],INK)
 v.curve([(622.,401.),(642.,399.),(634.,441.),(624.,442.),
    (609.,450.),(606.,446.),(622.,417.,622.,409.,622.,401.)],PEARL)
 v.curve([(598.,460.),(613.,451.,621.,445.,624.7,442.2),
    (631.,447.,641.,449.,652.,448.8),
    (638.,452.,632.,450.,624.4,446.45),
    (612.,452.,608.,456.,598.,460.)],INK)
 v.curve([(604.,438.),(619.,418.,628.,398.,629.,374.),
    (634.,388.,620.,424.,602.,446.)],INK)

def socket(v):
 # Keep the three marks at the lifted point of the cheek.
 v.curve([(469.,369.),(489.,341.,551.,348.,548.,368.),
     (542.,395.,459.,391.,469.,369.)],PEARL)
 # Retain the brow. The original lid is now behind the animated eye.
 v.curve([(482.,333.),(480.,311.,512.,286.,484.9,274.6),
   (491.,251.,498.,241.,506.,247.),(518.,255.,545.,267.,557.,282.),
   (575.,295.,589.,311.,592.,330.),(578.,345.,501.,348.,478.,341.),()],PEARL)
 v.curve([(490.,247.),(515.,247.,534.,263.,547.,276.),
    (550.,278.,528.,281.,509.,267.),
    (494.,261.,490.,255.,490.,243.)],PEARL)
 v.curve([(484.,250.),(483.,263.,485.,276.,494.,285.),
          (485.,280.,480.,261.,484.,250.)],INK)
GAZE=axes(17.01,1.45,1.14,17.67,1.08,.96,17.795,.07,-.748,18.033,-.46,-.54,
        18.103,-1.711,-3.6,18.64,-1.67,-3.67,18.874,-.74,-2.5,19.487,-.68,-2.37,
        19.59,-2.58,-1.32,20.511,-2.43,-1.26,20.81,-2.4,-1.18,
        21.022,-2.33,-1.03,21.142,-1.63,3.3,21.241,-.936,9.703,21.433,-.853,9.32,
        21.825,-.323,9.76,22.127,.717,10.21,22.527,1.816,11.14,22.836,2.101,10.935,
        22.94,-2.247,-1.738,23.293,-2.645,-3.57,23.943,-1.875,-2.76)
LUMEN=K(17.43,.0,17.773,.01,18.39,.753,18.768,.0,19.44,.0,19.898,.36,20.22,.0,
        20.937,.032,21.31,.0,21.614,.268,22.321,.067,22.967,.123,23.148,.582,23.468,.174)
LIFT=K(17.29,.034,17.937,.074,18.18,.006,18.705,.012,18.958,.052,19.37,.03,19.71,.004,20.51,.099,
        21.025,.088,21.414,.141,21.84,.118,22.712,.092,23.095,.009,23.735,.023)
def at_window(t):
 return max(_blink('lean',t),S(t,21.046,21.131)*(1.-S(t,21.167,21.331)))
def eye(v,t):
 c=v.c;close=at_window(t)
 # The cheek catches the light first; lift it as the eye closes.
 for j in range(3):
  x=482.+14.79*j
  y=374.6+1.73*j-.92*close
  v.line(x,y,x+15.,y-16.,0xfffa553b,2.87+.41*close)
 glow=LUMEN(t)
 k=LIFT(t)
 top=lerp(k*.56,1.,close)
 lid=lerp(k,1.,close**1.24)
 e=EYES['lean'][0]
 model=MODELS['lean',0]
 q=tuple(lerp(a,b,top) for a,b in zip(e.opened,e.closed))
 low=tuple(lerp(a,b,lid) for a,b in zip(model.lower,e.closed))
 fade=S(close,.671,.95)
 low=tuple(lerp(a,b,fade) for a,b in zip(low,q))
 x,y,rx,ry,ang=model.pupil
 dx=GAZE[0](t)+close*.38
 dy=GAZE[1](t)-close*3.4
 if close<.945:
  pad=1.35*S(close,.945,.73)
  gate=shape((q[0],q[1]-pad),(q[2],q[3]-pad,q[4],q[5]-pad,q[6],q[7]-pad),
             tuple(low[6:]),(*low[4:6],*low[2:4],*low[0:2]),())
  with v.at():
   v.clipshape(gate)
   d=1.+.07*glow+.015*close
   oval(c,x+dx,y+dy,rx*d,ry*d,ang,INK)
   for j,(sx,sy,rw,rh,angle) in enumerate(model.spots):
    a=1.+.117*glow*(j==0)
    a*=S(close,.678,.438)
    if a<.001:continue
    u=sx+dx*.81;w=sy+dy*.86
    oval(c,u,w,rw*a,rh*a,angle,0xfffff6e6)
    if not j:light(c,u,w,glow*rh*a*1.93,7.)
  w=S(close,.945,.68)*3.13
  a,b,h,z=(cubic(low,f)for f in (.108,.37,.62,.991))
  v.curve([(a[0],a[1]+.56*w),(b[0],b[1]-.77*w,h[0],h[1]-.71*w,*z),
    (h[0],h[1]+.1*w,b[0],b[1]+.623*w,a[0],a[1]+.56*w)],INK)
 _ribbon(c,q,(1.-.065*close)*11.81,3,1.,close)
 wing(c,'lean',0,q,close)
@lru_cache(1)
def base():
 def draw(v,im):
  v.c.drawImage(im,0.,0.)
  line(v)
  socket(v)
 return matte(imagefile('bay'),draw)
@lru_cache(1)
def profile(t):
 def draw(v,im):
  v.c.drawImage(im,0.,0.)
  eye(v,t)
 return matte(base(),draw)
