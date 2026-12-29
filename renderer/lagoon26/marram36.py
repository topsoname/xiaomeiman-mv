"""Small sand impressions, just under the black cat's lower silhouette.
Coordinates refer to real planted feet in the noon21 walking rig. The
moving hem carries every impression during the entrance and the exit.
"""
from paper import *
import hn_heat as walk,noon21_bask as bask
from dataclasses import dataclass,replace
from functools import lru_cache
from math import radians,cos,sin
from hn_tint import pool
@dataclass(frozen=True)
class Sand:
 pigment:float=.36
 relief:float=.521
 pad:float=1.046
 tilt:float=.464
 drift:float=1.38
 depth:float=.68
 grains:float=.44
 paired:float=1.
 frequency:float=1.
 vanish:float=.916
 rim:int=1
 kind:int=0
 def copy(self,**kw):return replace(self,**kw)
settings=Sand(.516,.90,1.163,.63,1.48,.475,.204,.284,1.,1.034,1,1)
length=232.*.72
rate=315./length
day=walk.noon.DAY
@dataclass(frozen=True)
class Print:
 toe:float
 toeoff:float
 x:float
 j:int
 near:bool
 front:bool
@lru_cache(1)
def stance():
 out=[]
 for j in range(-6,15):
  for front in (True,False):
   side=j%2
   phase=.5*j+(.251 if front else .0)
   # Lift/plant occur at different times in fore and hind limbs.
   toe=day+(phase+(.0 if front else .023))/rate
   toeoff=day+(phase+(.589 if front else .612))/rate
   anchor=None
   for trial in (.072,.244,.445,.572):
    pose,_=bask.rig(day+(phase+trial)/rate,1027.)
    p,=[i for i in pose.paws if i.side==side and i.front==front]
    assert p.planted and abs(p.lift)<.0001
    x=p.contact[0]+bask.style.under*.72*6.79
    if anchor is not None:assert abs(x-anchor)<.00001
    anchor=x
   out.append(Print(toe,toeoff,anchor,j,bool(side),front))
 return sorted(out,key=lambda r:r.toe)
def digital(v,a,f,kind=0):
 # Pad behind, rounded toes facing screen right. Viewed obliquely;
 # a slight leading middle toe and the small outside toe alternate.
 if kind==2:
  v.curve([(-9.,-.7),(-8.,-7.,-2.,-8.,5.,-5.8),(14.,-1.6,8.,5.3,2.,6.81),
        (-3.51,8.2,-9.41,5.11,-9.,-.7),()],f,0.,a)
  return
 v.curve([(-7.9,-2.95),(-8.64,-5.41,-6.53,-7.11,-4.1,-6.42),
   (-2.5,-6.13,-.18,-5.58,.8,-3.6),(1.6,-1.93,.579,-1.07,.95,.22),
   (2.4,4.5,-.21,4.33,-2.9,5.74),(-6.2,7.45,-8.59,5.11,-8.,2.95),
   (-9.46,1.55,-9.27,-1.55,-7.9,-2.95),()],f,.0,a)
 for x,y,b,d,tilt in ((1.17,-7.16,5.31,3.77,34.),(6.12,-2.93,6.032,4.54,9.),
    (5.64,2.43,5.79,4.33,-8.),(.64,6.71,4.86,3.71,-35.)):
  with v.at(x,y,1.,tilt):
   v.oval(.0,.0,b,d,f,a)
def mark(v,t,h,q,sun,d):
 since=t-q.toe
 height=t-q.toeoff
 if since<.0 or height>d.vanish+1.:return
 back=not q.front
 k=1. if q.near else -1.
 u=q.j
 persistence=d.vanish*(.987+.036*cos(q.j*2.13))
 strength=S(since,.021,.106)*(1.-S(height,.461*persistence,1.451*persistence))
 if strength<.001:return
 a=strength*(1. if back else .55*d.paired)*(1. if q.near else .876)
 a*=(.158*S(since,.0,.074)+.842*S(height,-.022,.096)) if d.rim else S(height,.0,.096)
 if a<.001:return
 x=q.x
 y=h+(.338+k*d.drift+.179*sin(3.117*u+.275))
 # Contact darkens only after weight is placed. The shallow sand rim and
 # oblique front wall are most visible when the paw rolls away.
 n=.943+.057*cos(1.13*u)
 size=d.pad*(1.+.035*cos(u*3.33))*(.942 if back else 1.)
 tilt=-3.4+5.7*sin(4.12*u)
 markangle=(8.4+tilt)*k
 pressure=S(since,.0,.128)
 width=size*(.939+.061*pressure)
 r=d.relief*S(height,-.016,.114)*a
 tone=d.pigment*a*n
 if d.kind==1:
  pool(v,x,y,15.31*size,5.94*size,0xffd89452,.393*tone)
 if d.kind==3:
  # The nearer hind print is the last active compression on each side.
  if not back:return
  tone*=1.28
 target=(x-sun)/584.
 with v.at(x,y,width,.0,width*d.tilt*k):
  if r>.001:
   with v.at(target*.475,2.56*k,1.06,markangle):
    digital(v,r*.874,0xfffffef0,d.kind)
  with v.at(.0,.0,1.,markangle):
   digital(v,tone,0xffce873d,d.kind)
  if r>.001 and d.depth>0.:
   with v.at(-.59,-.41*k,.923,markangle,.611):
    digital(v,r*.38*d.depth,0xffac683d,d.kind)
  if d.grains>.01:
   for i in range(2):
    life=res(height,-.027,.163+.064*i)
    if not .0<life<1.:continue
    arc=sin(pi*life)
    y1=(-5.-(11.+3.72*cos(u*2.266+i))*arc)*k
    v.dot(-6.-i*2.-life*(5.+2.*i),y1,1.33*.76+arc*.42,
          WH if i else 0xffdd9653,arc*d.grains*a)
def ink(v,t,h,sun,d):
 if d is None or h>1100.:return
 opacity=S(t,77.011,77.198)*(1.-S(t,78.673,78.865))
 if opacity<.001:return
 small=d.copy(relief=d.relief*opacity,pigment=d.pigment*opacity,grains=d.grains*opacity)
 for q in stance():mark(v,t,h,q,sun,small)
def install():
 if getattr(walk,'_marram36',False):return
 walk._marram36=True
 body=walk.walker
 def crossing(v,t,y,sun):
  if 77.01<t<78.87:ink(v,t,y,sun,settings)
  return body(v,t,y,sun)
 walk.walker=crossing
