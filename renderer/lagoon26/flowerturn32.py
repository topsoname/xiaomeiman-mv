"""A single blue flower on the left of the chapter ring becomes the
red sun. Five two-sided petals revolve, with the stem responding last.
The centre and radii must agree with the ink on either side of the change."""
from math import pi,radians,sin,cos,exp,sqrt
from dataclasses import dataclass,replace
from indicate import turn,xy
from rosedrift31 import rx,ry,rz,axes
import numpy as np
from paper import S,sat,lerp,sc,event
import stitch_bloom as bed
import conch22_blossom as loom
arc=bed.sunlace
wheel=arc.LIFT*60.
@dataclass(frozen=True)
class Run:
 begin:float=6571.5
 end:float=6617.5
 start:float=6575.1
 last:float=6608.3
 mode:int=0
 flip:int=1
 rank:tuple=(.75,0.,.25,.50,1.)
 spread:float=.525
 length:float=.55
 curve:float=.5
 blush:float=.022
 belly:float=12.
 loft:float=8.
 slant:float=7.
 turn:float=-8.
 weight:float=11.5
 shadow:float=.12
 width:float=.065
 rise:float=.0
 drift:float=.0
 core:float=.224
 metal:float=.0
 tip:float=.0
 def mod(self,**k):return replace(self,**k)
q=Run()
rise=(.74,.23,.0,.51,1.)
wind=(.376,.0,.224,.827,1.)
circle=(.0,.25,.5,.75,1.)
together=(.346,.0,.127,.344,.73)
cases=[None,q,
  q.mod(start=6579.,last=6612.,rank=wind,spread=.69,loft=3.,width=.084,slant=10.,belly=15.,weight=10.,metal=.37),
  q.mod(start=6576.,last=6613.,rank=rise,spread=.72,loft=11.,slant=6.,turn=9.,belly=29.,tip=6.,metal=.63),
  q.mod(start=6575.,last=6604.,rank=circle,spread=.798,width=.089,loft=7.,slant=-7.,turn=13.,belly=8.,metal=.48),
  q.mod(start=6574.5,last=6607.,rank=together,spread=.629,width=.093,loft=25.,slant=17.,turn=-9.,belly=11.,tip=-5.,metal=.27,weight=14.),
  q.mod(start=6578.,last=6614.,rank=circle,spread=.493,mode=1,width=.054,loft=6.,slant=3.,turn=0.,belly=17.,metal=.56,weight=15.,rise=4.,drift=12.),
  q.mod(start=6579.,last=6612.,rank=wind,spread=.66,mode=2,width=.081,loft=1.,slant=3.,turn=-5.,belly=10.,metal=.37,weight=9.,rise=3.),
  q.mod(start=6577.,last=6613.,rank=wind,spread=.698,width=.051,flip=-1,loft=4.,slant=8.,turn=-2.,belly=16.,tip=4.,metal=.38,weight=7.)]
def timing(f,j,k):
 p=(f-k.start)/(k.last-k.start)
 a=k.spread*k.rank[j]
 u=sat((p-a)/(1.-k.spread))
 v=lerp(sc(u),u**3*(10.-u*(15.-6.*u)),k.curve)
 return v
def placement(f):
 t=f/60.;u=t-bed.FOCUS
 X,r=bed.medallion(t)
 rise=1.-S(t,109.46,110.039)
 r*=1.-.046*rise
 stamp=loom.phase(t)-bed.FOCUS
 rot=160.+7.*u
 s=complex(X,518.+rise*11.)+443.*r/500.*turn(rot)
 h=(69.+7.*sin(3.*stamp+8.))*r/500.
 a=rot+120.+37.*stamp
 dx=(r-(463.+17.*bed.res(t,bed.FOCUS,bed.END)))*.886*cos(radians(rot))
 z,r2,a2=arc.position(t,X+dx)
 # Preserve both the attested launch point and arriving velocity. The former
 # scale mismatch was 2.8 px at the instant the final petal began to fly.
 soften=S(f,6592.,wheel)
 return lerp(s,z,soften),lerp(h,r2,soften),lerp(a,a2,soften)
def gesture(f,k):
 z,r,a=placement(f)
 h=S(f,k.start-2.,k.last+2.)
 breath=sin(pi*h)
 z+=breath*complex(k.drift,-k.rise)
 play=S(f,k.start,k.last)
 opening=sin(pi*play)
 tension=sin(pi*S(f,k.start-3.,k.last))
 rot=a+k.turn*breath
 return z.real,z.imag,r,rot,h,play,breath,opening,tension
def petals(f,k):
 x,y,r,rot,h,g,w,open,b=gesture(f,k)
 swivel=ry(k.slant*w)@rx(k.loft*w)@rz(rot)
 if k.mode==1:swivel=swivel@ry(k.flip*180.*g)
 elif k.mode==2:swivel=swivel@ry(k.flip*180.*g)
 z0=k.weight*w
 origin=np.array([x,y,z0+k.width*r+2.])
 for j in range(5):
  u=timing(f,j,k)
  a=sin(pi*u);angle=72.*j
  fold=k.belly*a
  if k.mode==1:fold=k.belly*open
  single=(k.flip*180.*u) if not k.mode else 0.
  m=swivel@rz(angle)@rx(-fold)@ry(single)
  root=origin+swivel@rz(angle)@np.array([0.,0.,.009*w*j*r])
  base=root+m@np.array([0.,-.48*r,0.])
  yield np.column_stack((m*np.array([.3475,.53,k.width])*r,base))
 core=origin+np.array([0.,.0,(.287+.127*w)*r])
 m=ry(k.slant*w)@rx(k.loft*w)
 rad=lerp(.224,k.core,open)
 yield np.column_stack((m*np.array([rad,rad,.113])*r,core))
def matrix(f,k):return np.array(list(petals(f,k)))
