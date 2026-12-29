"""Moving text never becomes a handful of separate strokes. In one phrase
the pressure wave reaches the characters, in the next it turns into a drop.
All notes, beats, syllable times and the original path of the cat are kept."""
from paper import *
from sunlace import fade
import droplets
import seaglass as j
import bottlesong as b
from stitch_stage import mount
A=104.176
B=106.277
def wave(t):
 # Borrow the first two frames from the blue field, returned by the time
 # the blossom reaches the lip. The crest always clears the bottle.
 lag=.041*(1.-S(t,104.227,104.691))
 return b.crest(t-lag)
class Surface:
 def __init__(self,v,edge):
  self.v=v
  self.edge=edge
 def __getattr__(self,key):return getattr(self.v,key)
 def char(self,ch,x,y,sz,c,style='m900',a=1.,r=.0,*other,**kw):
  high=max(self.edge[round((x+12.+shift*sz)/10.)][1]for shift in (-.46,.0,.46))
  clear=y-.436*sz-high
  amount=1.-S(clear,-22.,207.)
  if amount<.999:
   self.v.char(ch,x,y+27.*amount,sz*(1.-.097*amount),c,style,
               a*(1.-amount),r-3.5*amount,*other,**kw)
def beach(v):
 t=v.t
 m=b.Score(t)
 edge=wave(t)
 v.all(C)
 m.lines(v)
 m.front(Surface(v,edge),petal=False)
 with v.at():
  v.clipshape(polygon(edge+[(1944.,-502.),(-11.,-502.)]))
  v.all(L)
  with v.at():
   v.clipshape(polygon([(x,y-73.)for x,y in edge]+[(1944.,-502.),(-11.,-502.)]))
   b.blue(v,t>=b.LOCK)
  v.poly([(x,y-25.55)for x,y in edge],C,8.9)
 if t<b.LOCK:b.petal(v)
class Clear:
 def __init__(self,v):self.v=v
 def __getattr__(self,key):return getattr(self.v,key)
 def sing(self,*args,**kw):return None
COLOR=0xff2b56b7
def label(v):
 t=v.t
 k=S(t,106.145,106.254)
 if k>=1.:return
 with v.at(345.,588.+13.*sin(pi*k),1.-.596*k,-2.46*k):
  v.c.translate(-345.,-588.)
  with fade(v,1.-S(k,.0,.848)):
   v.sing('collect',376,398,178,N,'m900',1.17,0,2,r=-3,how='bloom')
   v.sing('collect',492,633,151,[N,COLOR,N,COLOR],'m900',1.14,2,6,
          how='hit',lead=(.211,.236,.239,.331),amplitude=.77)
def day(v):
 t=v.t
 if t<104.735:return beach(v)
 if t<droplets.ENTRY:
  b.blue(Clear(v))
 else:
  droplets.bridge(Clear(v),.0,.0,.0)
 label(v)
def install():mount('tide',A,B,day)
