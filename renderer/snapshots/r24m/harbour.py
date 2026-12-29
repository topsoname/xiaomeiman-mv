"""Portrait of the harbour kitten. Its right ear has a dark inner
triangle. The other has just a fold. This model is used from the
camera's little viewfinder all the way to the boat on the moonlit sea."""
from paper import *
from cmath import phase
from dataclasses import dataclass,replace
from indicate import xy,turn,stamp,keys
from stagebody import vec,Rxyz,Bone,smooth,lerp3
from nestline import unit,un,intersection
from kitlook import iris,INK,FUR,GLOW,ACC
from acting_curves import Curve as K
from functools import cached_property
from breezy import breath

# All proportions are in the film's main camera, width 432 from cheek
# to cheek. Local coordinates allow us to use a single drawing in several
# camera sizes without scaling the highlights or changing the fur colour.
FOCUS=2936.
@lru_cache(256)
def coords(rows):
 ar=np.asarray([v for r in rows for v in r]).reshape(-1,2)
 return ar[:,0],ar[:,1],tuple(len(r)for r in rows)
def project(p):
 d=FOCUS/(FOCUS-p[...,2])
 return d*(p[...,0]+1j*p[...,1])
def local(x,y,z=.0):
 w=1.-z/FOCUS
 return np.stack(np.broadcast_arrays(x*w,y*w,z),axis=-1)
