"""The same glass at two different distances. One reflection sweeps overhead."""
from paper import *
from glee import MAIN
import glee
from sunlace import SITE,fade
from indicate import xy,turn
from dataclasses import dataclass
ZERO=114.003
@dataclass(frozen=True)
class Reflection:
 x:float
 y:float
 height:float
 r:float=452.
 ctr:complex=633.+539.j
 def girl(self,v,u,p):
  v.art('clip',self.x+11.*p,self.y,self.height*(1.+.0147*p),.5,1,1.37-2.19*ease(p))
 def show(self,v,u,p):
  v.all(L)
  for i in range(3):
   x=-640+(u+1.)*178.+i*493.
   v.poly([(x-12,-628.),(x+139.,-628.),(x-448.,609.),(x-601.,609.)],C,.0,.39)
  self.girl(v,u,p)
OPTIONS=(
 Reflection(.0,650.,1096.),
 Reflection(33.,621.,1054.),
 Reflection(25.,579.,966.),
 Reflection(12.,673.,1068.),
 Reflection(32.,587.,1044.),
 Reflection(41.,637.,1099.),
)
def solo(v,u,p,o):
 v.dot(*xy(o.ctr),o.r+37.,N)
 v.dot(*xy(o.ctr),o.r+24.,C)
 with v.at(*xy(o.ctr)):
  v.disc(.0,.0,o.r)
  o.show(v,u,p)

MODEL=Reflection(6.,533.,922.)
def words(v,u):
 v.sing('daily',1432.,326.,184.,C,'m900',1.107,0,2,r=-5.04,how='hit',amplitude=.476)
 v.sing('daily',1457.,531.,97.,C,'m600',1.245,2,5,how='rise',amplitude=.511)
 v.sing('daily',1482.,741.,184.,C,'m900',1.089,5,how='bloom',r=-1.77,amplitude=.523)
 v.flower(1692.,211.,49.*fly(u,.482,.53),C,R,21.*S(u,.37,2.61))
 v.star(1235.,751.,27.*fly(u,1.322,.351),P)
def dressing(v,u,p):
 v.all(R)
 solo(v,u,p,MODEL)
 words(v,u)
def inside(v,o,t):
 p=res(t,ZERO,116.917)
 a=glee.ZERO
 def out():
  with v.at(.0,.0,o.r/389.):glee.sky(v,t-a,glee.MAIN)
 def take():
  o.show(v,t-ZERO,p)
 pane(v,t,out,take)
def joined(v):
 t=v.t;u=t-ZERO
 o=MODEL
 edge=S(t,113.567,114.229)
 colour=S(t,113.483,114.199)
 q=S(t,113.176,113.965)
 z=lerp(SITE,o.ctr,q)
 r=lerp(389.,o.r,q)
 v.all(mix(P,R,colour))
 h=1.-S(t,113.469,113.783)
 if h>.001:
  with fade(v,h):glee.bright(v,t-glee.ZERO)
 if t>114.081:words(v,u)
 with v.at(*xy(z),r/o.r):
  k=o.r/389.
  v.dot(.0,.0,o.r+lerp(30.*k,35.,q),C,1.-edge,3.31*k)
  v.dot(.0,.0,o.r+lerp(10.*k,24.,edge)+13.*edge,N)
  v.dot(.0,.0,o.r+lerp(10.*k,24.,edge),C)
  v.disc(.0,.0,o.r)
  inside(v,o,t)

def pane(v,t,out,take):
 # Between the reflections there is still some open sky.
 if t<=113.47:return out()
 if t>=114.307:return take()
 d=turn(26.565051)
 alpha=S(t,113.47,114.305)
 def bands(ray,z,a,b,K,mode=sk.BlendMode.kSrcOver):
  stops,cols=zip(*K)
  f=sk.Paint(BlendMode=mode)
  ends=[xy(ray*(z+a)),xy(ray*(z+b))]
  f.setShader(sk.GradientShader.MakeLinear(ends,list(cols),list(stops)))
  v.c.drawPaint(f)
 def reveal(z,k):
  if z-k>=452.:return take()
  if z+k<=-452.:return
  v.c.saveLayerAlpha(None,255)
  take()
  bands(d,z,-k,k,[(.0,WH),(.23,0xe6ffffff),(.5,0x7fffffff),(.8,0x12ffffff),
     (1.,0x00ffffff)],sk.BlendMode.kDstIn)
  v.end()
 def streak(x,w,amount=1.):
  bands(d,x,-w,w,[(z,op(C,level*amount))for z,level in (
     (.0,.0),(.22,.066),(.354,.49),(.483,1.),(.554,.968),(.684,.372),(.768,.07),(1.,.0))])
 q=S(t,113.467,114.308)*.063+res(t,113.467,114.308)*.937
 a=S(t,113.518,113.881)
 s=lerp(-647.,757.,q)
 if a<1.:
  out()
  v.all(L,a)
 else:v.all(L)
 reveal(s-103.,183.)
 streak(s,201.,.666)
