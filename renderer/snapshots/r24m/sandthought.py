"""The tide under a white kitten. The two sung thoughts turn
into a sunset and a deep blue sky. Later they come back as lamps."""
from peepstage import *
from graphics import wave,walkingcat,dial
from props import raybursts
from sunlace import fade
from math import atan2
from functools import lru_cache
from typing import NamedTuple
class Figure(NamedTuple):
 centre:complex
 camera:float
 bust:Bust
 on_rail:float

T0SHOT=79.088
def study(t):
 u=t-T0SHOT
 # The sung 'qu' is looking left. Turn on the rest after 'xiang'.
 orient=S(u,.895,1.039)
 move=S(u,.993,1.656)
 glance=S(u,1.438,1.776)
 paw=breath(u,.807,1.038,1.31)
 ear=breath(u,.859,1.051,1.354)
 lift=breath(u,1.003,1.311,1.707)
 land=breath(u,1.484,1.747,2.082)
 tuck=breath(u,1.91,2.381,2.69)
 happy=S(u,1.987,2.304)
 wink=close(u,.761,.075,.041,.132)
 eyes=1.-max(wink,happy)
 depart=S(u,2.537,3.167)
 pos=keys(u,((-.4,.0,.0),(.616,.0,.0),(.897,-.061,.0),
       (1.372,.576,2.089),(1.811,1.,.0),(2.19,.939,.0),(2.721,.866,.0)))
 x=913.+64.*pos+8.*depart
 y=782.+12.*paw-21.*lift+9.*land+5.*tuck
 r=1.024
 pitch=-10.4-.89*move-5.1*glance+12.6*happy
 glance_x=-.747+1.686*orient-.216*glance
 yaw=-22.2-1.75*ear+43.1*move+3.3*glance-18.6*happy
 y+=651.*(1.-S(u,-.243,.453))+621.*depart
 roll=-5.6-4.45*paw+12.49*move-1.73*land-5.95*happy
 g=Look(yaw,pitch,roll,eyes,eyes,complex(glance_x,-.78+.62*lift-.16*glance),.312*happy,
        2.01*ear-3.1*lift,.92*ear+3.1415*land+2.71*lift,.91+tuck*.09,happy,.311-.69*lift)
 q=Bust(g,complex(6.8*pos,.0),1.,-.239-.364*land,.24*sin(3.79*u)+.68*lift,4.61,.835,8.01)
 return Figure(complex(x,y),r,q,tuck)

def actor(v,b):
 o=b.bust
 with v.at(*xy(b.centre),b.camera):
  z=o.center
  ink(v,shape((z.real-100.,84.),(-148.,175.,-164.,229.,-174.,367.),
      (166.,391.),(151.,219.,157.,175.,z.real+106.,85.),()),FUR,8.08)
  for s in (-1.,1.):
   v.curve([(89.*s,226.),(84.*s,241.,95.*s,303.,83.*s,336.),
           (79.*s,317.,76.*s,249.,89.*s,226.)],N)
  o.face(v)

class Sky(NamedTuple):
 z:complex
 x:float
 y:float
 angle:float
 hue:int
 opacity:float=1.

def thought(t,j):
 u=t-T0SHOT
 if not j:
  lift=S(t,80.902,81.721)
  spot=complex(406.+11.*sin(2.08*u+.11),361.-21.*sin(1.89*u+.18))
  sc=1.-lift
  z=complex(spot.real+81.*lift,spot.imag-184.*lift)
  return Sky(z,341.*sc,286.*sc,-5.+1.3*sin(u*1.6)+9.*lift,R,1.-S(t,80.976,81.491))
 grow=S(u,.92,1.622)
 x=1513.-13.*sin(2.62*u-.53)
 y=358.+18.*sin(2.793*u+1.248)
 size=S(t,81.638,82.349)
 return Sky(lerp(complex(x,y),1420.+526j,size),lerp(343.*grow,431.,size),
      lerp(291.*grow,431.,size),(3.81-2.21*grow)*(1.-size),N,1.-S(t,81.684,82.011))

def crescent(v,x,y,r,c):
 with v.at(x,y,r):
  v.curve([(-.17,-1.),(.4,-.942,.764,-.477,.77,.144),(.73,.817,.007,1.19,-.71,.893),
    (-.184,.879,.302,.518,.311,.081),(.316,-.48,.129,-.821,-.17,-1.)],c)

