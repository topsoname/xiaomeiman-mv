"""Release the leaf from the puppy photograph. Its stem and point in
world space span both the developed print and the sunlit second shot."""
from paper import *
from indicate import keys,turn,xy
from moonwake import blend
import saltwind as dog, singalong as printday, brises as wind, sunbranch as leaf

OPEN=62.573
def background(v,t):
 u=t-leaf.START
 a=S(t,62.049,62.818)
 v.all(mix(C,P,a))
 k=S(t,62.236,63.016)
 if k>0.:
  with wind.wash(v,k):
   leaf.cloud(v,-73.+u*21.,154.,496.)
   leaf.cloud(v,2008.-45.*u,683.,456.)
  w=S(t,62.266,62.985)
  with v.at(63.*(1.-w),-271.*(1.-w)):
   blend(v,S(t,62.246,62.948),leaf.corner,u)
 if t>62.592:leaf.wake(v,u)
 if t>62.627:blend(v,S(t,62.627,63.052),leaf.flying,u)
def wave(v,t):
 u=t-printday.T0
 if t<62.32:return printday.paper(v,u)
 if t>=62.758:return
 lo,hi,w,y=62.438,62.807,714.,-.521
 k=S(t,lo,hi)
 if k>=1.:return
 g=1.-S(t,62.541,62.758)
 if not g:return
 # Diagonal, lift from the margin towards the current leaf.
 d=complex(sqrt(1.-y*y),y)
 e=complex(525.,496.)
 start=lerp(-721.,696.+w,k)
 shader=sk.GradientShader.MakeLinear([xy(e+(start-w)*d),xy(e+start*d)],[0x00ffffff,WH],[0.,1.])
 p=sk.Paint(BlendMode=sk.BlendMode.kDstIn)
 p.setShader(shader)
 v.c.saveLayer(None,pm(WH,g))
 printday.paper(v,u,True)
 v.c.drawPaint(p)
 v.end()
def right(v,t):
 u=t-printday.T0
 if t<=62.511:return printday.words(v,u)
 if t>=62.821:return
 k=S(t,62.511,62.816)
 z=lerp(948.,2493.,k)
 a=1.-S(t,62.561,62.821)
 p=sk.Paint(BlendMode=sk.BlendMode.kDstIn)
 p.setShader(sk.GradientShader.MakeLinear([(z-914.,553.),(z,494.)],[0x00ffffff,WH],[.0,1.]))
 v.c.saveLayer(None,pm(WH,a))
 printday.words(v,u)
 v.c.drawPaint(p)
 v.end()
def slip(v,t):
 if t<62.32:return
 if t<OPEN:
  q,w,a,h=dog.spot(dog.exposure(t-printday.T0))
  z=525.+496.j+(q-383.-481.j)*turn(-4.72)*(767./926.)
  return dog.leaf(v,*xy(z),w*(767./926.),a-4.72,h,N,C)
 u=keys(t,((OPEN,.0,.0),(62.835,.189,.834),(63.049,.354,.861),(63.385,.651,.977),(63.66,.944,1.)))
 leaf.close(v,u)
def onboard(v):
 t=v.t
 background(v,t)
 wave(v,t)
 if t<62.63:blend(v,1.-S(t,62.354,62.63),printday.first,t-printday.T0)
 right(v,t)
 if 62.563<t<63.174:
  a=dog.breath(t,62.565,62.847,63.174)
  with v.at(*xy(leaf.Z)):
   path=shape((-156.,145.),(-91.,124.,-103.,37.,-26.,53.),(113.,83.,-82.,125.,67.,41.),(214.,-42.,341.,141.,486.,276.))
   v.trace(path,S(t,62.533,63.213),C,4.54,.861*a,S(t,62.696,63.323))
 slip(v,t)
 if t>=62.655:blend(v,S(t,62.676,62.767),leaf.lyrics,t-leaf.START)
