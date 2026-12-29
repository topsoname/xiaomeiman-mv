"""A little visitor at the right edge of the sea wall."""
from paper import *
from acting_curves import Curve as K
from dataclasses import replace
import gait

def look(v,s,a,g,eyeopen):
 # Perspective turn. Cover the farther cheek before it meets the silhouette.
 e=8.*event((v.t+.21)%2.51,1.19,.233)+g
 m=1.-s
 v.curve([(-47,-3),(-56,-31,-54,-63+e,-50,-68+e),(-44,-70+e,-13,-48,-6,-37),
    (11,-36,31+8.*m,-61-3.*m,39+9.*m,-63-4.*m),
    (46+9.*m,-61-3.*m,47+9.*m,-30,47+3.*m,-14),
    (56,-5,55,1,61-9.*m,9),(60-8.*m,21,49-2.*m,24,42,30),
    (25,49,-24,47,-43,28),(-54,16,-54,10,-47,-3),()],N)
 v.oval(0,-2,109,86,N)
 k=1.-S(s,.213,.603)
 z=1.+.469*m
 for far in (0,1):
  extra=k if far else 1.
  if extra<.012:continue
  x=(23.+24.*sin(min(1.,s/.626)*pi*.5)) if far else lerp(-23.,27.,s)
  y=-3.72*m
  with v.at(x,y,extra*z,.0,z):
   lid=S(eyeopen,.154,.352)
   if lid>.001:
    # Carry the pupils into the blink. A fine catchlight picks up the sea.
    v.oval(0.,.0,12.91,15.1*eyeopen,C,lid)
    with v.at(1.18+a*.986,-.61-.518*m,1.,.0,eyeopen):
     v.oval(.0,.0,6.31+.922*m,7.32+1.04*m,N,lid)
     v.dot(-1.05,-1.45,1.023,C,lid*m)
   if lid<1.:v.curve([(-6.7,1.),(-3.,-3.,1.,-3.,6.7,1.)],C,2.84,1.-lid)
  for j in range(2):
   side=1 if far else -1
   x0=-side*(2.1-j*4.45)
   v.line(x0-1.63,9.61,x0+.18,13.01,0xffff916e,1.84,k)
 h=58.*s
 v.oval(h,7.,11.+.61*m,9.,R)
 if k>.01:
  with v.at(h,11.,k,.0,1.):
   v.curve([(-8.,3.),(-5.,6.,-1.,4.,.0,.0),(3.,5.,5.,5.,8.,3.)],C,2.24,k)
  for k1 in (.0,1.):v.line(-37.,9.+6.*k1,-72.+4.*k1,3.+18.*k1,N,2.89,k)
 v.line(38.,16.-6.*m,64.+11.*m,13.-9.*m,N,2.8)
 v.line(37.,18.-3.*m,62.+8.*m,23.-2.*m,N,2.8)

def cue(t):
 # A planted paw stops first. The neck reaches a little farther.
 # Advance the gait only by the distance travelled along the sill.
 h=1002.;z=1.011
 start=18.108
 k=S(t,start,18.917)
 n=(t-19.529)
 speed=355.
 base=58.1
 ph=.913
 distance=-base*z-131.*(1.-k)
 if n>0.:
  r=.611
  u=min(n/r,1.)
  distance+=speed*(r*(u**3-.5*u**4)+max(.0,n-r))
 gaitphase=(distance+base*z)/(232.*z)+ph
 nod=.52*event(t,21.375,1.07)+2.1*S(t,22.232,23.1)
 r=gait.pose(distance,h,z,gaitphase,look=nod)
 he=K(18.062,.0,18.346,.418,18.55,.591,18.933,1.,19.261,.851,19.51,.928,19.693,.718,20.074,.0)(t)
 phi=K(18.172,-3.,18.543,4.62,18.934,19.,19.28,15.3,19.506,15.3,19.983,-2.3,20.315,.0)(t)
 yaw=lerp(.067,1.,S(t,19.441,19.991))
 g=11.2*event(t,19.087,.296)
 peep=1.-S(t,19.635,20.241)
 x,y=r.head
 r=replace(r,head=(x+(base-35.)*he,y-7.*he-14.*S(t,18.519,18.942)*peep),turn=r.turn+phi)
 blink=1.-max(event(t,19.326,.195),event(t,21.976,.171))
 eyes=K(18.343,.09,18.78,-.38,19.201,-.292,19.462,1.,19.961,.0)(t)
 return r,gaitphase,(yaw,eyes,g),blink

def visitor(v,t):
 r,phase,face,blink=cue(t)
 x=r.origin[0]
 with v.at(1920.,.0,-1.,.0,1.):
  v.oval(x+22.,1008.,243.,13.5,N,.103)
  for p in r.paws:
   a=S(p.lift,29.,.0)
   v.oval(p.contact[0]+4.7,1003.9,43.2-5.4*a,6.7+2.63*a,N,.369*a)
  gait.draw(v,r,phase,N,R,blink,face=lambda v,e:look(v,*face,e))
