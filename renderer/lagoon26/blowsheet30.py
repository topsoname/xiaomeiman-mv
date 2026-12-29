"""A compact release on a moving head. Each parcel is sampled at its
own time of departure. The same moving origin feeds the cooling veil, the
loose droplets, and the star we follow onto the ear of the heroine."""
from paper import *
from dataclasses import dataclass
import breathingsea as b,voyage
from oa_breach import pump
from math import exp,expm1
from indicate import keys
import numpy as np
START=166.14
END=169.39
@dataclass(frozen=True)
class Air:
 off:float=1.206
 high:float=44.
 east:float=8.
 span:float=1.
 up:float=1.
 curl:float=1.
 time:float=.389
 veil:float=.931
 ink:float=.82
 seed:float=1.
 dew:float=.916
 arcs:float=.951
 point:float=1.
 head:float=.963
 stars:float=.6
 bank:float=28.
 twist:float=-11.
 flex:float=5.
 spin:float=.0
 hand:float=.0
STUDIES={
 1:Air(),
 5:Air(1.186,39.,1.,.932,.985,.965,.439,1.062,1.484,1.15,1.03,1.2,.916,.982,.998,29.,-23.,9.,-12.,1.),
 6:Air(1.232,41.,5.,.994,1.046,1.018,.404,.816,1.377,1.03,1.173,.936,1.,1.,1.02,36.,-21.9,7.7,9.,.92),
 7:Air(1.218,32.,10.,.832,1.073,.936,.416,.964,1.33,1.246,1.126,.937,1.,1.,1.07,-31.,24.,9.,-6.,.923),
 8:Air(1.225,50.,6.,1.03,1.011,.843,.425,.886,1.613,1.13,1.253,1.,1.,.98,.959,-17.,33.,6.2,4.,.91),
 2:Air(1.272,21.,3.,.73,1.116,1.2,.378,1.21,.693,1.16,.82,.58,.933,1.24,.31,-21.,16.,8.),
 3:Air(1.198,43.,21.,1.214,.948,.88,.346,.59,.866,.976,.85,1.158,.82,.827,.616,-32.,11.,10.),
 4:Air(1.247,56.,9.,.988,1.075,1.013,.442,.748,1.07,1.,.914,.68,.772,1.,.72,37.,-17.,11.),
}
@lru_cache(1)
def base():
 # Anchor to the skin evaluated by the whale's actual articulation.
 ts=np.arange(31,56)/30.
 p=np.array([complex(*voyage.jet_origin(t)[:2])for t in ts])
 return p
def root(t):
 x=t*30.-31.
 a=base();i=max(1,min(len(a)-3,int(x)))
 d=x-i
 f,g,h,j=a[i-1:i+3]
 c=.5*(h-f)
 b=.5*(2.*f-5.*g+4.*h-j)
 k=.5*(-f+3.*g-3.*h+j)
 return g+d*(c+d*(b+d*k)),30.*(c+d*(2.*b+3.*d*k))
def seed(t,c):
 # After a slight catch, one bright centre rises out of the breath.
 # By the apex of flight its position, tangent and diameter are locked
 # back onto the hand pass. No touch of the hand is retimed.
 p,r,spin=b.flower(t)
 if t<c.off:return root(t)[0]-4j,.0,-53.
 if t<2.16:
  start=c.off
  o,d=root(start)
  o-=4j
  end=1.42
  if t<end:
   x=keys(t,((start,o.real,d.real),(end,p.real+c.east,-127.)))
   y=keys(t,((start,o.imag,d.imag),(end,p.imag-c.high,-373.)))
   p=complex(x,y)
  else:
   w=1.-S(t,1.42,2.16)
   u=t-1.42
   p+=w*complex(c.east+u*24.,-c.high+u*87.517)
 r*=1.+.33*pump(t,1.422,1.8,3.054)
 if c.hand>0. and t<1.784:
  start=1.331
  t0=keys(t,((start,.0,.0),(1.446,11.93,117.),(1.585,24.7,62.),(1.784,31.52,4.14)))
  r=lerp(t0,r,S(t,1.568,1.784))
  if t<1.48:
   t0=keys(t,((1.331,-60.,26.),(1.42,-53.,121.),(1.482,-45.56,120.)))
   spin=lerp(t0,spin,S(t,1.425,1.48))
 spin+=c.spin*pump(t,1.42,1.868,3.015)
 return p,r,spin
def view(p,z):
 return 680.+320.j+(p-680.-320.j)*(2751./(2751.-z))
# lateral impulse, vertical velocity, distance, pressure-wave bend,
# release delay and breathing phase
RAYS=((-482.,695.,-121.,-43.,.017,.21),(-127.,833.,112.,23.,.0,1.7),
      (212.,727.,-105.,58.,.036,4.7),(491.,563.,73.,103.,.056,8.3))
def move(t,e,id,c,bias=0.,lift=1.,depth=0.,gravity=444.):
 h=max(.0,t-e)
 pos,vel=root(e)
 x,y,z,w,_,phase=RAYS[id]
 # The impulse begins nearly vertical in the local moving frame,
 # then opens into curls as drag diminishes the vertical component.
 speed=.89+.132*cos((e-1.23)*10.+phase*.23)
 inv=.361+.025*cos(phase-.341)
 phi=-inv*expm1(-h/inv)
 free=h-phi
 fall=inv*gravity*free
 outside=phi*(1.-.366*exp(-6.8*h))
 roll=c.curl*phi*(1.-exp(-6.*h))
 cross=sin(phase+4.91*e+4.7*h)
 at=pos+vel*(.75*phi)+(x*c.span+bias)*outside*speed
 at+=1j*(-y*c.up*lift*phi*speed+fall)
 at+=roll*complex(w+117.*cross,41.*cos(phase*.381+e*7.+4.*h))
 at+=free*complex(112.,21.)
 dz=(z+depth)*phi
 return view(at,dz),dz
def stream(t,j,c,count=42):
 delay=RAYS[j][4]
 a=1.113+delay;d=min(t,a+c.time-.068*delay/.065)
 if d-a<.001:return
 for e in np.linspace(a,d,count):
  u=(e-a)/(c.time-.068*delay/.065)
  p,z=move(t,float(e),j,c)
  yield p,z,u,t-e
def dark(t):return S(t,1.008,1.116)*(1.-S(t,2.222,2.718))
