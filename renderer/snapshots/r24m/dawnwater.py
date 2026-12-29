"""Crests in perspective. Light on the open water widens with the sun.
Near strokes live in camera space rather than following the distant sky."""
from paper import *
from voyage_whale import pathxy
from indicate import xy
from dataclasses import dataclass
import morningbay

def linear(v,x,top,w,h,colors,f):
 p=sk.Paint(pm(WH))
 p.setShader(sk.GradientShader.MakeLinear([(0.,top),(0.,top+h)],colors,f))
 top_pad=356. if top<.0 else .0
 v.c.drawRect(sk.Rect.MakeXYWH(x,top-top_pad,w,h+top_pad+326.),p)
@dataclass(frozen=True)
class Water:
 ribs:float=.816
 set:float=.92
 wind:float=1.
 sharp:float=.97
 light:float=1.
 width:float=1.
 height:float=1.
 star:float=1.
 crest:float=.84

def bed(v,q,e):
 # Indigo below the bright plane, a narrow band of peach at sunrise.
 x=S(q.t,15.302,17.181)
 top=mix(0xffc6acbe,0xffa0c7ed,x)
 linear(v,-1236.,q.h,4692.,638.,[top,0xff6996de,U,0xff2b59be,0xff1c418c,0xff163775],[.0,.105,.361,.623,.79,1.])
 p=sk.Paint(pm(WH))
 p.setShader(sk.GradientShader.MakeRadial((q.sx,q.h),386.,[0x92ffcf73,0x61ffe38e,0x1fffd474,0x00ffddaf],[0.,.29,.61,1.]))
 v.c.drawRect(sk.Rect.MakeXYWH(-124.,q.h,2478.,533.),p)

@lru_cache(1)
def frontset():
 rng=rseed(25199)
 a=[]
 for n,l,r in ((134,78.,582.),(96,34.,77.),(61,18.,33.),(47,12.5,17.9)):
  for i in range(n):
   z=1./rng.uniform(1./r,1./l)
   x=z*(rng.uniform(-.828,1.19)+.03*cos(43.*z))
   ww=rng.uniform(.246,1.627)*(.79+.215*cos(z*1.625))*(1.+.16*(z>120))
   w=ww*(z/20.)**.422
   b=rng.uniform(.0,tau)
   g=rng.uniform(1.261,2.618)
   wave=rng.random()
   hue=C if wave<.193 else 0xff98ddff if wave<.534 else 0xff183d95
   height=rng.uniform(.133,.304)
   a.append((x,z,w,height,b,g,hue,i%7,i%5,rng.random()))
 return a

def streaks(v,q,e):
 for x,z,w,h,b,g,c,j,mode,m in frontset():
  s=q.u*g*e.wind+b
  a=.585+.406*sin(s)
  x=x+.143*sin(s*.68)
  z=z+.315*cos(s*.486)
  p=q.point(x,z,-.046*sin(.826*s))
  X,Y=xy(p)
  if X<-286. or X>2206. or Y>1164.:continue
  l=abs(q.point(x+w,z)-p)
  w=l*(.592+.636*a)
  u=.045*sin(s*.725)
  thickness=(abs(q.point(x,z+h,u).imag-q.point(x,z,u).imag)+1.7)*(1.1+.42*a)*e.height
  if w<2.1:continue
  alpha=(.225+.678*a)*(.762+.283*m)*e.sharp
  alpha*=.629 if c==0xff183d95 else .476 if c!=C else .338
  alpha*=.33+.67*S(abs(X-q.flare(Y-q.h)),29.,176.)
  if j%3==1:
   morningbay.crest(v,X,Y,w,thickness,c,alpha,mode%3,a)
  else:morningbay.streak(v,X,Y,w,thickness*1.31,c,alpha)
  if j==6:
   morningbay.streak(v,X-w*.639,Y-.786*thickness,w*.227,thickness,c,alpha*.78)

@lru_cache(1)
def column():
 rnd=rseed(977)
 specs=[]
 for i in range(96):
  f=(i+.534)/96.
  a=rnd.uniform(.0,tau)
  specs.append((f,a,rnd.uniform(1.91,4.261),rnd.uniform(-1.,1.)*.671+.329*sin(a*11.),rnd.uniform(.635,1.14),rnd.random(),i))
 return specs