def text_and_tide(v,j,h,alpha,pin=True):
 if alpha<.002:return
 k=h.y*350./h.x
 with v.at(*xy(h.z),h.x/350.,h.angle):
  with fade(v,alpha):
   v.curve([(-293.,-93.),(-269.,-154.,-218.,-193.,-137.,-211.)],C,5.)
   v.dot(-102.,-218.,6.,C)
   if j:
    v.star(16.,-172.,21.,P)
    v.star(-18.,-144.,9.,C)
    v.star(188.,-121.,12.,C)
   elif pin:v.flower(29.,-155.,37.,C,R,-12.)
   with v.at():
    p=sk.Path();p.addOval(sk.Rect.MakeLTRB(-350.,-k,350.,k))
    v.clipshape(p)
    wave(v,v.t,174.,16.,481.,C,1.,34.,w=4.)
    wave(v,v.t,208.,13.,503.,C,.0,62.,w=2.)
    v.star(119.,140.,19.,C)
 stamp=thought(v.t,j) if j==0 and v.t<79.284 else h
 with v.at(*xy(stamp.z),stamp.x/350.,stamp.angle):
  v.sing('think',.0,9.,156.,C,'m900',1.084,j*3,j*3+3,how='bloom',a=alpha,amplitude=.6)

def dots(v,j,h):
 t=v.t
 for n in range(2):
  lag=(1.-n)*.061
  aim=S(t,79.09+lag,79.394+lag) if not j else S(t,80.302+lag,80.641+lag)
  a=aim*(1.-S(t,81.492-.627*(1.-j)+lag,81.924-.627*(1.-j)+lag))
  d=(-1. if j else 1.)
  x=h.z.real+d*h.x*(.357+.19*n)
  y=h.z.imag+h.y*(1.058+.132*n)+3.*sin(4.2*t+.55*n)
  v.dot(x,y,(18.4-8.22*n)*a,h.hue)

def sunshine(v):
 t=v.t
 u=t-76.744
 q=S(t,78.527,79.284)
 a=1.-S(t,78.763,79.003)
 h=thought(t,0)
 v.all(mix(P,C,S(t,78.501,79.027)))
 if h.x<.002:return
 x=lerp(960.,h.z.real,q)
 y=lerp(911.,h.z.imag,q)
 rad=932.*arrive(u,-.56,.88)
 w=lerp(rad,h.x,q);k=lerp(rad,h.y,q)
 with v.at(x,y,1.,h.angle*q):
  v.oval(.0,.0,2.*w,2.*k,R)
 if a>.001:
  # Keep the warm syllables on the sunlight until its last accent.
  with v.at(x,y,w/932.,h.angle*q,k/932.):
   v.c.translate(-960.,-911.)
   with fade(v,a):raybursts(v,960.,907.,711.,961.,39,C,u,12.,8.)
  with v.at(lerp(960.,x,.455),lerp(911.,y,.415),1.-.394*q,-3.71*q,1.-.344*q):
   v.c.translate(-960.,-911.)
   v.sing('warm',960.,340.,108.,C,'m700',1.21,0,3,how='bloom',a=a)
   v.sing('warm',964.,584.,281.,C,'m900',1.22,3,how='pop',a=a)
   v.star(1344.,488.,48.*fly(u,1.07,.4),C,a,33.*u)
 f=S(t,78.746,79.427)
 pose=complex(lerp(960.,x,.455),lerp(911.,y,.415))+complex(-409.*(1.-.394*q),-261.*(1.-.344*q))*turn(-3.71*q)
 point=lerp(pose,h.z+(29.-155j)*h.x*turn(h.angle)/350.,f)
 point+=complex(-16.,-36.)*sin(f*pi)
 v.flower(*xy(point),lerp(64.*w/932.*fly(u,1.48,.44),37.*h.x/350.,f),C,R,lerp(u*35.,132.,f),h.opacity)
 pulse=S(t,78.926,79.151)
 if pulse>0.:
  fresh=h._replace(z=complex(x,y),x=w,y=k,angle=h.angle*q)
  text_and_tide(v,0,fresh,h.opacity*pulse,False)
 if t<79.35:
  dy=277.*S(t,78.601,79.235)
  wave(v,u,894.+dy,31.,1052.,C,0.,99.)
  wave(v,u,923.+dy,14.,1131.,R,0.,68.,w=4.)
  walkingcat(v,630.+315.*u,1055.+dy,.72,u*315./(232.*.72),N,R,look=event(u,.17,1.88))
 dots(v,0,h)

