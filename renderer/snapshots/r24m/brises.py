"""A laugh on the wind, in the same place on the next image."""
from paper import *
from indicate import xy,turn,keys
from breezy import breath
from saltwind import leaf
from graphics import cloud
from contextlib import contextmanager
from acting_curves import Curve as K
import sunbranch as sun
import zephyrhead as girl

TAKE=64.274
@contextmanager
def wash(v,a):
 if a>=.99995:yield;return
 v.c.saveLayer(None,pm(WH,a))
 try:yield
 finally:v.c.restore()

def framing(t):
 # A single push in. Keep the pin, the eyelid and the V of the collar
 # inside the frame. Let the fringe overshoot the blue disc.
 f=S(t,63.971,67.486)
 u=1.037+.054*f
 return 1361.-54.*f-723.*u,63.-10.*f,u
def sea(t):
 k=S(t,64.116,67.333)
 return 1352.-16.*k,529.+8.*k,478.+27.*k
def air(v,t,alpha=1.):
 x,y,r=sea(t)
 with v.at():
  v.disc(x,y,r)
  with wash(v,alpha):
   cloud(v,1188.+82.*(t-64.),778.-5.*(t-64.),164.)
   cloud(v,1701.+46.*(t-64.),722.,231.)
   b=853.+29.*sin(1.37*(t-64.))
   for j in range(3):
    dx=(t-64.)*79.
    x0=1265.+222.*j+dx
    v.curve([(x0-406.,b-96.*j),(x0-169.,b-138.*j-61.,x0+99.,b-62.*j+45.,x0+366.,b-145.*j)],C,5.-j,.873)
def twoleaves(v,t):
 # Continue the wind from the singing leaf without restarting either orbit.
 u=t-sun.START
 if t<=TAKE:
  sun.flying(v,u,123.*S(t,63.944,64.397))
  return
 e=t-TAKE
 q=S(u,.1,1.72)
 z=complex(944.+165.*cos(2.08*u+.35)+201.*S(e,.034,1.127),
           86.+106.*q-376.*S(e,.0,.932))
 leaf(v,*xy(z),159.-21.*q,-51.+33.*sin(u*2.53)+25.*S(e,.0,1.04),
     .801-.38*sin(u*3.7),mix(C,L,S(e,.0,.37)),R)
 z=1651.+123.*S(t,63.944,64.397)+383.*S(e,.0,1.017)+1j*(929.+15.24*sin(6.*u)-338.*S(e,.031,1.235))
 leaf(v,*xy(z),171.+32.*q,-52.+37.*sin(2.61*u-.5)+75.*S(e,.03,.88),
     .941-.37*cos(5.5*u),R,C)
 if u<1.706:sun.motes(v,u)
def letters(v,t):
 for j,(ch,b) in enumerate(zip(*Q['whisper'])):
  x,y,n,ang=((264.,394.,232.,-8.),(526.,342.,229.,-8.),(267.,662.,144.,-6.),
      (463.,629.,161.,-6.),(662.,599.,160.,-7.))[j]
  lead=.052 if j==0 else .131
  rt=t-b+lead
  a=S(rt,.0,.117 if j==0 else .19)
  if a<=.0002:continue
  u=1.-arrive(rt,.0,.473)
  w=breath(t,65.238+.1*j,65.956+.08*j,66.728+.09*j)
  v.sing('whisper',x-36.*u+8.*w,y+15.*u-11.*w,n*(1.-.038*u),R if j==1 else N,
       'm900',1.,j,j+1,r=ang-3.47*u-1.87*w,how='hold',a=.46+.54*a,lead=lead)
def seeds(v,t):
 for j,dx in enumerate((.0,.176,.317)):
  b=t-dx
  k=S(b,64.721,66.769)
  z=complex(-97.+982.*k,169.-29.*k+47.*sin(5.76*k+.48*j)-27.*j)
  leaf(v,*xy(z),(92.-14.*j)*(1.-S(k,.61,.959)), 
      -28.+37.*cos(5.*k+j*.46),(.7+.21*(2-j))*cos(3.64*k+1.44+j*.434),(R,N,L)[j],C)
def current(v,t):
 # A line from below the words, turning under the red knot.
 u=t-TAKE
 path=shape((-87.,886.),(195.,733.,598.,1025.,831.,815.),
          (1001.,662.,831.,630.,807.,739.),(777.,901.,1318.,990.,2065.,483.))
 with v.at():
  v.trace(path,S(u,.157,2.279),U,3.69,.78,S(u,.724,3.166))
  v.trace(path,S(u,.411,2.436),L,2.64,.86,S(u,.902,3.187))
def act(v,t):
 x,y,s=framing(t)
 with v.at(x,y,s):
  girl.player().act(v,girl.Pose(t))
def on_wind(v,t):
 # Reveal the profile from chin to hair in the direction of the wind.
 # Two complementary exposures keep midnight ink opaque wherever
 # the silhouette of the leaf coincides with a lock of hair.
 u=t-sun.START
 if t<=64.091:return sun.close(v,u)
 f=S(t,64.107,64.567)
 if f>=1.:return act(v,t)
 k=S(t,64.091,64.518)
 fade=S(t,64.156,64.288)
 stem=1.-S(t,64.113,64.26)
 def passing():sun.close(v,u,(46.-132.j)*k,22.*k,1.+.028*k,1.-.366*k,fade,stem)
 if f<=.0:return passing()
 w=976.
 d=turn(2.27)
 origin=1357.+479.j
 sh=lerp(-846.,825.+w,f)
 pp=[xy(origin+(sh-w)*d),xy(origin+sh*d)]
 def coat(fn,a,b,paint):
  v.c.saveLayer(None,paint)
  fn()
  p=sk.Paint(BlendMode=sk.BlendMode.kDstIn)
  p.setShader(sk.GradientShader.MakeLinear(pp,[a,b],[.0,1.]))
  v.c.drawPaint(p)
  v.end()
 v.c.saveLayer(None,None)
 coat(passing,0x00ffffff,WH,None)
 coat(lambda:act(v,t),WH,0x00ffffff,sk.Paint(BlendMode=sk.BlendMode.kPlus))
 v.end()
def score(v):
 t=v.t
 u=t-sun.START
 # Let the inked leaf be the darkest part of the transition.
 white=S(t,63.971,64.649)
 v.all(mix(P,C,white))
 blue=S(t,64.079,64.662)
 v.dot(*sea(t),L,blue)
 if blue>.0:air(v,t,blue)
 gone=S(t,64.019,64.282)
 if gone<1.:
  with wash(v,1.-gone):
   cloud(v,-73.+u*21.,154.,496.)
   cloud(v,2008.-45.*u,683.,456.)
   sun.wake(v,u)
   sun.corner(v,u)
 clear=S(t,64.11,64.307)
 if clear<1.:
  with wash(v,1.-clear):sun.lyrics(v,u)
 if t>64.18:letters(v,t)
 twoleaves(v,t)
 if t>=TAKE:
  current(v,t)
  seeds(v,t)
 on_wind(v,t)
