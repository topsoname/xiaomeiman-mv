"""From the last mark on the dial to the pendant of the lunar cradle."""
from night import *
import secondhand as clock
import cradlemotion as k
import moonpaw as cat
from moonpaw import xy
TETHER=.533
def blend(v,a,fn,*args):
 if a<.001:return
 if a>=.999:fn(v,*args);return
 v.c.saveLayerAlpha(None,round(a*255))
 fn(v,*args)
 v.end()
def travel(u,m):
 # Settle the scale and vertical position first. Leave just a soft
 # pan while the small star takes the weight of its thread.
 p=ease(u/.72)
 q=ease(u/.565)
 hub=complex(lerp(960.,m.hub.real,p),lerp(536.,m.hub.imag,q))
 return hub,lerp(493.35,371.,q),p
def faded(v,hub,r,u):
 fall=S(u,0.,.235)
 if fall>=1.:return
 with v.at(*xy(hub),r/493.35):
  for j in range(6):
   n=j//2
   off=(-1.,1.)[j%2]
   x=(618.,687.,618.)[n]*off;y=(174.,504.,820.)[n]-536.
   taper=1.-fall
   with v.at(x,y,taper):
    v.c.translate(-960.-x,-536.-y)
    clock.meteor(v,clock.STOP,j)
  # Recede into the slowly opening shadow of the moon.
  with v.at(0.,-26.*fall,1.-.093*fall):
   v.c.translate(-960,-536)
   blend(v,1.-fall,clock.letters)
  for i in range(60):
   a=-90.+i*6.
   long=i%5==0
   extent=(42. if long else 16.)*(1.-fall)
   v.line(*pt(0,0,416.,a),*pt(0,0,416.-extent,a),C,4.9 if long else 2.15,.9*(1.-fall))
  for j in range(4):
   a=-90.+90.*j
   for sign in (-1.,1.):
    v.arc(0,0,451.,a,36.*sign*(1.-fall),SB,3.3,.9*(1.-fall))
    v.arc(0,0,471.,a,24.8*sign*(1.-fall),C,1.98,.91*(1.-fall))
   if j%2:
    x,y=pt(0,0,459.,a)
    v.star(x,y,19.3*(1.-fall),P,1,a+35.*fall,1.09)
    v.star(x,y,5.2*(1.-fall),C,1,a+35.*fall)
def phase(u):return S(u,.052,.503)
def shape_at(u,m,hub,r):
 section=phase(u)
 inner=r*(484.65/493.35*(1.-section)+.96*section)
 shift=section*complex(-91.,-74.)*r/200.*1.32*k.turn(49.+m.roll)
 return hub+shift,inner
def printkit(v,m,hub,r,u):
 # Rise through the gold of the lower crescent. The tips of the ears
 # are wholly hidden when we start. Never slice them with the inner arc.
 reveal=S(u,.171,.53)
 if reveal<=0.:return
 scale=.643+.357*reveal
 high=(1.-reveal)*(476.-207.*phase(u))
 q=1.-S(u,.391,.593)
 with v.at():
  if reveal<1.:v.disc(*xy(hub),r)
  with v.at(*xy(hub),r/371.,m.roll):
   with v.at(0.,high,scale):
    if q<.0001:cat.kit(v,m)
    else:
     mask=sk.ColorFilters.Blend((int(q*255+.5)<<24)+(P&0xffffff),sk.BlendMode.kSrcATop)
     v.c.saveLayer(None,sk.Paint(AntiAlias=True,ColorFilter=mask))
     cat.kit(v,m)
     v.end()
def train(u,m,hub,r):
 bead,a=k.star_at(u)
 f=S(u,.069,TETHER)
 pad=hub+(m.anchor-m.hub)*r/371.
 target=hub+(bead-m.hub)*r/371.
 point=lerp(hub+459j*(r/493.35),target,f)
 return point,a*f,pad
