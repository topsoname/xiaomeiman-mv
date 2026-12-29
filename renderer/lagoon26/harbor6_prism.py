"""Local turn at dusk. Use the existing night lighting, never install it
permanently in a process which was using the unmodified day plates."""
from paper import *
from indicate import xy,turn
from sunlace import fade
from relay import tint,pool,ray,wavelet
from contextlib import contextmanager
import cut,shutter
import harbor as h,starwell as s
import pinwhorl as day,evenfall as ev
import nightquay as night,moonwatch as mw
import jarcamera
@contextmanager
def lighted():
 if getattr(h,'_gleam',False):
  yield
  return
 original=(h.lastboat,h.lagoon,h.ferry,s.visitor)
 try:
  night.install()
  yield
 finally:
  h.lastboat,h.lagoon,h.ferry,s.visitor=original
  if hasattr(h,'_gleam'):del h._gleam
def mount(key,a,b,draw,exposure=None):
 assert 126.<=a<b<=132.
 if getattr(cut,'_harbor6_'+key,False):return
 old=cut.draw
 prior=shutter.samples
 def paint(v):
  if not a<=v.t<b:return old(v)
  with lighted():return draw(v,old)
 def blinks(t):
  if a<=t<b:
   q=exposure(t)
   if q is not None:return q
  return prior(t)
 cut.draw=paint
 if exposure is not None:shutter.samples=blinks
 setattr(cut,'_harbor6_'+key,True)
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
def pin(u,pan):
 scale=.718+.045*pan
 pos=complex(941.-64.*pan,1096.-scale*1153.-5.*sin(u*2.61))
 base=582.+516.j
 return pos+scale*(base+(639.72+201.j-base)*turn(mw.tilt(u)))
@contextmanager
def window(v,x,y,a):
 with v.at():
  v.clip(x,y,2200.-x,1240.-y)
  with fade(v,a):yield
def oldpin(t):
 return day.target(t)+.34+.58j
