"""A visitor behind the glass. Test independent foreground / rail and
cat lifts against printing from white. Nothing changes after the answer
hits, so the original held instant stays valid everywhere it is printed."""
from cyanplate32 import *
import cyanplate32 as cyan
import rp_photos as model
from dataclasses import dataclass
from contextlib import contextmanager
from math import sin,pi
@dataclass(frozen=True)
class Entry(Ink):
 get:float=84.267
 see:float=85.401
 railup:float=84.652
 railat:float=85.341
 frame:float=219.
 hold:float=466.
 tint:float=.37
 bright:float=84.631
 clear:float=85.357
 left:float=35.
 spread:float=.04
 tail:float=.0
 peek:float=.0
gatecard=Entry(**vars(cyan.tests[7]))
tests=[None,cyan.tests[3],gatecard,
 gatecard.mod(get=84.068,see=85.289,railup=84.763,railat=85.351,frame=228.,hold=565.,tint=.299,left=14.,spread=.051),
 gatecard.mod(get=84.223,see=85.364,railup=84.474,railat=85.223,frame=244.,hold=486.,tint=.588,left=26.,spread=.044),
 gatecard.mod(get=84.067,see=85.319,railup=84.536,railat=85.292,frame=222.,hold=501.,tint=.376,left=34.,spread=.094),
 gatecard.mod(get=83.963,see=85.276,railup=84.068,railat=85.273,frame=584.,hold=139.,tint=.521,left=11.,spread=.57/10),
 gatecard.mod(get=84.18,see=85.46,railup=84.499,railat=85.193,frame=209.,hold=451.,tint=.741,left=64.,spread=.085)]
@contextmanager
def silver(v,opacity):
 if opacity<.9999:
  h=1.-opacity
  a=sk.Paint()
  a.setColorFilter(sk.ColorFilters.Matrix([
    opacity,0.,0.,0.,h,0.,opacity,0.,0.,.956*h,0.,0.,opacity,0.,.884*h,0.,0.,0.,1.,0.]))
  v.c.saveLayer(sk.Rect.MakeLTRB(-8.,-8.,1008.,1008.),a)
  try:yield
  finally:v.end()
 else:yield
def action(t,k):
 a=S(t,k.get,k.see)
 b=S(t,k.railup,k.railat)
 return k.hold*(1.-a),k.frame*(1.-b),k.left*(1.-a),a,b
def show(v,t,u,P):
 lift,yr,side,a,b=action(t,P)
 opacity=lerp(P.tint,1.,S(t,P.bright,P.clear))
 # The rail and both feet travel together. The head crosses behind them.
 with silver(v,opacity):
  with v.at(0.,yr):
   with v.at(side,lift):
    model.kitten(v,u,False)
   model.dock(v,u)
   for j in (-1,1):
    lag=P.spread*(j+1)*.5
    # Tiny alternating squeeze as each foot accepts the cat's weight.
    d=sin(pi*S(t-lag,P.railup+.26,P.railat+.04))
    x=500.+111.*j
    with v.at(x,835.,1.+.064*d,2.4*d*j,1.-.118*d):
     with v.at(-x,-835.):model.foot(v,u,j)
def begin(preset):
 cyan.begin(preset)
 origin=watch.hand
 def ahead(v,t,L,k,level):
  origin(v,t,L,k,level)
  P=selected[0]
  if isinstance(P,Entry)and 83.78<t<=84.925:
   radius=lerp(337.,390.,S(t,84.693,84.925))
   with v.at():
    v.disc(0.,0.,radius)
    with v.at(-431.,-431.,431./500.):
     show(v,t,photo.exposure(t-dawn.SNAP),P)
 watch.hand=ahead
 original=printlab.printcat
 def onglass(v,t,u,tint,alpha):
  P=selected[0]
  if isinstance(P,Entry)and t<85.477:show(v,t,u,P)
  else:original(v,t,u,tint,alpha)
 printlab.printcat=onglass
def install():begin(tests[2])
