"""Two little tape measures emerge from the ivory band of the dressing glass."""
from paper import *
from sunlace import fade
import spool as p
import vanity as m
from indicate import xy

def band(v,t,u,age,mode):
 # The old frame has a centre radius of 464, the new tape has 371.
 # Its pin and measurements come up after the glass stops reflecting.
 a=S(t,116.579,117.217)
 b=S(t,116.637,116.981)
 x,y=.0,.0
 for mid,side in [(180.,-1),(0.,1)]:
  ang=side*(1.8-.9*ease(age)+2.9*event(u-(.282 if side>0 else .13),.03,2.21))
  mid+=ang*a
  if mode==1:mid+=34.*(1.-a)
  elif mode==2:mid-=23.*(1.-a)
  h=lerp(87.31,54.,a)
  w=lerp(12.,27.,b)
  r=lerp(464.,371.,a)
  outer=S(t,116.618,116.907)
  v.arc(x,y,r,mid-h,2.*h,C,w*2.,S(t,116.498,116.701))
  for r0 in (r-w,r+w):
   v.arc(x,y,r0,mid-h,2.*h,N,2.6,outer)
  for sign in [-1.,1.]:
   at=mid+h*sign
   pos=pt(x,y,r,at)
   v.arc(*pos,w,at-(180. if sign<.0 else .0),180,N,2.6,outer)
   k=S(t,116.719,116.973)
   v.dot(*pos,10.*k,R)
   v.dot(*pos,4.*k,C)
  for j in range(-20,21):
   a0=mid+j*2.44
   f=t-.0083*(20-abs(j))
   if mode==2:f=t-.0083*abs(j)
   g=S(f,116.762,117.012)
   if g>.001:
    size=[34,12,16,16,12][j%5]
    v.line(*pt(x,y,r+w-1.-g*size,a0),*pt(x,y,r+w-1.,a0),N,3.75 if j%5==0 else 2.15,g)
def change(v,mode=0):
 t=v.t
 u=t-p.START
 f=res(t,p.START,p.ZERO)
 a=S(t,116.525,117.141)
 b=S(t,116.526,116.915)
 z=lerp(m.MODEL.ctr,960.+537.j,S(t,116.454,117.107))
 old=1.-S(t,116.505,116.781)
 v.all(mix(R,C,S(t,116.603,117.184)))
 p.first(v,u)
 if old>.0001:
  with fade(v,old):m.words(v,t-m.ZERO)
 with v.at(*xy(z)):
  r=lerp(452.,411.,a)
  if b<1.:
   v.dot(.0,.0,r+37.*(1.-b),N,1.-b)
   v.dot(.0,.0,r+24.*(1.-b),C)
  v.dot(.0,.0,r,L)
  reveal=1.-S(t,116.5,116.883)
  if reveal>.001:
   with v.at():
    v.disc(.0,.0,r)
    v.c.translate(*xy(.94*(m.MODEL.ctr-z)))
    with fade(v,reveal):m.MODEL.show(v,t-m.ZERO,res(t,m.ZERO,p.START))
  band(v,t,u,f,mode)
 p.words(v)
 q=S(t,116.871,117.187)
 if q>.0:
  with fade(v,q):
   p.shade(v)
   p.girl(v)
