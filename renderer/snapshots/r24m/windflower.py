"""One flower passes through five compositions, from blowhole to cat paw.
All distances are in final screen coordinates. Epoch is the cut to sky.
"""
from paper import *
from indicate import keys,CUE,tip
from rideleg import place
from voyage_whale import Whale

T=3.03
def sailing(v,t):
 p=sat(t/T)
 x=1021-97*p
 y=709-37*sin(p*pi*1.6)-31*p
 stretch=1.145+.133*sin(p*pi)
 return Whale(v,x,y,stretch,.82*t+.06,8-24*S(p,0,1),-7-5*sin(p*pi),
               8-13*sc(p),1750,strength=.66)
def point(q,t):
 x,y,r,s=place(q,t)
 a=radians(r)
 u,w=tip(t)
 dx=(u-638)*s
 dy=(w-852)*s
 return x+dx*cos(a)-dy*sin(a),y+dx*sin(a)+dy*cos(a)

@lru_cache(None)
def swipe():
 return point(sailing(None,CUE),CUE)
@lru_cache(None)
def departure():
 from voyage import reach_pose
 def end(u):return np.array(reach_pose(u)[2])
 b=end(2.4)
 speed=(b-end(2.4-1e-5))*1e5
 return b,speed

def corner(u,card):
 x,y=card.point(-240,-263)
 return x+13*sin(u*3),y-13*cos(u*3.2)
ROUND=2.47
DOCK=3.026
def target(t):
 from voyage import card_pose
 age=t-T
 return complex(*corner(age,card_pose(age,age/3.1)))
@lru_cache(None)
def follow():
 from fingerlight import tangent
 def pos(t):return complex(*flightpath(t)[:2])
 return pos(ROUND),target(DOCK),tangent(pos,ROUND),tangent(target,DOCK),DOCK-ROUND
def tether(t):
 from fingerlight import START,END,center
 x,y,r,h=flightpath(t)
 if START<t<END:
  z=center(t)
  return z.real,z.imag,r,h
 if t>ROUND:
  # The petal turns with the arriving corner. Leave enough room
  # to decelerate before the border slips underneath the flower.
  z=target(t)
  if t<DOCK:
   from fingerlight import segment
   s=(t-ROUND)/(DOCK-ROUND)
   z=segment(t-ROUND,*follow())+(12.+1j)*16.*(s*(1.-s))**2
  return z.real,z.imag,r,h
 return x,y,r,h
def flightpath(t):
 # Approach the press along the radius of the third clockwise petal.
 x,y=swipe()
 b,d=departure()
 spin=keys(t,((-1.6,b[3],d[3]),(-.81,-95.,0.),(.06,-71.,37.),
             (.686,-57.,0.),(1.24,-68.,0.),(CUE,-60.,58.),(1.88,-12.,39.),
             (2.31,-5.1,-1.),(2.69,-6.,0.),(T,19.,48.)))
 r=keys(t,((-1.6,b[2],d[2]),(-.59,35.,0.),(.083,40.,2.),(.673,36.,-6.),
            (1.364,34.,0.),(CUE,33.12,0.),(1.563,37.29,4.),(1.873,35.,0.),(T,49.,0.)))
 tx,ty=pt(x,y,31.52,126-60+180)
 bx=keys(t,((-1.6,b[0],d[0]),(-1.19,561.,-258.),(-.70,468.,0.),(0.,612.,219.),
           (.63,691.,38.),(1.15,708.,174.),(CUE,tx,123.),(1.825,910.,523.),
           (2.16,1097.,441.),(2.64,1228.,53.),(2.83,1233.,-41.),(T,1157.,-219.)))
 by=keys(t,((-1.6,b[1],d[1]),(-1.16,244.,452.),(-.688,378.,0.),(0.,225.,-275.),
           (.578,132.,0.),(.99,155.,0.),(1.292,150.,-40.),(CUE,ty,-176.),
           (1.835,76.,0.),(2.182,154.,411.),(2.61,342.,309.),(2.82,399.,0.),(T,376.,-174.)))
 return bx,by,r,spin

def passing(v,u,near,clear):
 # Camera dips past two banks of cloud. The nearer bank carries the
 # exact sky of the next shot. Both move continuously through the field.
 if u<=-.757:return
 for j,color in enumerate((near,clear)):
  if not j:t=res(u,-.757,.052)
  else:t=res(u,-.622,.018)
  if not t:continue
  s=1.23+.49*t
  d=-497+569*t if not j else -752+887*t
  a=1710-2090*(.74*t+.26*t*t) if not j else 1732-2150*(.62*t+.38*t*t)
  with v.at(d,a,s,-4.1 if not j else -1.7):
   v.box(-708,77,3393,1576,color)
   for k,r in enumerate((276,197,251,210,236,303,217,322,218,241,315)):
    x=294*k-332
    y=79+r*.04+37*sin(1.2+k*1.95)
    v.dot(x,y,r,color)
def scatter(v,t,x,y):
 from fingerlight import START,accents,blossom,spray
 if START<t<1.945:
  flower=tether(t)
  accents(v,*flower,complex(x,y))
  blossom(v,*flower,t)
  spray(v,t)
 else:
  from voyage import blossom as coast
  coast(v,*tether(t),(x,y))
