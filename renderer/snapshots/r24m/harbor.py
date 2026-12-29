"""The last ferry. The cat follows a shooting star and it reaches the jar."""
from night import *
from coastline import ferry
from types import SimpleNamespace
from moonwatch import ZERO
import cv2

@lru_cache(None)
def panel():
 a=np.zeros((1153,1364,4),np.uint8)
 s=sk.Surface.MakeRasterDirect(sk.ImageInfo.Make(1364,1153,sk.ColorType.kRGBA_8888_ColorType,sk.AlphaType.kPremul_AlphaType),a,a.strides[0])
 return a,s,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7))

def actor(v,x,y,z):
 a,s,brush=panel()
 c=s.getCanvas()
 c.clear(0)
 q=Paper(c,v.t)
 q.art('lunar',0,0,1153,0,0)
 # Blue rim on the back strands, warm moonlight on the leading edge.
 with v.at(x,y,z):
  mask=a[...,3].copy()
  # The thin back-lit whiskers already catch enough light on their own.
  # Preserve them as separate hairlines clear of the pale key line.
  trim=S(v.t-ZERO,.95,1.29)
  if trim>.001:
   cone=mask[375:489,195:459]
   opened=cv2.morphologyEx(cone,cv2.MORPH_OPEN,brush)
   cv2.addWeighted(cone,1.-trim,opened,trim,0,dst=cone)
  m=cv2.dilate(mask,brush)
  m=cv2.GaussianBlur(m,(3,3),.43)
  cut=sk.Image.frombytes(m.tobytes(),(1364,1153),sk.ColorType.kAlpha_8_ColorType,sk.AlphaType.kPremul_AlphaType)
  v.c.drawImage(cut,.9,1.,sampler('best'),pm(SB))
  v.c.drawImage(cut,-1.6,-1.62,sampler('best'),pm(L))
  v.c.drawImage(s.makeImageSnapshot(),0,0,sampler('best'))

def lastboat(v,u,mx,h=610):
 # Harbor lights in front of two flat headlands.
 with v.at(0,h):
  v.curve([(-227,-165),(-32,-139),(122,-95),(241,-37,263,-48,322,-47),(443,-45,532,-16,771,-1),
    (802,27),(-227,26),()],MN)
  v.curve([(1122,2),(1320,3,1525,-54,1621,-63),(1763,-114),(1852,-71),(1958,-96),(1958,26),(1210,22),()],MN)
 lagoon(v,u,h,mx,margin=240)
 for j in range(15):
  v.dot(10+43*j,h-1.7,3.4,P if j%4 else C,.51+.37*sin(u*2.66+j))
 with v.at(519-63*u,h+135+5*sin(2.5*u),-.788,0,.788):
  ferry(v,SimpleNamespace(ferry=(0.,0.),u=u))

def words(v,u,a=1.):
 v.sing('moon',397,244,99,C,'m600',1.24,0,4,how='rise',a=a)
 v.sing('moon',279,425,107,C,'m600',1,4,5,how='bloom',a=a)
 v.sing('moon',565,424,197,P,'m900',1.08,5,7,how='rise',a=a)
 # The star crosses the ring on the syllable 亮.

import starwell
# Magnification at the nearest distance is given by the jar. Its scale is
# allowed to accelerate and ease; compute one track length for all planes.
def carry(q,plane):
 travel=(1.-q.scale0/q.z)/plane
 g=1./(1.-travel)
 f=1.-q.scale0/q.z
 return (960.-(960.-q.x0-121.*travel)*g+207.*f,
         540.+(381.-142.*travel)*g-159.*f,g)
@contextlib.contextmanager
def focus(v,r):
 if r<=.175:
  yield
  return
 paint=sk.Paint()
 paint.setImageFilter(sk.ImageFilters.Blur(r,r,sk.TileMode.kClamp))
 v.c.saveLayer(None,paint)
 try:yield
 finally:v.end()
def rail(v,x,pan,f):
 v.box(-250,-6,2420,23,SB)
 v.line(-150,-6,2240,-6,L,3)
 v.box(-150,17,2420,414,N)
 v.line(-150,18,2111,18,D,3)
 for j in range(7):
  xx=65+354*j-119*pan
  v.line(xx,19,xx,203,D,4)
  v.dot(xx+19,39,3.7,SB)
 v.oval(x,2.,237.,15.,N,.72*(1-f))
def lookout(v,u,pan):
 z=.718+.045*pan
 actor(v,941-64*pan,1096.-z*1153.-5*sin(u*2.61),z)
def quay(v,q):
 u=q.u;f=q.p
 x=q.x0
 pan=ease(u/3.213)
 v.all(D)
 # The visitor and the glass stay on the focus plane. Open the
 # aperture only after the star has crossed the rim.
 with focus(v,10.3*S(f,.011,.73)):
  with v.at(*carry(q,19.)):
   v.c.translate(-x,-921.)
   stars(v,u,107,412,avoid=((110,160,812,549),(1054,180,1809,608)))
   mx,my,mr=starwell.moonplace(u)
   nimbus(v,mx,my,mr)
   lastboat(v,u,mx,611.-6.5*pan)
  with v.at(*carry(q,1.)):
   v.c.translate(-x,0)
   rail(v,x,pan,f)
  with v.at(*carry(q,1.91)):
   v.c.translate(-x,-921.)
   lookout(v,u,pan)
 with v.at(-38*f,-16*f):
  words(v,u)
 if f>0:v.all(D,S(f,.031,.935))
def sky(v,q):
 v.all(D)
 u=q.delta
 stars(v,u,68,5,avoid=((59,232,549,868),(1390,140,1875,860)))
def watch(v):
 q=starwell.Exposure(v.t)
 f=q.p
 if f<1.:quay(v,q)
 if f>0:
  if f==1:sky(v,q)
  else:
   v.c.saveLayerAlpha(None,round(S(f,.43,1.)*255))
   sky(v,q)
   v.end()
 starwell.beaker(v,q)
 if v.t>131.167:
  v.sing('mood',342,518,166,C,'m900',1.18,0,2,True,how='bloom')
  v.sing('mood',1474,392,105,C,'m600',1.26,2,4,how='rise')
  v.sing('mood',1536,613,192,[C,P],'m900',1.04,4,how='pop',lead=.213)
