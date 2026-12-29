"""The lit windows, cliff and tower beneath the rotating beacon.
All coordinates are in beacon space. Sample the reflecting facets before
lens glitter, moonlight or spray so the light can pass over the stripe.
"""
from dataclasses import dataclass
from functools import lru_cache,wraps
import cv2
import ns_harbor as h
from cape28 import Lantern
from paper import *
from relay import pool,wavelet

@dataclass(frozen=True)
class Cove:
 ink:float
 band:float
 pools:float
 gust:float
 length:float
 thickness:float
 level:float
 age:float

SET=Cove(.633,.37,.769,.82,.952,.68,.67,.112)
X0=-148.;XS=964.;YS=214.
@lru_cache(2)
def facets():
 # Broad strokes and narrow glints take different sampling intervals.
 x=(np.arange(482,dtype=np.float32)[None,:]+.5)*2.+X0
 y=(np.arange(428,dtype=np.float32)[:,None]+.5)*.5
 base=10.9*(np.sqrt(89.+y)-9.433)
 return x,y,base
def ramp(a,b,x):
 u=np.clip((x-a)*(1./(b-a)),0.,1.)
 return u*u*(3.-2.*u)
def interp(a,b,u):return a+(b-a)*u
@lru_cache(6)
def light(s,u,wind,stretch,fade,z,k):
 ink,band,glow,bandfill=s
 x,y,dy=facets()
 a=dy-x*.011+np.sin(x*.054-u*.668)*.46+u*1.673
 b=1.76*dy+x*.026-.812*np.sin(x*.04+dy*.14+u*1.12)-u*2.268
 c=.574*dy+x*.018+np.sin(x*.012+b*.322-u*1.82)+u*.591
 r=.473*np.sin(a)+.314*np.sin(b)+.434*np.cos(c)+.183*np.cos(c+b)
 t=.48*np.sin(a*1.32+.06*x)+.31*np.cos(b)-.42*np.sin(c*1.47-u*2.07)
 f=1.-np.exp(-.106*y)
 cx=x+t*(5.4+.129*y)*wind*f
 cy=(y+f*wind*(16.+.274*y)*r)/stretch
 coast=interp(27.,38.,ramp(-113.,-18.,cx))
 coast=interp(coast,18.,ramp(0.,111.,cx))
 coast=interp(coast,32.,ramp(130.,364.,cx))
 coast=interp(coast,103.,ramp(360.,622.,cx))
 roof=1.-ramp(-3.,2.,cy-coast)
 for u0,ht,breadth in [(89.,24.,29.),(121.,33.,31.),(148.,25.,21.)]:
  edge=np.abs(cx-u0)-breadth*.5
  rise=cy-18.-ht+np.minimum(.68*edge,0.)
  roof=np.maximum(roof,1.-ramp(-2.,2.,np.maximum(edge,rise)))
 cliff=ramp(-120.,-112.,cx-1.76*np.clip(cy,0.,25.))
 spread=ramp(-1.12,1.16,r+t*.447)
 shade=(1.-ramp(44.,119.,y))*(1.-.59*ramp(162.,403.,x))
 shadow=shade*ink*cliff*roof*(1.-.432*ramp(0.,67.,y))*(1.-spread*.546*f)
 height=(cy-z)/k
 width=32.-11.*ramp(6.,156.,height)
 mass=1.-ramp(-5.,5.,np.abs(cx)-width)
 marks=ramp(21.,29.,height)*(1.-ramp(135.,175.,height))
 stripe=ramp(51.,68.,height)*(1.-ramp(89.,106.,height))
 white=band*mass*(1.-.443*ramp(85.,160.,y))*marks*interp(bandfill,1.,spread)*(1.-.63*ramp(14.,183.,y))
 roll=1.-ramp(139.,206.,y)
 hit=0.
 for pos,sill,key in ((87.,31.5,.86),(118.,40.5,1.),(144.,32.,.79)):
  hit+=key*np.exp(-((cx-pos)**2/(57.+y*.92)+(cy-sill)**2/(182.+.225*y)))
 lamp=glow*np.minimum(hit,1.)*(1.-ramp(60.,100.,y))*ramp(0.,7.,y)*(.20+.822*ramp(-.75,.6,r-t*.2))
 out=np.empty(cx.shape+(4,),np.float32)
 shadow*=roll*(1.-white)*(1.-lamp)
 white*=roll*(1.-lamp)
 for i,(deep,blue,china,red,amber,warm)in enumerate([
   (.052,.120,.718,.967,1.,1.),(.102,.208,.785,.348,.79,.927),(.228,.419,.921,.273,.39,.77)]):
  out[:,:,i]=shadow*interp(deep,blue,spread*.61)+white*interp(china,red,stripe)+lamp*interp(amber,warm,spread*.7)
 out[:,:,3]=shadow+white+lamp
 image=cv2.sepFilter2D(out,-1,np.float32([1.]),np.float32([.271,.458,.271]),borderType=cv2.BORDER_REPLICATE)
 bitmap=np.uint8(image*(255.*fade)+.5)
 return sk.Image.fromarray(bitmap,colorType=sk.ColorType.kRGBA_8888_ColorType,alphaType=sk.AlphaType.kPremul_AlphaType,copy=True)
def shade(v,q,l,m,a):
 if not a:return
 # Camera pose of the reflected plane measured beneath the tower.
 k=1.15*q.scale
 p=218./1.15
 z=l.p(0.,0.,0.)[1]-p
 step=l.p(0.,0.,2.*z-1.)[1]-l.p(0.,0.,2.*z)[1]
 t=q.u
 x=q.lamp.real
 with v.at(x,.0,k):
  settings=(m.ink,m.band*(1.-m.age*l.flash),m.level*m.pools,m.thickness)
  img=light(settings,t,m.gust,m.length,a,float(-z),float(step))
  v.c.drawImageRect(img,rect4(X0,0.,XS,YS),sampler("linear"))
  for i,(xx,dy)in enumerate(((85.,32.),(117.,41.),(144.,33.))):
   f=3.2131*i
   pool(v,xx,dy,18.,46.,0xffffb85a,a*.118*m.pools)
   for j in range(10):
    s=(j+.5)/10.
    phase=j*9.726+i*14.741+t*(2.62+.61*cos(i+j))
    spark=.53+.465*sin(phase)
    xb=xx+sin(f+.222*j)*4.17+(3.39+4.87*s)*sin(5.35*j+f+.8131*phase)
    yb=7.+s**1.127*(dy+38.+8.*sin(2.746*f))+3.29*sin(.69*phase+f)
    w=3.91+spark*(4.39+4.97*s)
    hot=1.-abs((yb-dy)/65.)
    col=0xffffd884 if (i+j)%3 else 0xfffff3d5
    wavelet(v,xb,yb,w,2.5+1.62*s,col,(1.-m.level)*m.pools*a*(.078+.734*spark)*hot)
def install():
 import lunawater35 as bay
 old=h.wall
 if getattr(old,"_ebb317",False):return
 @wraps(old)
 def wall(v,x,y,w,b,*rest,**kw):
  old(v,x,y,w,b,*rest,**kw)
  if (x,y,w,b)!=(-38.,0.,1980.,337.):return
  t=v.t
  a=S(60.*t,8058.5,8070.5)*(1.-S(60.*t,8442.,8469.))
  if a:shade(v,h.Tide(t),Lantern("moon",t),SET,a)
 wall._ebb317=True
 h.wall=bay.wall=wall
