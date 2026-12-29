"""Two simultaneous images resolve into the two real glints in the subjects' eyes."""
from paper import *
from indicate import xy
from relay import ray,pool,tint
import dualprint as close
import onecrossing as sea
from os import environ
STYLE=int(environ.get('EYES','3'))
A=194.268;B=194.937
PUPILS=(453.33+491.42j,602.3+379.66j)
def view(v,t,j,where,r):
 if r<.05:return
 o=(close.cards.left(t) if j==0 else close.cards.right(t))
 with v.at(*xy(where),r/269.):
  with v.at(*xy(-close.WINDOWS[j])):
   sea.h.scene(v,t,o,j)
   if j:sea.w.bow(v,t)
def wash(v,c,r,k):
 # Maintain a zone of unchanged image, and a warm moving edge with a much softer
 # trailing half. The opposite coast has already dissolved where the eyes are readable.
 g=sk.Paint(pm(WH));g.setBlendMode(sk.BlendMode.kDstIn)
 extent=1.9*r
 hi=1.72-2.37*k
 stop=[.0,.05,.17,.284,.40,.53,.64,.76,.87,1.]
 a=[1.-S(u*1.9,hi-.37,hi+.626) for u in stop]
 g.setShader(sk.GradientShader.MakeRadial(xy(c),extent,[tint(WH,a0) for a0 in a],stop))
 v.c.drawRect(sk.Rect.MakeLTRB(c.real-2*r,c.imag-2*r,c.real+2*r,c.imag+2*r),g)
def bloom(v,t,j,c,r,z,eye,dt):
 # As the photos warm, draw the pupils cleanly, then develop the surroundings.
 # A single sunlit front masks the gap between the two exposures.
 k=S(t,194.291+dt,194.615+dt)
 peak=event(t,194.308+dt,.313)
 clear=S(t,194.396+dt,194.591+dt)
 exposed=1.-S(t,194.324+dt,194.496+dt)
 if STYLE==4:
  # A narrow slit of sunshine passes logically through the two circles.
  q=S(t,194.297+dt,194.649+dt)
  loud=sin(pi*q)**1.373
  near=1. if not j else -1.
  x=lerp(c.real-1.82*r*near,c.real+1.82*r*near,q)
  if q<1.:
   with v.at():
    v.c.saveLayer(None,None)
    view(v,t,j,c,r)
    m=sk.Paint(pm(WH));m.setBlendMode(sk.BlendMode.kDstIn)
    m.setShader(sk.GradientShader.MakeLinear([(x-near*r*.77,c.imag+.13*r),(x+near*r*.77,c.imag-.13*r)],
      [tint(WH,.0),tint(WH,.036),tint(WH,.93),WH],[.0,.286,.76,1.]))
    v.c.drawRect(sk.Rect.MakeLTRB(c.real-r-1.,c.imag-r-1.,c.real+r+1.,c.imag+r+1.),m);v.end()
    g=sk.Paint(pm(WH))
    g.setShader(sk.GradientShader.MakeLinear([(x-near*r*.94,c.imag+.159*r),(x+near*r*.94,c.imag-.159*r)],
     [tint(P,0.),tint(P,.361*loud),tint(C,loud*.931),tint(GILT,.467*loud),tint(P,0.)],[.0,.31,.502,.716,1.]))
    v.c.drawRect(sk.Rect.MakeLTRB(c.real-r-1.,c.imag-r-1.,c.real+r+1.,c.imag+r+1.),g)
   pool(v,*xy(eye),.63*r,.63*r,GILT,.371*peak)
 else:
  if clear<.999:v.all(F,1.-clear)
  if exposed>.0:
   with v.at():
    v.c.saveLayerAlpha(None,round(255.*exposed))
    view(v,t,j,c,r)
    v.end()
  start=c+z*complex(-25. if not j else 13.,-20.)
  pulse=lerp(start,eye,S(t,194.322+dt,194.566+dt))
  if peak:
   pool(v,*xy(pulse),r*1.31,r*1.16,0xffffd38a,.692*peak)
   pool(v,*xy(pulse),r*.664,r*.664,C,.886*peak)
   pool(v,*xy(pulse),r*1.3,r*.064,WH,.519*peak)
   ray(v,*xy(pulse),r*.196*peak,peak,-3.,1.13)
 g=S(t,194.441+dt,194.579+dt)*(1.-S(t,194.589+dt,194.859+dt))
 ray(v,*xy(eye),13.42*z*g,g,-8.+9.*k,1.13)
GILT=0xffffdd87
def resolve(v,t,original):
 if t<A or t>B or STYLE==0:return original(v,t)
 v.all(C)
 u=S(t,A,194.636)
 close.apart(v,t)
 if t<194.35:sea.letters(v,1.-S(t,close.IN,194.35))
 for j in range(2):
  c,z=close.lens(t,j)
  r=close.RADII[j]*z
  eye=c+z*(PUPILS[j]-close.CROPS[j])
  dt=.015*j
  k=S(t,A+dt,194.622+dt)
  with v.at():
   v.disc(*xy(c),r+.2)
   if STYLE>=3:
    bloom(v,t,j,c,r,z,eye,dt)
    continue
   if STYLE==1:
    center=lerp(c,eye,k)
    size=r*(1.-k)
    if size>.16:
     view(v,t,j,center,size)
     w=sin(pi*k)**1.27
     v.dot(*xy(center),size,0xfffcb059,.15*w)
     v.dot(*xy(center),size,C,w*.83,5.71*w)
     v.dot(*xy(center),size+5.41*w,0xfffdd78d,.66*w,2.1*w)
   elif k<.99999:
    v.c.saveLayer(None,None)
    view(v,t,j,c,r)
    wash(v,eye,r,k)
    v.end()
   hit=event(t,194.335+dt,.345)
   base=event(t,194.465+dt,.401)
   glow=hit*(.42 if STYLE==1 else .89)
   pool(v,*xy(eye),r*.86,r*.86,0xffffc580,glow*.722)
   pool(v,*xy(eye),r*.665,r*.555,C,glow*.821)
   ray(v,*xy(eye),16.*z*base**.874,base,-5.+10.*k,1.21)
 for j in range(2):close.lyric(v,t,j)
def install():
 original=close.draw
 close.draw=lambda v,t:resolve(v,t,original)
