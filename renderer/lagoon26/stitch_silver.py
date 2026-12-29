"""A real turn of the rim. The subject remains at natural proportions in the 
reflection. The back of the mirror becomes a pair of measuring tapes."""
from paper import *
from sunlace import fade
from indicate import xy,turn
import roundglass as rg
import spool
import vanity
from stitch_stage import mount
START=116.349
END=117.251
def layer(v,origin,d,values,mode=sk.BlendMode.kSrcOver):
 a=values[0][0];b=values[-1][0]
 p=sk.Paint(BlendMode=mode)
 f=sk.GradientShader.MakeLinear([xy(origin+a*d),xy(origin+b*d)],
    [co for _,co in values],[(u-a)/(b-a) for u,_ in values])
 p.setShader(f);v.c.drawPaint(p)
def mask(v,origin,d,s,w,inside=True):
 if not inside:d=-d;s=-s
 layer(v,origin,d,[(s-w,0x00ffffff),(s-w*.55,0x18ffffff),(s,0x80ffffff),(s+w*.55,0xe7ffffff),(s+w,WH)],sk.BlendMode.kDstIn)
def glare(v,origin,d,s,w,amount):
 layer(v,origin,d,[(s+.0+w*j,op(C,a*amount))for j,a in (
      (-1.2,.0),(-.86,.093),(-.667,.242),(-.51,.357),(-.45,.57),(-.06,.87),
      (.294,.853),(.396,.434),(.51,.22),(.889,.09),(1.04,.0))])
from dataclasses import dataclass
import cv2
def smooth_run(x,e=.177):
 u=sat(x)
 if u<e:return .5*(u-e/pi*sin(pi*u/e))/(1.-e)
 if u>1.-e:return 1.-smooth_run(1.-u,e)
 return (u-.5*e)/(1.-e)

@dataclass(frozen=True)
class Reflected:
 t:float
 a:float=116.381
 b:float=117.229
 depth:float=19.8
 focus:float=3937.
 @property
 def q(self):
  p=res(self.t,self.a,self.b)
  return .67*smooth_run(p,.188)+.33*ease(p)
 @property
 def z(self):
  return lerp(vanity.MODEL.ctr,960.+537.j,self.q)
 @property
 def theta(self):return pi*self.q
 @property
 def edge(self):return .0 if self.q<=.0 or self.q>=1. else sin(self.theta)
 @property
 def old(self):return self.q<.5
 @property
 def depthNow(self):
  return self.depth*S(self.q,.0,.22)*(1.-S(self.q,.71,.986))
 @property
 def r(self):return lerp(489.,411.,self.q)
 def mat(self,d,back=False):
  c=cos(self.theta)
  sign=-1. if back else 1.
  return sk.Matrix.MakeAll(c*sign,.0,d*self.edge,.0,1.,.0,-self.edge*sign/self.focus,.0,1.+d*c/self.focus)
 def local(self,z,d):
  x,y=xy(z);c=cos(self.theta)
  return complex(x*c+d*self.edge,y)/(1.+(d*c-x*self.edge)/self.focus)
 def slab(self,v):
  w=self.depthNow
  if w<.18:return
  q=self.q
  # The two rims project to ellipses. The outer contour is the convex hull.
  def side(a,b,color,alpha=1.):
   points=np.asarray([xy(self.local(z*self.r,d))for d in (a,b) for z in UNIT],np.float32)
   path=sk.Path();path.addPoly([tuple(map(float,p))for p in cv2.convexHull(points)[:,0,:]],True)
   v.path(path,color,.0,alpha)
  side(-w,w,N)
  side(-.53*w,.51*w,P)
  side(-.25*w,.245*w,C)
 def mirror(self,v):
  a=vanity.MODEL;t=self.t
  shift=self.depthNow
  with v.at():
   if self.q<.488:
    original=v.c.getTotalMatrix()
    v.c.concat(self.mat(-shift))
    v.dot(.0,.0,self.r,N)
    v.dot(.0,.0,self.r-13.,C)
    v.dot(.0,.0,self.r-37.,L)
    v.disc(.0,.0,self.r-37.)
    # The frame turns in depth. The reflected subject keeps its proportions.
    v.c.setMatrix(original)
    if self.q<.487:
     with fade(v,1.),v.at(-95.*self.edge,0.):
      a.show(v,t-vanity.ZERO,res(t,vanity.ZERO,spool.START))
    v.all(L,.237*S(self.q,.242,.398)+.763*S(self.q,.386,.479))
    glare(v,.0j,turn(16.),lerp(-795.,248.,S(self.q,.0,.496)),211.,.638)
 def reverse(self,v):
  t=self.t;u=t-spool.START
  if self.q<=.512:return
  with v.at():
   original=v.c.getTotalMatrix()
   v.c.concat(self.mat(self.depthNow,True))
   v.dot(.0,.0,self.r,L)
   with v.at():
    v.disc(.0,.0,self.r)
    v.c.setMatrix(original)
    glare(v,.0j,turn(19.),lerp(-274.,665.,S(self.q,.533,.913)),173.,.843*(1.-S(self.q,.664,.872)))
   # Keep both tapes just inside the projecting rim while it is edge-on.
   outer=lerp(464.,371.,S(t,116.579,117.217))+lerp(12.,27.,S(t,116.637,116.981))
   show=S(self.q,.519,.569)
   if show>.0:
    with (fade(v,show) if show<1. else v.at()):
     with v.at(.0,.0,self.r/max(411.,outer+1.45)):
      rg.band(v,t,u,res(t,spool.START,spool.ZERO),0)
  if self.q<=.597:return
  amount=S(self.q,.597,.782)
  with v.at(5.*(1.-amount),7.*(1.-amount),.864+.136*S(self.q,.615,.902),4.1*self.edge):
   v.c.translate(-960.,-537.)
   with fade(v,amount):
    spool.shade(v)
    spool.girl(v)
 def show(self,v):
  with v.at(*xy(self.z),1.,-4.1*self.edge):
   self.slab(v)
   if self.old:self.mirror(v)
   else:self.reverse(v)
UNIT=tuple(complex(cos(tau*i/180),sin(tau*i/180))for i in range(180))

def exposure(t):
 if 116.362<t<116.986:return (9 if 116.736<t<116.869 else 5,.243)

def backing(v,flip):
 t=v.t
 k=flip.q;angle=-4.1*flip.edge
 # The red cloth slips away below the turning rim.
 u=res(t,116.313,117.235)
 x=-153.+2284.*(.62*smooth_run(u,.179)+.38*ease(u))-269.*sin(pi*u)**2
 if x<-112.:v.all(R)
 elif x>2027.:v.all(C)
 else:
  d=turn(180.+angle)
  s=(flip.z.real-x)/cos(radians(angle))
  layer(v,flip.z,d,[(s-117.,R),(s-45.,mix(R,F,.122)),(s-22.,mix(R,F,.288)),(s-6.,F),(s+3.,C)])
  with v.at(*xy(flip.z),1.,angle):
   for i in range(-18,19):
    y=i*36.+13.*k
    v.line(-s-19.,y-8,-s-19.,y+8,R,3.,.87)
 spool.first(v,t-spool.START)
 a=1.-S(t,116.527,116.872)
 if a>.001:
  with fade(v,a):vanity.words(v,t-vanity.ZERO)
 spool.words(v)
def state(v):
 p=Reflected(v.t)
 backing(v,p)
 p.show(v)
def install():mount('silver',START,END,state,exposure)