def tide(v):
 t=v.t
 sunshine(v) if t<81.982 else v.all(C)
 h=thought(t,1)
 if h.x>.01:
  with v.at(*xy(h.z),1.,h.angle):v.oval(.0,.0,2.*h.x,2.*h.y,N)
  text_and_tide(v,1,h,h.opacity)
  dots(v,1,h)
  ring(v,t,h)
 if 78.715<t<82.424:actor(v,study(t))
 if t>82.014:lyrics(v,t)

def clock_phase(t):
 return keys(t,((82.18,-90.,.0),(82.374,-83.29,68.),(82.91,-21.83,136.),
     (83.236,34.,179.),(83.635,112.,182.),(83.788,137.,145.),
     (84.005,164.3,109.),(84.332,193.8,79.),(84.722,222.,62.),
     (84.982,360.+degrees(phase(complex(-184.,-228.))),.0)))

def seconds(v,t):
 a=clock_phase(t)
 arrive=S(t,82.013,82.421)
 slow=S(t,84.344,84.975)
 yellow=1.-S(t,84.638,85.022)
 # One tapered second hand. Its trailing edge records the recent turn
 # and closes as the end comes to rest. No copies of the flower pivot.
 r=lerp(324.,abs(complex(-184.,-228.)*431./500.),slow)*arrive
 if arrive>0.:
  old=clock_phase(t-.145)
  with v.at(.0,.0,1.,a):
   if a-old>1.7:
    tail=[pt(0.,0.,r*.971,(-a+old)*i/16.) for i in range(17)]
    v.poly([(.0,.0),*tail,(.0,.0)],R,.0,.121*arrive*yellow,True)
   v.curve([(-66.*arrive,.0),(-44.*arrive,-6.*arrive),(.33*r,-6.*arrive),
            (r,-3.42*arrive),(r,3.62*arrive),(.33*r,5.6*arrive),(-44.*arrive,6.21*arrive),()],R,0.,arrive*yellow)
  v.flower(.0,.0,47.3*arrive,R,C,a*.173,arrive*yellow)
  v.star(*pt(.0,.0,r,a),38.*arrive,R,1.,.26*a,1.037)

def ring(v,t,h):
 if h.x<=.03:return
 # Complete the crescent, then open its lit face into the clock.
 z=S(t,81.831,82.294)
 q=S(t,81.888,82.413)
 with v.at(*xy(h.z),h.x/350.,h.angle):
  m=lerp(94.-154j,.0j,z)
  tint=mix(P,C,z)
  radius=lerp(51.,409.*350./431.,q)
  with v.at():
   if z<.61:
    d=m-(.925+.38j)*radius*(.628+1.411*S(z,.0,.599))
    v.disc(*xy(d),radius,True)
   v.dot(*xy(m),radius,tint)
  if q>.12:
   dialink=S(t,82.034,82.42)
   with v.at(.0,.0,radius/409.):
    for i in range(60):
     a=-90.+6.*i
     j=i%5==0
     f=S(dialink,.0+.32*(i%15)/15.,.65+.35*(i%15)/15.)
     v.line(*pt(.0,.0,385.-(41. if j else 16.)*f,a),*pt(.0,.0,385.,a),
        N,(7.16 if j else 3.73)*f,f)
    v.dot(.0,.0,398.,N,dialink,2.49)
    seconds(v,t)

def lyrics(v,t,x=0.,opacity=1.,end=1.):
 v.sing('answer',290.+x,326,98,N,'m600',1.33,0,2,how='bloom',a=opacity)
 v.sing('answer',520.+x,516,172,[N,N,R,R],'m900',1.05,2,6,how='stamp',a=opacity)
 v.sing('answer',547.+x*.748,727.,116.,N,'m800',1.115,6,9,how='track',a=end)
