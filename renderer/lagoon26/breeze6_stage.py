"""Scoped animation for the first wind and the floating print.
The host keeps jetty+floatlight+postmarks on the photograph from 57–63 s
and the unmodified base after 63 s. This patch only intercepts in-range shots."""
from paper import *
from indicate import xy,turn,keys
from sunlace import fade
from relay import tint,pool
from breezy import breath
from acting_curves import Curve as K
from contextlib import contextmanager
import cut,shutter
import turnleaf as turner,saltwind as pup,singalong as printday,sunbranch as leaf
import brises as bay,zephyrhead as girl,instamoment as snap
def mount(key,a,b,paint,aperture=None):
 assert 59.52<=a<b<=67.137
 if getattr(cut,'_breeze6_'+key,False):return
 draw=cut.draw;prior=shutter.samples
 def render(v):
  if a<=v.t<b:return paint(v,draw)
  return draw(v)
 def samples(t):
  if a<=t<b:
   mode=aperture(t)
   if mode is not None:return mode
  return prior(t)
 cut.draw=render
 if aperture is not None:shutter.samples=samples
 setattr(cut,'_breeze6_'+key,True)
@contextmanager
def window(v,x,y,w,h,a):
 with v.at():
  v.clip(x,y,w,h)
  with fade(v,a):yield
def gradient(v,x,y,colors,spots=None,mode=sk.BlendMode.kSrcOver):
 p=sk.Paint(BlendMode=mode)
 p.setShader(sk.GradientShader.MakeLinear([xy(x),xy(y)],colors,spots))
 v.c.drawPaint(p)
def aura(v,z,r,hue,a,mode=sk.BlendMode.kSrcATop):
 if a<.001 or r<.001:return
 p=sk.Paint(BlendMode=mode)
 p.setShader(sk.GradientShader.MakeRadial(xy(z),r,
  [tint(hue,a),tint(hue,a*.701),tint(hue,a*.157),tint(hue,0.)],[.0,.203,.699,1.]))
 v.c.drawCircle(*xy(z),r,p)
