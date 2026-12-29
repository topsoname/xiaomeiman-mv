"""A reply to the little clock. The print holds the very last expression."""
from seatmate import *
from graphics import corners

def breakers(v,t):
 y=481.
 v.box(-105.,y,1210.,472.,U)
 for j,(x,h,r) in enumerate((
    (24,17,45),(70,38,38),(153,24,60),(114,128,41),(53,179,56),(234,152,31),
    (962,37,46),(835,21,51),(931,114,79),(994,175,124),(777,136,62),
    (895,207,33),(828,191,59),(8,81,61),(926,237,121),(262,68,44),(218,240,76),
    (36,211,98),(111,277,89),(181,257,42),(889,54,53),(741,53,64),(769,72,43))):
  a=sin(t*2.94+2.54*j)
  v.bar(x+7.28*t,y+h,r*(.698+.27*a),.0,C,2.4+h*.0096,.65+.16*a)
 # A few pearls of light are reflected directly beneath the sun.
 for i,(x,h)in enumerate(((239,17),(276,32),(215,28),(232,54),(215,76),(178,62),
        (293,57),(358,97),(214,131),(245,146),(181,99),(199,183),(218,126),
        (205,219),(189,254),(196,196),(118,202),(138,186),(249,248))):
  a=.5+.5*sin(t*3.907+2.495*i)
  v.bar(x+4.6*t,y+h,(.36+.64*a)*(43.+h*.13),.0,C,2.62+h*.016,.6+.35*a)
 for x,h,r,offset in ((201,147,21.,.27),(879,133,14.,.93),(126,80,12.,.12),(835,22,13.,1.68)):
  a=breath(t,offset-.37,offset,offset+.463)
  v.star(x+5.*t,y+h,r*a,C,1.,0.,1.3)

def scene(v,t):
 v.all(L)
 v.dot(316.,272.-22.*S(t,-.1,1.899),143.,R)
 cloud(v,785.-27.*t,119.,341.,C)
 breakers(v,t)
 kitten(v,t)
 # A catchlight, then one held in the negative after the wink.
 for x,y,n,b,k in ((486.,187.,16.,.35,.18),(203.,351.,13.,1.17,.18),
     (787.,296.,29.,1.988,.588),(821.,328.,11.,2.117,.47)):
  a=breath(t,b-.298,b,b+k)
  v.star(x,y,n*a,C,1.,.0,1.19)

def inside(v,age=SNAP):
 with v.at(-360.,-360.,.72):
  v.clip(.0,.0,1000.,1000.)
  scene(v,age)
@lru_cache(maxsize=1)
def negative():
 rec=sk.PictureRecorder()
 c=rec.beginRecording(sk.Rect.MakeLTRB(-481.,-481.,481.,481.))
 inside(Paper(c,T0+SNAP,1.),SNAP)
 return rec.finishRecordingAsPicture()
def impression(v):
 v.c.drawPicture(negative())
def exposure(u):
 # Settle smoothly into a still around the click.
 w=.057
 t=u-SNAP
 if t<-w:return u
 if t>=w:return SNAP
 return SNAP-(w-t)**2/(4.*w)

def answer(v,u):
 t=exposure(u)
 v.all(R)
 r=431.+26.*S(t,.083,1.822)
 v.dot(960.,540.,r+19.,C)
 with v.at(960.,540.,r/500.):
  v.disc(0.,0.,500.)
  v.c.translate(-500.,-500.)
  scene(v,t)
 lockup(v,t)
def lockup(v,t):
 for j,(x,i)in enumerate(((296.,9),(1624.,10))):
  v.sing('answer',x,542.,286.,C,'m900',1.,i,i+1,how='hit',amplitude=.521)
 corners(v,960.,540.,1750.,923.,C,66.,5.)
 for x,y,n,a,b in ((378.,348.,27.,.52,1.),(253.,728.,14.,.694,1.7),
        (1535.,738.,25.,1.208,1.773),(1713.,326.,19.,1.465,1.924),
        (1396.,218.,38.,1.999,2.63),(1447.,238.,14.,2.11,2.78),
        (573.,902.,19.,2.09,2.589)):
  v.star(x,y,n*breath(t,a-.217,a,b),C,1.,0.,1.13)
