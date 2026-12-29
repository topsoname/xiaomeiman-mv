"""A slow crest. The glass stays completely still relative to the existing
photography. When a point crosses the pale cap, briefly print it in amber."""
import waterbell32 as wave
from waterbell32 import *
import riverglass32 as actors
@dataclass(frozen=True)
class Prism(Bell):
 pause:float=.021
 amber:float=.566
 core:float=.1
 glint:float=.00
 wet:float=.0
mid=Prism(rise=25.76,lens=.422,arc=.902,inner=.453,crest=3.92,scale=1.055,reach=.89,out=.784,foam=.717)
stem=p.move(span=(.38,.459,.409),wind=(1.,.8,17.),pressure=(12.,10.,-5.9),corn=.415,bloom=.225,flare=.266)
tests=[(p,Prism(rise=.0,out=.0,lens=.0,arc=.0,inner=.0,foam=.0,amber=.0,core=.0)),
 (stem,mid),
 (stem.move(bloom=.352,flare=.11),mid.mod(pause=.036,rise=31.,foam=.791,core=.25,amber=.947)),
 (stem.move(bloom=.24,span=(.372,.437,.411),pressure=(11.,10.,-8.),wind=(-2.1,5.3,18.56),flare=.089),mid.mod(pause=.017,amber=.636,core=.0,lens=.214,scale=1.13,rise=27.54,wet=.409)),
 (stem.move(bloom=.37,flare=.2),mid.mod(pause=.021,amber=.87,core=.33,lens=.377,glint=.2,rise=24.66,inner=.18,wet=.453,scale=.98,arc=.735)),
 (stem.move(bloom=.112,corn=.203,flare=.149),mid.mod(pause=.022,rise=22.,foam=.461,arc=.531,lens=.336,inner=.112,amber=.68,wet=.61)),
 (p.move(bloom=.447,wind=(8.,9.,18.),pressure=(10.,11.,-5.461),flare=.112,span=(.384,.424,.396)),mid.mod(pause=.026,rise=31.,arc=.691,crest=4.53,foam=.807,lens=.421,inner=.127,amber=.745,core=.19,wet=.54)),
 (stem.move(bloom=.333,flare=.15),mid.mod(pause=.032,rise=28.,foam=.698,scale=1.222,lens=.432,inner=.306,amber=.658,wet=.75))]
def peak(t,a,b,c):
 return S(t,a,b)*(1.-S(t,b,c))
class Pulse:
 def __init__(self,m,t,j,p,b):
  self.b=b;self.m=m;self.t=t;self.h=on_water(j,p);self.age=u=t-self.h
  self.strength=ell=(1.,.906,1.04)[j-3]
  self.cx=site(j,p)+(1.,-10.,5.)[j-3]*S(u,-.003,.055)
  self.s,self.c=sin(m.delta),cos(m.delta)
  self.L=lift=S(u,-.043,.021)*(1.-S(u,.021+b.pause,.087+b.pause))
  self.snap=hop=peak(u,.076+b.pause,.131+b.pause,.217+b.pause)
  self.bend=(lift-.189*hop)*ell
  self.sw=b.scale*(27.3-14.8*S(u,-.012,.074)+9.12*hop)
  self.wet=(18.+82.*(1.-(1.-sat((u+.009)/.286))**1.372))*b.reach
  self.envelope=S(u,-.019,.046)*(1.-S(u,.092,.287))*ell
  self.width=9.76*b.scale+4.49*S(u,.012,.221)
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
  band=1.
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
   v.poly(np.vstack((arc,left[::-1])),0xffeaf8ff,0,b.foam*l*.85,True)
   v.poly(arc[:36],C,3.65,b.foam*l)
   v.poly(arc[33:],0xffffe8af,3.33,b.foam*l*.93)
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
def lift(v,m,j,i,p):
 t=v.t
 x,y=arc(t,j,p)
 r,thin,theta,alpha,col,dot,z=form(t,j,p)
 k=glint.rise(v)
 b=wave.selected[0][1]
 start,end,*_=anchors(j,p)
 f=S(t,start,end)
 X,ys,Z=local(m,t,x)
 span=Z*m.sb
 depth=ys-y
 inside=S(t,start,start+.03)*(1.-S(t,end-.024,end))
 active=inside*S(depth,-span-r*.61,-span*.419)*(1.-S(depth,span*.19,span+r*.421))
 squeeze=b.wet*peak(t,on_water(j,p)-.078,on_water(j,p)+.014,end)*inside
 ink=mix(col,0xfffb7837,b.amber*active)
 alpha=lerp(alpha,1.,active)
 with v.at():
  v.clipshape(polygon(m.silhouette(jar.INNER)))
  glint.suspended(v,m,x,y,jar.LAYOUT[i][2],(1.-f)*alpha,i,k)
  if p.flare*z>.00001:pool(v,x,y,r*1.81,r*1.74,glint.WARM,p.flare*z)
  if active*b.glint>.0001:v.star(x,y,r*1.17,C,b.glint*active,theta,thin)
  if squeeze>.0001:
   # Scale the four corners vertically in the gravity frame.
   with v.at(x,y,1.-.065*squeeze,m.lean,1.+.352*squeeze):
    v.star(.0,.0,r,ink,alpha,theta-m.lean,thin)
  else:v.star(x,y,r,ink,alpha,theta,thin)
  v.dot(x,y,dot*(1.+b.core*active),C,alpha)
def install():
 wave.Pulse=Pulse
 actors.lift=lift
 controller(tests[3])