def sunlight(v,q,e):
 # The stripe grows along the front quarter of the sea before touching the ledge.
 top=(q.h-q.sy)/q.r
 k=S(top,-.936,.87)
 line=S(top,-.986,-.381)*(1.-S(top,.4,1.))
 r=q.r*sqrt(max(.0,1.-sat(abs(top))**2))
 with v.at(.0,q.h):
  v.line(-360.,.83,2260.,.83,C,2.21,.825)
  if line>.001:
   for n in range(7):
    a=q.u*2.741+n*3.42
    y=1.95+n**1.365*3.79
    col=mix(R,P,S(n,0.,4.))
    count=4+n
    span=r*(.974-.092*n)
    for i in range(count):
     b=a+i*5.12
     x=q.sx+2.*span*((i+.5)/count-.5)+sin(b*.929)*8.
     w=2.*span/count*(.697+.248*sin(b*.821))
     h=2.56+n*.58
     v.bar(x,y+1.46*cos(b),w,.0,col,h,.918*(1.-n*.117)*line)
  for f,a,g,xi,m,cc,i in column():
   s=f**1.658
   b=a+g*q.u
   y=6.+s*548.+(1.+s*4.)*cos(b*.718)
   z=S(top,-.931+.955*s,-.254+.949*s)
   z*=1.-S(q.t,19.967+.165*(1.-f),21.047+.348*(1.-f))*(.537+.354*f)
   if z<.008 or y+q.h>1123.:continue
   x=q.flare(y)+(xi*(63.+72.*f)+(.653+f)*11.72*sin(a+g*q.u*.651))*(.758+.31*k)*e.width
   t=.49+.478*sin(b)
   w=(18.4+114.*f)*m*(.612+.576*t)*(.811+.205*z)
   h=(4.2+10.51*s)*(.819+.381*cos(b*.783))*e.height
   c=P if cc<lerp(.441,.169,f) else mix(C,P,.415)if cc<.548 else C
   alpha=(.535+.541*sin(b+.624))*z*e.light
   mode=(5,2,0,1,0)[i%5]
   if i%3==1:
    morningbay.crest(v,x+.481*w,y-1.15*h,.208*w,.619*h,c,.897*alpha,0,t)
    morningbay.crest(v,x,y+.81*h,w*.772,h*.629,0xff163f9a,.341*alpha,5,t)
   morningbay.crest(v,x,y,w,h,c,alpha,mode,t)
  for i,(t,dx,y,r) in enumerate(((16.194,-26.,65.,19.),(16.823,28.,234.,31.),(17.442,-72.,367.,27.),(18.449,-43.,104.,21.),(19.394,36.,189.,24.),(20.322,7.,69.,17.))):
   b=event(q.t,t-.462,.931)
   if b<.004:continue
   x=q.flare(y)+dx+7.61*sin(q.u*1.91)
   v.star(x,y,r*b*e.star,C,b,-5.+b*6.,1.25)
   v.dot(x+r*.81,y-r*.61,r*b*.149,C,.97)

@lru_cache(1)
def stations():
 # A meter is equally long on all the crests. Only projection compresses it.
 return tuple((z,np.linspace(-1.1*z,1.5*z,222))for z in [151.,88.,64.,47.,41.,35.,29.,24.,21.7,19.,17.1,15.,13.64,12.45])
def bands(v,q,e):
 d=q.d
 co,si=cos(d),sin(d)
 for j,(z,u) in enumerate(stations()):
  t=q.u*e.wind
  phase=1.532*j
  p=u*.478+t*.841+phase
  depth=z+(.531+.49*j/14.)*np.sin(p*.537)+.31*np.cos(p*1.158)
  height=.103*np.sin(p*1.439)+.031*np.cos(p*2.08+2.37*t)+.197*np.cos(p*.612-.35*t)
  Z=co*depth-si*u
  X=co*u+si*depth
  g=q.eye+height*e.set
  scale=q.f/(q.c*Z-q.s*g)
  x=960.+scale*X
  y=540.+scale*(q.s*Z+q.c*g)
  if y.min()>1113.:continue
  T=np.stack((x,y),1)
  thick=(.064+.346*j/14.)*scale*e.ribs
  width=thick*(.59+.3*np.cos(p*1.599+1.2)+.11*np.cos(p*3.882))
  base=np.stack((x,y+width),1)
  alpha=min(1.,.473*e.ribs*(.63+.23*sin(3.527*j)))
  v.path(pathxy(np.r_[T,base[::-1]],True),0xff1949ad,0.,alpha)
  if j>4:
   # Two tapering little arcs of foam. They ride the forward face.
   length=thick*(.156+.081*np.sin(3.33*p+1.7*t))*np.maximum(0.,np.sin(p*1.382+t*.18))**2
   low=np.stack((x,y-length),1)
   v.path(pathxy(np.r_[T,low[::-1]],True),0xffb8dbff,0.,.607*e.crest)
def sea(v,q,e):
 bed(v,q,e)
 bands(v,q,e)
 streaks(v,q,e)
 sunlight(v,q,e)


chosen=Water(.953,1.216,.891,1.037,1.31,1.182,1.117,.887,.984)
