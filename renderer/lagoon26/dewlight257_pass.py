"""The same reflected image develops from water to skin. The middle of
the wave and the rose are simultaneous, moving centres of the reveal."""
from paper import *
import lowtide,embrace,wellwater as pond,droplet257 as drop
import dew6_plane as sky,pinfall as pin,nautical as dress
from indicate import xy

def wetlight(v,cam,t,Q):
 if t<=202.308 or t>=202.642:return sky.skyshine(v,cam,t,Q)
 amount=1.-.759*S(t,202.308,202.444)*(1.-S(t,202.493,202.642))
 v.c.saveLayerAlpha(None,round(255.*amount))
 sky.skyshine(v,cam,t,Q)
 v.end()

def crop(v,g,t):
 # Below the pin the navy ice slowly turns into her own hair.
 u=t-202.
 z=S(u,.306,.608)
 if z>=1.:return
 cam,c=pond.sky(t)
 q,_=pin.flight(g)
 x=lerp(q,c,.388+.612*z)-79.j*(1.-z)
 ratio=.94+.06*z
 r=lerp(pond.halo(t)[0]*1.512,1250.,lerp(z,S(z,0.,.973),.478))
 if r<.001:return
 with v.at(*xy(x),r,.0,ratio*r):
  p=sk.Paint(AntiAlias=True)
  sh=sk.GradientShader.MakeRadial((.0,.0),1.,
      [op(WH,s)for s in (1.,1.,.85,.39,.012,0.)],[0.,.406,.553,.775,.974,1.])
  p.setShader(sh)
  p.setBlendMode(sk.BlendMode.kDstIn)
  v.c.drawPaint(p)

def wash(v,g):
 t=g.t
 a=S(t,202.308,202.571)
 if a<=.0:return
 col=S(t,202.296,202.639)
 p=sk.Paint(AntiAlias=True)
 if col<1.:
  n=mix(J,0xff162649,col);r=mix(L,0xffFF573D,col);c=mix(0xffedf4fc,C,col)
  p.setColorFilter(pin.plates(n,r,c))
 p.setAlphaf(float(a))
 v.c.saveLayer(None,p)
 with v.at(*xy(g.pos),g.scale):dress.act(v,g,pin.bare())
 crop(v,g,t)
 v.end()

def install():
 old=pond.draw
 portrait=embrace.figure
 face=lowtide.printface
 def falling(v,t):
  if drop.BREAK<=t<202.644:return drop.draw(v,t,wetlight)
  return old(v,t)
 def carrier(v,t,words=True):
  return drop.approach(v,t,face,drop.features,words)
 def appear(v,g):
  if 202.308<g.t<202.694:return wash(v,g)
  return portrait(v,g)
 lowtide.printface=carrier
 pond.draw=falling
 embrace.figure=appear
