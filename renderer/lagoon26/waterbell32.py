"""The water returned by three stars. The deformation is the radial
divergence of a compact displacement, with no permanent volume offset.
Coordinates on the free plane are X and Z; +Z is the near side of the jar."""
from oysters32 import *
import riverglass32 as sparks
from dataclasses import dataclass
@dataclass(frozen=True)
class Bell:
 rise:float=18.
 lens:float=.50
 projected:float=.85
 out:float=1.
 neck:float=.186
 arc:float=.83
 inner:float=.39
 depth:float=1.
 foam:float=.311
 crest:float=3.14
 scale:float=1.
 reach:float=1.
 def mod(self,**kw):return replace(self,**kw)
b=Bell()
B=[b.mod(rise=.0,out=0.,arc=.0,inner=.0,foam=.0),
 b,b.mod(rise=29.,out=.761,inner=.687,lens=.774,arc=1.,foam=.5),
 b.mod(rise=24.,projected=.778,out=1.31,foam=.63,lens=.613,inner=.576,scale=1.26),
 b.mod(rise=30.,lens=.174,neck=.217,arc=.63,inner=.936,foam=.721),
 b.mod(rise=11.,lens=.63,arc=.947,inner=.165,crest=4.,out=.87,depth=1.5,foam=.0),
 b.mod(rise=23.,lens=.387,arc=.812,inner=.178,crest=3.3,scale=1.13,out=.95,depth=1.,foam=.563),
 b.mod(rise=32.,lens=.448,arc=.987,inner=.731,crest=4.1,scale=1.04,reach=.811,out=.864,foam=.483)]
p=motion[6].move(span=(.383,.451,.382),wind=(2.,2.,23.),pressure=(11.,12.,10.),flare=.24,bloom=.192,echo=.28)
experiments=[(p,k) for k in B]
@lru_cache(None)
def site(j,p):
 t=on_water(j,p)
 x,y=arc(t,j,p)
 m=jarcamera.camera(t,3).m
 return float(local(m,t,x)[0])
def peak(t,a,b,c):
 return S(t,a,b)*(1.-S(t,b,c))
class Pulse:
 def __init__(self,m,t,j,p,b):
  self.b=b;self.m=m;self.t=t;self.h=on_water(j,p);self.age=u=t-self.h
  self.strength=ell=(1.,.906,1.04)[j-3]
  self.cx=site(j,p)+(2.,-6.,3.)[j-3]*S(u,.0,.194)
  self.s,self.c=sin(m.delta),cos(m.delta)
  self.L=lift=peak(u,-.073,.031,b.neck*.636)
  self.snap=hop=peak(u,.059,.139,.251)
  self.bend=(lift-.26*hop)*ell
  self.sw=b.scale*(29.4-12.9*S(u,-.014,.069)+5.12*hop)
  self.wet=(14.+86.*(1.-(1.-sat((u+.022)/.29))**1.376))*b.reach
  self.envelope=S(u,-.028,.062)*(1.-S(u,.096,.294))*ell
  self.width=11.9*b.scale+4.31*S(u,.012,.221)
  self.speed=S(u,-.018,.22)
 def pressure(self,r):
  # Height field dz = (-1/r)*d[r^2*exp(-r^2/2w^2)]/dr divided by two.
  a=.5*(r/self.sw)**2
  body=-self.b.rise*self.bend*(1.-a)*np.exp(-a)
  # Annular return packet. The factor cancels the area at r=0.
  R=self.wet;w=self.width
  wave=2.67*self.b.out*self.envelope*(2.*w-r*(r-R)/w)*np.exp(-.5*((r-R)/w)**2)/R
  return body+wave
 def surface(self,x,z):
  m=self.m
  x=np.asarray(x);z=np.asarray(z)
  X=x+self.cx
  Y=m.h+foam(self.t,X)+self.pressure(np.hypot(x,z))
  return m.cam(X*self.c+Y*self.s,-X*self.s+Y*self.c,z)
 def ring(self,r,a,z):
  angle=np.linspace(a,z,43)
  return self.surface(r*np.cos(angle),r*np.sin(angle)*self.b.depth)
 def paint(self,v):
  b=self.b;m=self.m;l=self.L;e=self.envelope
  band=self.envelope-.0
  x,y=self.surface(.0,.0)
  if l>.0001 and b.lens:
   pool(v,x,y,53.,28.,0xffffc25f,b.lens*l*.726)
   pool(v,x,y,27.,13.,C,b.lens*l*.961)
  col=0xfffcfff8
  if b.foam and l>.001:
   # Seen from low down, the rear shoulder is visible on either
   # side of the peak even while the star obscures the centre.
   xs=np.linspace(-1.722*self.sw,1.722*self.sw,59)
   arc=self.surface(xs,.0)
   left=self.surface(xs,-xs*.065+3.25*self.sw*l)
   v.poly(np.vstack((arc,left[::-1])),WH,0,b.foam*l*.55,True)
   v.poly(arc,C,3.7,b.foam*l)
  if b.inner and self.snap>0:
   v.poly(self.ring(1.513*self.sw,-2.87,-.27),0xff88b7ee,4.52,b.inner*self.snap*.641)
   v.poly(self.ring(1.216*self.sw,.318,2.916),C,3.3,b.inner*self.snap*.89)
  if b.arc and e>.00001:
   k=self.speed
   w=b.crest*(1.061-.311*k)
   r=self.wet+.431*self.width
   v.poly(self.ring(r,.137+.274*k,1.375+.231*k),col,w,b.arc*e)
   v.poly(self.ring(r,1.838+.234*k,3.068-.121*k),C,w*.9,.84*b.arc*e)
   v.poly(self.ring(r,3.366,4.541-.518*k),C,w*.853,.66*b.arc*e)
   v.poly(self.ring(r,4.98+.215*k,6.038),0xffffe399,w*.911,.786*b.arc*e)
def apply(v,m,style):
 p,b=style
 if not 131.469<v.t<132.75:return
 with v.at():
  v.clipshape(polygon(m.silhouette(jar.INNER+3.)))
  for j in [3,4,5]:
   t=v.t-on_water(j,p)
   if -.074<t<.30:
    Pulse(m,v.t,j,p,b).paint(v)
selected=[None]
def use(style):
 selected[0]=style
 sparks.select(style[0] if style else None)
def controller(style):
 sparks.start(None)
 original=jar.fluid
 @wraps(original)
 def fluid(v,m,t,impact=.0,night=False):
  section=original(v,m,t,impact,night)
  if selected[0] is not None and night:apply(v,m,selected[0])
  return section
 jar.fluid=fluid
 use(style)
def install():controller(experiments[3])
