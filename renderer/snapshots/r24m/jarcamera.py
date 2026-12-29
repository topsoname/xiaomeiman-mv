"""The little visitor and its reflection. Register the jar to the rail first,
then allow distance to determine how quickly the other planes separate."""
from paper import *
from sunlace import fade
from acting_curves import Curve as K
import harbor as quay
import starwell as s

# First the gentle bend downwards, then the water answers.
rollin=K(130.184,0.,130.543,.046,130.776,.141,130.91,.246,
           131.237,.73,131.471,.946,131.692,1.)
late=K(130.792,.0,130.967,.116,131.172,.514,131.411,.915,131.644,1.)
early=K(130.183,.0,130.468,.121,130.76,.364,130.99,.71,131.276,.954,131.53,1.)
def camera(t,i):
 q=s.Exposure(t,(None,early,late,rollin)[i])
 return q
def dock(q,i,r):
 if i==0:return quay.carry(q,r)
 travel=(1.-q.scale0/q.z)/r
 g=1./(1.-travel)
 dx=q.x-q.x0
 dy=q.y+324.*q.z-921.
 return (q.x0+dx*(.31+.69/r),921.+dy*(.32+.68/r),g)
def dock_error(q,i):
 x,y,z=dock(q,i,1.)
 return hypot(x-q.x,y-(q.y+q.z*324))
def letters(v,left=1.,right=1.):
 v.sing('mood',342,518,166,C,'m900',1.18,0,2,True,how='bloom',a=left)
 v.sing('mood',1474,392,105,C,'m600',1.26,2,4,how='rise',a=right)
 v.sing('mood',1536,613,192,[C,P],'m900',1.04,4,how='pop',lead=.213,a=right)
@lru_cache(maxsize=3)
def stage(w):
 return setup(w)
@contextlib.contextmanager
def lens(v,r):
 # The rail and jar stay in the focal plane. Supersample both other
 # planes only to the bandwidth that survives the optical blur.
 if r<=.175:
  yield v
  return
 top=round(v.k*1920.)
 w=min(top,next(k for k in (960,1280,1920,2560,3072,3840,7680,15360,49152) if k>=min(top,5240./r)))
 layer,sf,c=stage(w)
 c.clear(0)
 with Paper(c,v.t,w/1920.).at()as q:
  yield q
 from cv2 import GaussianBlur,BORDER_REPLICATE
 sigma=max(.18,(max(.0,(r*w/1920.)**2-.113))**.5)
 blurred=GaussianBlur(layer,(0,0),sigma,borderType=BORDER_REPLICATE)
 if w!=top:
  from cv2 import resize,INTER_CUBIC
  blurred=resize(blurred,(top,round(9.*top/16.)),interpolation=INTER_CUBIC)
 image=sk.Image.fromarray(blurred,sk.ColorType.kRGBA_8888_ColorType,sk.AlphaType.kPremul_AlphaType,copy=False)
 v.c.drawImageRect(image,rect4(0.,0.,1920.,1080.),sk.SamplingOptions())
@lru_cache(maxsize=2)
def studio(width):
 return setup(width)
@contextlib.contextmanager
def dockside(v,a):
 # A single opaque exposure. All three levels are precomposed onto the
 # same blue paper, then the light dims before the stars take over.
 if a>=.9997:
  yield v
  return
 width=round(1920.*v.k)
 data,s,c=studio(width)
 c.clear(D)
 with Paper(c,v.t,v.k).at()as q:
  yield q
 # Scale towards blue in a premultiplied image with alpha held at 255.
 from cv2 import LUT
 x=np.array([(D>>16)&255,(D>>8)&255,D&255,255],np.float32)
 table=(np.arange(256,dtype=np.float32)[:,None,None]*a+x*(1.-a)+.5).astype('uint8')
 LUT(data,table,dst=data)
 image=sk.Image.fromarray(data,sk.ColorType.kRGBA_8888_ColorType,sk.AlphaType.kOpaque_AlphaType,copy=False)
 v.c.drawImageRect(image,rect4(.0,.0,1920.,1080.),sk.SamplingOptions())
def boat(v,q,i):
 t=q.t;u=q.u;f=q.p;pan=ease(u/3.213)
 x=q.x0
 v.all(D)
 alpha=1.-S(t,130.562,131.339)
 if alpha>.0006:
  with dockside(v,alpha)as field:
   blur=8.4*S(t,130.648,131.143)
   with lens(field,blur)as far:
    with far.at(*dock(q,i,19.)):
     far.c.translate(-x,-921.)
     quay.stars(far,u,107,412,avoid=((110,160,812,549),(1054,180,1809,608)))
     mx,my,mr=s.moonplace(u)
     quay.nimbus(far,mx,my,mr)
     quay.lastboat(far,u,mx,611.-6.5*pan)
   with field.at(*dock(q,i,1.)):
    field.c.translate(-x,0.)
    quay.rail(field,x,pan,f)
   with lens(field,.78*blur)as middle:
    with middle.at(*dock(q,i,2.38)):
     middle.c.translate(-x,-921.)
     quay.lookout(middle,u,pan)
 words=1.-S(t,130.639,131.061)
 if words>.0006:
  with v.at(-21*f,-6*f):quay.words(v,u,words)
 ambient=S(t,130.778,131.357)
 if ambient>.0006:
  quay.stars(v,q.delta,68,5,bright=ambient,avoid=((59,232,549,868),(1390,140,1875,860)))
def show(v,i):
 if i==0:return quay.watch(v)
 q=camera(v.t,i)
 boat(v,q,i)
 s.beaker(v,q)
 if v.t>131.167:letters(v)
def rings(v,q):
 t=q.t-s.CATCH
 m=q.m
 with v.at():
  v.clipshape(polygon(m.silhouette(s.INNER+3.)))
  # Each half of the ring rolls across the free surface a little
  # later. Warm reflection on the far side, cool catch in front.
  for lag,hue in ((.0,C),(.094,0xffe3f2ff)):
   u=res(t,lag,.341+lag)
   if not .0<u<1.:continue
   radius=20.+172.*(1.-(1.-u)**1.43)
   a=S(u,.0,.183)*(1.-S(u,.46,1.))
   for low,high,boost in ((.07,1.8,1.),(2.04,3.06,.79),(3.37,5.77,.74)):
    ph=np.linspace(low,high,36)
    wave=m.cam(radius*np.cos(ph),m.h+2.23*q.glow+np.sin(ph*3.+u*2.3)*1.7,radius*np.sin(ph))
    v.poly(wave,hue,4.9-.7*u,a*boost)
  a=q.glow
  # Continue the outline of the arriving light for the splash.
  if t>=0.:
   f=S(t,.0,.117)
   r=36.*(1.-f)+56.*a
   angle=-17.+(s.CATCH-s.START)*51.+31.*S(t,.0,.291)
   y=lerp(s.Jar(.0,s.FRACTION).h,m.h,f) if f<1. else m.h
   v.star(.0,y,r,P,1.,angle,1.07)
   v.star(.0,y,(.49+.084*f)*r,C,1.,angle,1.07)
  for sign,lag,peak,drift,size in ((-1,.0,82.,87.,16.4),(1,.029,106.,65.,19.7),(-1,.064,45.,130.,7.4)):
   f=res(t,lag,lag+.294+.037*(sign>0))
   if not .0<f<1.:continue
   start=sign*20.
   x=start+sign*drift*f
   y=m.h-peak*(4.*f*(1.-f))
   strength=sin(pi*f)**.7
   if size>8.:
    v.star(x,y,size*strength,P,1.,-34.+sign*56.*f)
   else:
    v.dot(x,y,size*strength,C)
