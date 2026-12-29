"""A sleepy glance reaches the far side of the room, then the sun in the bay."""
from night import *
import eyelid as eye
from acting_curves import Curve as K
from typing import NamedTuple

# Three separate accents. The lower lip of the eye follows the pupil;
# the raised brow takes longer to settle than the upper lid.
closed=K(153.617,1.,154.424,1.,154.553,.985,154.673,.871,
         154.809,.736,154.893,.729,155.038,.771,155.102,.759,
         155.18,.599,155.246,.205,155.322,.017,155.39,.0,
         155.59,.051,155.884,.021,156.16,.037,156.427,.04)
pressure=K(153.727,.07,154.133,.09,154.382,.92,154.43,.94,154.623,.032,154.977,.0,155.058,.087,155.17,.0,155.571,.238,156.11,.10,156.35,.10)
look=K(153.7,-78.,154.635,-78.,154.92,-61.,155.164,-58.,
       155.208,-54.,155.259,29.,155.293,31.,155.369,26.,
       155.711,23.,155.752,22.1,155.854,14.3,155.93,13.,156.309,13.)
altitude=K(153.626,23.,154.73,20.,155.145,17.,155.208,13.,155.284,-8.,155.385,-6.,155.565,1.,155.814,1.,155.89,4.,156.23,4.)
browlift=K(153.79,-6.,154.206,-5.,154.448,-20.,154.873,6.,155.083,3.,
           155.212,11.,155.391,51.,155.619,23.,155.944,28.,156.39,22.)
class Look(NamedTuple):
 c:float
 x:float
 y:float
 squeeze:float
 brow:float
 low:float
 pupil:float
def cues(t,mode=0):
 c=closed(t)
 x=look(t)
 y=altitude(t)
 b=browlift(t)
 p=pressure(t)
 contraction=S(t,155.335,155.635)-.19*S(t,155.641,156.171)
 return Look(c,x,y,p,b,altitude(t-.042)*.46,131.-15.*contraction)
def curve_fan(g,c,j):
 # Parameter of the distal tuft curling away from the viewer.
 q=1.-c
 h=S(q-.034*(j-1.5),.2505,.5175)
 t0=(.922,.865,.809,.754)[j]
 dt=lerp(.0168-.001*j,.027-.0016*j,h)
 t=np.array([t0-dt,t0,t0+dt])
 p,axis,normal=g.points(t)
 base=p+(eye.width(t,c)*(h-.465*c)+2.28-4.56*h)[:,None]*normal
 a,m,b=base
 T=axis[1]
 n=normal[1]
 d0=77.-3.*j
 d1=94.-7.*j
 travel=lerp(d0,d1,h)*(1.-h*(1.-h)*.548)
 length=lerp(-48.+4.*j,82.-6.3*j,h)
 sh=1.-.304*event(q,.0,.617)
 travel*=sh
 length*=sh
 tip=m+travel*T+length*n
 a1=a+T*lerp(.34*d0,.63*d1,h)+n*lerp(-24.,1.,h)
 b1=b+T*lerp(.39*d0,.475*d1,h)+n*lerp(-14.,.0,h)
 a2=tip-lerp(np.array([d0*.594,-.61*d0*.594-15.]),np.array([d1*.69,-.69*d1*.69]),h)
 b2=tip-lerp(np.array([d0*.52,-.61*d0*.52+2.]),np.array([d1*.495,-.69*d1*.495-13.]),h)
 a1=lerp(a,a1,sh)
 a2=lerp(tip,a2,sh)
 b1=lerp(b,b1,sh)
 b2=lerp(tip,b2,sh)
 return [tuple(a),(*a1,*a2,*tip),(*b2,*b1,*b),(*m,*(m-n*(2.*h-1.)*5),*a),()]

def lowerstroke(v,g,c,ink):
 a=np.linspace(0.,1.,123)
 p,_,n=g.points(a)
 f=S(1.-c,.29,.491)
 r=(1.18+2.45*np.sin(a*pi)**.41)*(1.-S(c,.791,.975))
 x=np.clip((.727+.423*f-a)/.146,0.,1.)
 r*=x*x*(3.-2.*x)*np.minimum(1.,a/.021)**.61
 if r.max()>.02:eye.tapered(v,p+n*r[:,None],p-n*r[:,None],ink)
 show=(1.-S(c,.441,.597))
 if show>.02:
  for j,t in enumerate((.795,.824,.855)):
   x,d,u=g.points(t)
   B=x-u*11
   H=B-u*(27.-j*2)*show+d*6.2
   mid=.5*(B+H)
   v.curve([tuple(B-3.12*d),(*(mid-3.6*d),*H),(*(mid+2*d),*(B+1.3*d)),()],ink)
def seam(v,g,c,ink):
 t=np.linspace(0.,1.,133)
 p,d,n=g.points(t)
 w=eye.width(t,c)[:,None]
 edge=p+n*w*(1.-.465*c)
 eye.tapered(v,p-n*(.55+.465*w*c+.61*(1.-c)),edge,ink)
 # Draw the entire arc first, starting under the black line. Then lift
 # and thicken it. No single ink dash suspended over the opening lid.
 show=1.-S(c,.206,.592)
 if show>.003:
  a=np.linspace(0.,1.,95)
  s=.421+(.146+.16*show)*(a-.5)*2
  f,_,normal=g.points(s)
  z=eye.width(s,c)*(1.-.465*c)
  mid=f+normal*(z-3.+29.6*show)[:,None]
  delta=normal*(show*(.21+3.12*np.sin(a*pi)**.62))[:,None]
  eye.tapered(v,mid-delta,mid+delta,ink)
 for j in range(4):v.curve(curve_fan(g,c,j),ink)
def guides(d):
 c=d.c
 upper,lower=eye.eyelids(c,d.squeeze)
 # Corners are identical in every exposure.
 lower.k[1:3,1]+=d.low*(1.-c)
 upper.k[1:3,1]+=d.low*(1.-c)
 return upper,lower
def brow(v,d):
 with v.at(0.,10.*d.c-d.brow,1.,.86*d.c+1.3*d.squeeze-.028*d.brow):
  v.curve([(-332,-270),(-81,-401,166,-371,316,-314),
           (117,-344,-130,-357,-302,-242),()],N)
def lashes(v,t,d,inside=None):
 c=d.c
 upper,lower=guides(d)
 if c<.99999:
  with v.at():
   v.clipshape(shape(tuple(eye._L),upper.letter(),lower.letter(False),()))
   v.all(0xfffffcf4)
   if inside:inside(v,t,d)
   else:
    with v.at(d.x,d.y):
     v.dot(0,0,207.5,N)
     with v.at():
      v.disc(0.,0.,205.)
      v.all(D)
      v.dot(-6,122,177,U)
      v.dot(0,-16,d.pupil,N)
      eye.seascape(v,t-153.896,True,N,U,C,R,d.x)
      eye.shine(v,t-153.896,c,C,True)
     v.dot(0.,0.,207.5,N,1.,11.)
 lowerstroke(v,lower,c,N)
 seam(v,upper,c,N)
 for i in range(5):
  v.line(141+54*i,280.,141+54*i-43.,350.,R,11.)
 brow(v,d)
def camera(t):
 p=sat((t-153.896)/2.33)
 return 1274.,538.,1.13+.10*p
def actor(v,t,d,inside=None):
 x,y,s=camera(t)
 with v.at(x,y,-s,0,s):
  lashes(v,t,d,inside)
