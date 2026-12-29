"""A crescent is inked at the lip of each lobe. Its central angle is
calculated on that lobe's surface before projection into the plate."""
from paper import *
import budprint30 as bud
import sweetdial30 as dial
import numpy as np
from relay import pool,tint
from touchspring30 import matrix,covpath
from dataclasses import dataclass
from calyx30 import spin
@dataclass(frozen=True)
class Pigment:
 lip:float=.913
 gold:float=.671
 shadow:float=.666
 groove:float=.663
 base:float=.431
 bias:float=.687
 twist:float=.631
 span:float=.721
 damp:float=.503
plans={
 1:Pigment(),
 6:Pigment(1.136,.738,.583,.636,.735,.659,.79,.682,.565),
 2:Pigment(.831,.97,.57,.741,.432,.739,.52,.834,.758),
 3:Pigment(.721,.514,.433,.775,.657,.331,.728,.624,.441),
 4:Pigment(1.22,.641,.644,.921,.774,.71,.831,.603,.561)
}
def arc(v,ang,w,h,radius,col,alpha):
 if alpha<.0001:return
 def coord(a,s):return cos(a)*s*radius,sin(a)*s*radius
 a=coord(-w,1.);b=coord(w,1.)
 h0=radius*4.*math.tan(.5*w)/3.
 dx=sin(w)*h0;dy=cos(w)*h0
 with v.at(0.,0.,1.,degrees(ang)):
  v.curve([a,(a[0]+dx,a[1]+dy,b[0]+dx,b[1]-dy,*b),
        (b[0]+dx-h*1.289,b[1]-dy+.113*h,a[0]+dx-h*1.381,a[1]+dy-.126*h,*a),()],col,0.,alpha)
import math
def illuminate(v,k,c,a,m,L,t):
 M=m[:3,:3]
 view=M[:,2]/np.linalg.norm(M[:,2])
 n=np.asarray([view[0],-view[1]])
 l=np.array([L[0],-L[1]])-n*.51
 outward=np.linalg.solve(a,c)
 outward/=np.linalg.norm(outward)
 source=np.linalg.solve(a,l)
 source/=max(np.linalg.norm(source),1.e-6)
 q=outward@source
 h=outward[0]*source[1]-outward[1]*source[0]
 theta=atan2(outward[1],outward[0])
 lum=sat(.53+.47*q)
 motion=sat((view@L)*.63+.37)
 hand=palette
 weight=k*(.653+.347*motion)
 with v.at():
  v.c.concat(matrix(a,c))
  # The light slants towards the central boss on down-facing petals.
  alpha=theta+h*hand.bias*(1.-.213*q)
  w=hand.span*(.718+.297*lum)
  roll=.242+.758*lum
  arc(v,alpha,w,.131*hand.lip,.997,0xffff9a50,weight*roll*hand.gold)
  arc(v,alpha-.135*h,.745*w,.066*hand.lip,.966,0xffffedbb,weight*(.246+.754*lum)*hand.lip*.781)
  arc(v,alpha-.34*h,.21*w,.035*hand.lip,.969,C,weight*hand.lip*lum**2)
  # A darker red along the foil turned away from the sun.
  arc(v,theta-.821*h,.563,.096+.083*sat(.69-motion),.991,0xffb72a1f,
         k*hand.shadow*(1.-lum*.963)*(.783+.217*sat(.9-motion)))
def groove(v,t,k,c,a):
 # A short red tapered fold starts near the centre of each petal.
 # Orient by the meeting angle of the projected pair.
 for i in range(5):
  p=c[i];q=c[(i+1)%5]
  d=p+q
  f=np.linalg.norm(d)/.777
  th=degrees(atan2(d[1],d[0]))
  openness=S(f,.385,.957)
  h=openness*.95
  with v.at(0.,0.,f,th):
   v.curve([(.23,.016),(.37,-.026,.436,-.037,.53,-.006),
     (.382,-.008,.336,.034,.23,.016),()],0xffb82720,a=k*palette.groove*h*.734)
def finish(v,t,r,z0,sp,c):
 w=r/z0*(1.-.57*S(t,1.742,2.052)*(1.-c.hand))
 m,L=bud.read(t)
 c0,a,g=bud.f.lenses(m)
 k=bud.style.gleam*S(t,.148,.539)*(1.-S(t,1.652,1.953))
 with v.at(.0,.0,w,-sp):
  bud.edge(v,c0,a,R)
  if k>0.:
   for i in range(5):illuminate(v,k,c0[i],a[i],m[i],L,t)
   groove(v,t,k,c0,a)
  bud.mark(v,t,k,r,c0,a,L)
def plan(index,colour,read=None):
 global palette
 palette=plans[colour]
 bud.plan(index,read)
 bud.ink.sign=finish
 bud.sign=finish
 dial.install()
def install():plan(1,1)
