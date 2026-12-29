"""Follow the tiny star already engraved in the stem. A gleam passes under
the first petal, and a response goes around the flower with a delay."""
from pearlpetals32 import *
import pearlpetals32 as face
import stitch_bloom as b
from dataclasses import asdict
@dataclass(frozen=True)
class Flight(Run):
 wink:float=.0
 arrive:float=6583.7
 tone:float=.0
 warm:float=.7
 lengthen:float=10.
 paint:float=.686
 ease:float=1.
 beat:float=.0
def extend(index,**kw):return Flight(**vars(test.cells[index])).mod(**kw)
cw=(.76,.0,.226,.56,1.)
bridge=(.492,.0,.17,.746,1.)
tests=[None,extend(7),
 extend(7,wink=1.,arrive=6586.,tone=.781,metal=.58,start=6578.,last=6614.,spread=.481),
 extend(5,wink=.92,arrive=6585.,tone=1.,start=6579.,last=6613.,rank=cw,width=.304,metal=.737,flip=-1),
 extend(3,wink=.972,arrive=6584.3,tone=.6,warm=.921,rank=bridge,width=.306,turn=3.4,weight=14.3,metal=.773,spread=.65,core=.24),
 extend(6,wink=.841,arrive=6587.,tone=1.,warm=.982,start=6579.,last=6614.,rank=bridge,width=.278,turn=5.8,flip=1,belly=12.,metal=.767,spread=.56,core=.258),
 extend(7,wink=.951,arrive=6587.,tone=.17,warm=.722,rank=test.loop,width=.319,start=6577.,last=6615.,spread=.581,flip=-1,metal=.45,turn=-2.9),
 extend(3,wink=1.,arrive=6585.9,tone=.382,warm=.865,spread=.618,rank=circle,width=.294,metal=.66,core=.26,turn=5.,start=6578.,last=6614.1),
 extend(5,wink=1.,arrive=6588.1,tone=1.,width=.326,rank=bridge,flip=1,turn=3.,metal=.618,spread=.561,start=6578.,last=6615.)]
def direct():
 old=b.branches
 def bend(v,stamp,x,r):
  f=v.t*60.;k=state[0]
  if not isinstance(k,Flight)or not k.wink or f<=k.begin or f>6620.:return old(v,stamp,x,r)
  count=-1
  star=v.star
  line=v.line
  def fire(X,Y,s,*args,**kw):
   nonlocal count
   count+=1
   if count!=8:return star(X,Y,s,*args,**kw)
   lag=S(f,k.begin,k.arrive+4.2)
   heat=sin(lag*pi)
   q=S(f,k.begin-.1,k.arrive+2.9)
   p=lerp(X,412.,lag)
   cx=lerp(X,p,k.wink)
   gold=mix(R,P,k.tone)
   co=mix(N,gold,k.warm*S(q,.0,.402))
   cap=lerp(s,k.lengthen+5.2,S(q,.0,.584))
   if q>=.977:return
   # A hairline of warm light follows the glint midway along the stem.
   v.line(X,0.,cx,.0,co,4.4,heat*.787*k.wink)
   star(cx,0.,cap,co,k.wink*(1.-S(q,.746,.977)),13.*lag)
   star(cx,0.,cap*.475,C,heat*.92)
  v.star=fire
  try:old(v,stamp,x,r)
  finally:v.star=star
 b.branches=bend
def begin(k):face.begin(k);direct()
def install():begin(tests[4])