def sky(v,u,hub,r):
 if u<.372:
  clock.sky.field(v)
  v.all(D,S(u,0.,.372))
 # Keep an empty ellipse around the swinging thread, and a quiet dial.
 rng=rseed(12)
 for j in range(162):
  x=rng.uniform(-80,1920)+u*19*(.61+.7*rng.random())
  y=rng.uniform(-20.,1100.)
  z=rng.uniform(1.,4.)
  amp=sin(rng.uniform(1.1,3.15)*u+j*23.)
  a=(.625+.321*amp)*S(u,.082,.415)
  a*=S(abs(complex(x,y)-hub),r+48.,r+117.)
  a*=1.-S(x,879.,1007.)*S(y,168.,266.)*(1.-S(y,801.,889.))
  a*=S(hypot((x-493.)*.42,y-942.),124.,175.)
  if a<=.001:continue
  if j%7==0:v.star(x,y,9.+5.6*amp,P if j%3==0 else C,a,12.*sin(.31*u+j),1.28)
  else:v.dot(x,y,z,C,a)
def letters(v,u,p):
 # The words drift as one shallow arc, like the curve of the moon.
 # Their order follows the voice. Each new one has space of its own.
 head,settle=-.418,1.067
 q=res(S(u,head,settle),S(-.017,head,settle),1.)
 for j in range(4):
  d=j-1.5
  x=lerp(1549.+130.*j,1413.+164.*d,q)
  y=lerp(354. if j==1 else 363.,388.,q)-3.*d-(13.+6.*q)*d*d
  rot=-.75-d*(6.+3.*q)
  v.sing('dromantic',x,y,119.+15*q,C,'m700',1.,j,j+1,how='float',r=rot,
         a=S(u,0,.073),lead=(.138,.133,.145,.132)[j])
 v.sing('dromantic',1165,652,96,C,'m650',1.1,4,5,how='rise')
 v.sing('dromantic',1498,643,218,P,'m900',1.082,5,7,how='float',r=-3)
def line_z(v,z,size,tilt):
 if size<1.:return
 with v.at(*xy(z),size/40.,tilt):
  v.curve([(-15,-15),(2,-18,16,-18),(10,-9,-10,8,-15,17),
           (-10,15,3,13,18,14)],C,5.4)
def sleeping(u):
 for j in range(5):
  start=.48+.374*j
  q=(u-start)/1.013
  if 0.<q<1.:
   size=sin(pi*q)**.84*(29.+27.*q)
   z=complex(-198.+194.*q,-98.-175.*sin(pi*q/2))
   yield z,size,14.5*sin(pi*2*q)
def wink(v,m,hub,r,u):
 top=S(u,.015,.571)
 z=lerp(hub-459j*r/493.35,hub+(46.-291j)*k.turn(m.roll),top)
 r0=22.+4.8*top+3.8*sin(4.*u)*top
 for j in range(3):
  r0+=7.2*event(u,1.337+j*.374,.292)
 v.star(*xy(z),r0,P,1.,90.-78.*top+11.*u,1.12)
 v.star(*xy(z),.331*r0,C,1.,90.-78.*top+11.*u,1.12)
 with v.at(*xy(hub),r/371.,m.roll):
  for pt,size,th in sleeping(u):line_z(v,pt,size,th)
def sleep(v,words=True):
 u=v.t-k.START
 m=k.pose(u)
 hub,r,p=travel(u,m)
 v.all(D)
 sky(v,u,hub,r)
 faded(v,hub,r,u)
 with v.at():
  edge,rad=shape_at(u,m,hub,r)
  v.disc(*xy(edge),rad,True)
  v.dot(*xy(hub),r,P)
 v.dot(*xy(hub),r+20.,SB,.54*S(u,.282,.548),3.)
 bead,a,hand=train(u,m,hub,r)
 wire=S(u,TETHER,.649)
 if wire>0.:
  cm=m._replace(hub=hub,anchor=hand)
  blend(v,wire,cat.wire,cm,bead,a,1)
 printkit(v,m,hub,r,u)
 size=19.3+25.7*S(u,.032,.473)
 # The star at six o'clock is the bob. Keep its proportions right
 # through the splice, then let it swing free of the minutes.
 pull=S(u,.034,.166)
 if pull>0.:
  with v.at():
   v.disc(*xy(hub),r)
   v.star(*xy(bead),size+8.,D,pull,-degrees(a),1.108)
 if pull<1.:
  scale=lerp(1.,1.108,pull)
  spin=90.-degrees(a)*pull
  v.star(*xy(bead),size*scale,P,1.,spin,lerp(1.09,1.,pull)/scale)
  v.star(*xy(bead),lerp(5.2,.331*size,pull)*scale,C,1.,spin,lerp(.95,1.,pull)/scale)
 else:cat.lantern(v,bead,a,size)
 wink(v,m,hub,r,u)
 if words:letters(v,u,p)
