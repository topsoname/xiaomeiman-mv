"""One light holds the previous six photographs before making the seventh."""
from cabinet import *

LAMP=complex(589.,237.5)
CEN=complex(CX,CY)
THETA=degrees(phase(LAMP-CEN))
R0=abs(LAMP-CEN)
TRACK=351.
END_RING=187.5125
def dive(t):
 x=lerp(967.,CX,S(t,SHRINK,185.87))
 rad=keys(t,((SHRINK,1260.,0.),(185.695,903.,-4484.),(185.794,546.,-3039.),
             (185.883,362.,-1343.),(186.014,306.,0.)))
 return x,CY,rad
def orbit(t):
 return keys(t,((185.911,0.,0.),(186.28,-25.,-184.),(186.72,-139.,-238.),
                (187.117,-238.,-335.),(187.374,-337.,-261.),(END_RING,-360.,0.)))
def beacon(v,t,r=TRACK):
 if t<=185.615:return
 k=S(t,185.672,185.85)
 a=orbit(t)
 b=event(t,185.73,.228)
 z=event(t,186.12,.304)
 hit=event(t,186.96,.299)
 hi=event(t,187.363,.299)
 c=CEN+lerp(R0,r,S(t,185.753,185.978))*turn(THETA+a)
 if a:
  v.arc(CX,CY,r,THETA,a,P,9.+4.26*hi)
 for j in range(1,7):
  gap=360.*j/7
  travel=-a-gap
  if travel<3.:break
  x,y=pt(CX,CY,r,THETA-gap)
  lit=fly(travel,3.,34.,1.33)
  flash=event(travel,2.,51.)
  v.dot(x,y,13.*lit,N)
  v.star(x,y,(18.+11.*flash)*lit,C,1.,travel*.17)
 v.dot(*xy(c),9.84+4.3*k,mix(R_ON_SKY,P,k))
 # The bright tip becomes a separate star, large enough to take the light
 # from the lamp while it crosses the cream ring.
 e=(35.+22.*b+14.*z+20.*hit+37.*hi)*k
 if t<185.968:v.star(*xy(c),e*1.09,N,event(t,185.743,.225)*.72,31.*sin(phase(c-CEN))+.36*a)
 v.star(*xy(c),e,P,1.,31.*sin(phase(c-CEN))+.36*a)
def aperture(v,t,x,y,r):
 opening=1.-S(t,186.444,186.954)
 rad=335.*opening
 if opening>0.:
  with v.at():
   v.disc(0.,0.,r)
   if opening<1.:
    v.clipshape(polygon([pt(0.,0.,rad,45*i+45*opening)for i in range(8)]))
   with v.at(-x,-y):
    exposure(v,t)
    if t<185.791:sign(v,t)
 if 186.444<t<187.192:
  # The extended side of each leaf stops exactly at the lens seat.
  with v.at():
   v.disc(0.,0.,r)
   op=event(t,186.444,.748)
   for j in range(8):
    b=45*j+45.*opening
    p=pt(0.,0.,rad,b)
    v.line(*p,*pt(*p,r,b-67.5),C,3.37,.694*op)
def housing(v,t,r):
 u=S(t,185.784,185.984)
 w=463.+4.*(sqrt(r)-sqrt(306.))
 v.dot(0.,0.,r,C,.988*S(t,185.624,185.82),5.37)
 if u:
  with v.at():
   v.disc(0.,0.,r,True)
   a=-14.6*(t-185.957)
   v.dot(0.,0.,w,C,.94*u,3.87)
   v.dot(0.,0.,w-65.,C,u,7.71)
   dial(v,0.,0.,w-12.,a,C,1.28,60,alpha=u)

@lru_cache(maxsize=1)
def detachment():
 # Transfer centre and velocity at the instant the ear tosses the pin.
 h=.0001
 def pose(t):
  f,r,q=portrait(t)
  return pinned(f,q)
 head=pose(PIN)
 vel=tuple((x-y)*.5/h for x,y in zip(pose(PIN+h),pose(PIN-h)))
 return head,vel
def blossom(t):
 (s,r,a),(v,w,spin)=detachment()
 x=keys(t,((PIN,s.real,v.real),(186.444,528.,0.),(186.757,669.,199.),(187.21,CX,0.)))
 y=keys(t,((PIN,s.imag,v.imag),(186.448,280.,0.),(186.757,501.,372.),(187.207,CY,0.)))
 r=keys(t,((PIN,r,w),(186.58,67.,51.),(186.978,127.,246.),(187.105,168.,0.),
           (187.263,146.,0.),(187.527,157.,0.)))
 a=keys(t,((PIN,a,spin),(186.391,154.,0.),(186.728,201.,221.),(187.4,266.,94.),(187.702,277.,0.)))
 return complex(x,y),r,a
def development(v,t):
 if t<PIN:return
 pos,r,a=blossom(t)
 exp=S(t,186.816,187.101)
 if t<186.673:
  # The rim lifts from the ear and the blossom opens toward the viewer.
  from sorrel import paint,station
  f,_,q=portrait(PIN)
  bank,tilt,roll=station(q)[1]
  weight=1.-S(t,PIN,186.673)
  axes=bank+a-roll,tilt*weight,a
  paint(v,pos,r,axes,wear=weight)
  return
 if exp<1.:
  v.flower(*xy(pos),r,kitlook.ACC,kitlook.GLOW,a)
 if exp>0.:
  with v.at(*xy(pos)):
   if exp<1.:v.disc(0.,0.,r*(1.-exp)*1.018,True)
   v.flower(0.,0.,r,C,R,a)
 f=event(t,186.842,.466)
 if f:
  for i in range(5):
   v.arc(*xy(pos),r*(1.21+.282*exp),a+i*72.-91.,38.*f,P,4.42,f)
def titles(v,t,a=1.):
 v.sing('halo',1489,379,110,C,'m650',1.15,0,3,how='bloom',lead=(.089,.139,.145),a=a)
 v.sing('halo',1492,600,212,P,'m900',1.12,3,5,how='rise',lead=(.21,.207),amplitude=.693,a=a)
def night(v,t):
 v.all(N)
 x,y,r=dive(t)
 with v.at(x,y):
  aperture(v,t,x,y,r)
  housing(v,t,r)
 beacon(v,t)
 development(v,t)
 titles(v,t)