class Board:
 def __init__(self,move,z=.0):
  self.move,self.z=move,z
 def __call__(self,x,y):
  a=self.z(x,y)if callable(self.z)else self.z
  return project(self.move(local(x,y,a)))
 def controls(self,ops):
  x,y,w=coords(tuple(ops))
  z=self(x,y)
  out=[];j=0
  for m in w:
   out.append(tuple(f for a in z[j:j+m//2]for f in xy(a)));j+=m//2
  return out
 def path(self,ops):return shape(*self.controls(ops))
 def mark(self,v,ops,c=INK):
  p=self.path(ops)
  v.path(p,c)
  return p
def ink(v,p,c=FUR,w=8.32,line=INK):
 if c is not None:v.path(p,c)
 if w>0:v.path(p,line,w)
def stroke(v,a,b,c,k,col=INK):
 # A long fine whisker whose widest part lies nearer the root.
 u=unit(c-a)
 w=u*1j*k
 h=2.*b-.5*(a+c)
 v.curve([xy(a),(*xy(h-w),*xy(c)),(*xy(h+w),*xy(a)),()],col)

@dataclass(frozen=True)
class Look:
 yaw:float=.0
 pitch:float=.0
 roll:float=.0
 left:float=1.
 right:float=1.
 target:complex=.0j
 mouth:float=.0
 near:float=.0
 far:float=.0
 blush:float=1.
 lift:float=.0
 wind:float=.0
 lean:float=.0

HULL=((-216.,32.),(-214.,-80.,-119.,-177.,0.,-177.),
      (118.,-177.,212.,-90.,216.,32.),
      (219.,117.,125.,159.,.0,159.),
      (-116.,159.,-217.,120.,-216.,32.),())
PINNA=((-98.,-19.),(-91.,-84.,-41.,-142.,-13.,-161.),
       (-3.,-168.,7.,-168.,19.,-155.),
       (57.,-117.,84.,-33.,75.,54.),(68.,84.,49.,92.,18.,83.),())
DARK=((-70.,-23.),(-58.,-75.,-26.,-123.,-5.,-137.),
      (21.,-133.,54.,-42.,52.,37.),(-17.,-16.),())
FOLD=((-4.,-132.),(-29.,-99.,-30.,-63.,-30.,-47.),
      (-38.,-50.,-47.,-49.,-61.,-48.),
      (-35.,-43.,-13.,-37.,26.,-8.),
      (14.,-26.,2.,-40.,-16.,-45.),
      (-21.,-69.,-17.,-101.,-4.,-132.))
NOSE=((-12.,-4.2),(-10.,-10.,9.8,-9.,12.1,-5.7),
      (13.2,-1.7,5.9,5.72,.4,6.12),(-3.,6.1,-13.,-.83,-12.,-4.2),())
def mu(x,y):
 R=np.maximum(.0,1.-((x/223.)**2+((y+5.)/185.)**2))
 return 158.*np.sqrt(R)+22.*np.exp(-.5*((x/68.)**2+((y-23.)/41.)**2))
def line(v,m,wide=1.):
 # Both lips form one continuous mark, from a little W to a mew.
 m=sat(m)
 w=(42.2+1.93*m)*wide
 d=7.+61.*m
 c=1.-m
 upper=((-w,-4.),(-38.*wide,8.,-12.5,8.45,.0,-4.6),(13.,7.8,36.*wide,8.7,w,-5.2))
 base=((w,-5.2),(w+.8,6.,17.,17.,.0,3.),(-15.5,17.,-w,7.5,-w,-4.))
 if m>.017:
  alpha=S(m,.017,.115)
  r=29.+3.*m
  bowl=shape((-r,6.),(-17.,5.,-6.,4.,.0,-.8),
             (8.2,5.,19.3,7.,r,6.),(.842*r,5.+d*.5,.429*r,d,.0,d),
             (-.434*r,d,-.839*r,4.+d*.5,-r,6.),())
  v.path(bowl,INK,0.,alpha)
  with v.at():
   v.clipshape(bowl)
   v.curve([(-30.1,8.),(-13.,6.,-9.,7.,.0,2.),
         (10.,7.,16.,7.,29.,8.),(25.,.61*d+1.,12.4,d-5.,.0,d-5.),
         (-12.,d-5.,-23.,.68*d,-30.1,8.)],ACC,0.,alpha)
 v.path(shape(*upper,*base[1:],()),INK)

class Head:
 def __init__(self,look=Look()):
  self.q=look
  self.bone=Bone(vec(.0,.0,.0),Rxyz(-.784*look.pitch,.721*look.yaw,look.roll),vec(.0,.0,.0))
  self.facial=Board(self.bone,mu)
  self.skin=Board(self.withers,.0)
  self.nose=self.facial(.0,8.)
  self.chin=self.skin(.0,159.)
 def withers(self,p):
  q=self.q
  b=sin(radians(q.yaw))
  x,y=p[...,0],p[...,1]
  belly=smooth(y,-29.,154.)
  h=np.array(p)
  h[...,0]+=belly*b*17.
  h[...,1]+=belly*(q.mouth*6.+q.lift*3.)
  return h@Rxyz(.0,.0,q.roll).T
 def ears(self,s):
  q=self.q
  a=sin(radians(q.yaw))
  b=cos(radians(q.yaw))
  base=complex(138.*s*b-14.*a,-90.-16.*sin(radians(q.pitch))-11.*s*a)
  p=base*turn(q.roll)
  k=q.near if s<0 else q.far
  # The base moves with the head. A tapered rear seam stays under the fur.
  mat=Rxyz(.29*q.pitch+2.2*k,6.1*a+s*k,s*(5.21-1.075*k)+q.roll)
  mat[:,0]*=s*(1.+a*s*.115)
  def ear(p0):
   v=p0@mat.T
   v[...,:2]+=np.array(xy(p))
   return v
  return Board(ear,.0)
 @cached_property
 def contour(self):return self.skin.path(HULL)
 def ear(self,v,s,w):
  e=self.ears(s)
  p=e.path(PINNA)
  ink(v,p,FUR,w)
  with v.at():
   v.clipshape(p)
   e.mark(v,DARK if s<0 else FOLD)
 def eye(self,v,s,level):
  q=self.q
  e=self.facial
  center=e(80.7*s,-9.7+q.lift*4.)
  slope=e(80.7*s+4.,-9.7)-e(80.7*s-4.,-9.7)
  ax=degrees(phase(slope))+s*(1.8+4.37*sin(radians(q.yaw)))
  factor=abs(slope)/8.
  h=3.36*(1.+.033*q.lift)
  with v.at(*xy(center),3.44*factor,ax,h):
   if level<.41:level=level*S(level,.159,.41)
   iris(v,s,level,q.target,1.-level)
  for j in range(3):
   x=110.*s+(j-1)*13.1
   y=31.+1.73*s*(j-1)+1.1*q.lift
   a=e(x-3.4,y+9.5)
   b=e(x+3.47,y-9.1)
   v.line(*xy(a),*xy(b),ACC,5.17,q.blush)
 def whiskers(self):
  q=self.q
  for s in (-1,1):
   o=sin(radians(q.yaw))
   reach=132.4*(1.-.37*o*s)
   for i in range(3):
    r=self.facial((142.+4.*i)*s,21.+15.1*i-4.*q.lift)
    spread=1.+.15*q.wind*s+.08*q.lift
    a=complex((reach-3.*i)*s,(-28.+35.*i)*spread+3.5*s*q.lean)*turn(q.roll*.86)
    z=r+a
    c=.5*(r+z)+1j*turn(q.roll)*(-13.47-2.3*i-1.*s*q.wind)
    yield r,c,z,6.69-.58*i
 def features(self,v):
  q=self.q
  for s,k in zip((-1,1),(q.left,q.right)):
   self.eye(v,s,k)
  with v.at(*xy(self.nose),1.,q.roll):v.path(shape(*NOSE),INK)
  mouth=self.facial(.0,32.+q.lift*1.13)
  with v.at(*xy(mouth),1.,q.roll):
   line(v,q.mouth,.96+.033*q.lift)
 def show(self,v,pen=8.45,beard=True):
  for s in [-1,1]:self.ear(v,s,pen)
  ink(v,self.contour,FUR,pen)
  self.features(v)
  if beard:
   for a,b,c,w in self.whiskers():stroke(v,a,b,c,w)
