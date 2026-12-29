"""New sockets for the frontal 'dawn' pose. The outside of each eye and
the three catchlights were measured in the new drawing, not the discarded turn.
The second phrase in the intro belongs to the fingers rather than another nod.
"""
from paper import *
from acting_curves import Curve as K,axes
from motion_eyes import _ribbon
from acting_eyes import cubic,light
from acting_ink import oval
NAVY=0xff152544
PEARL=0xfffcecd9
SOFT=0xfffcecda
RED=0xfffa543b
LIGHT=0xfffff6e8

# First look picks up the last bird, then the audience. She keeps the open
# eye on the viewer through the lift. The two lids never blink again together.
LINES=axes(7.34,-6.71,-1.78,8.501,-6.03,-1.98,8.597,-2.53,-.06,
  8.924,-2.3,.4,9.019,.12,.09,9.322,.31,-.51,10.833,.19,-.43,
  11.737,.06,-.11,11.914,-1.87,9.26,12.115,-1.48,9.12,12.223,.16,.21,
  12.851,.07,-.04,13.487,.88,-.24,14.14,.63,-.57,14.302,1.47,-.48,14.527,1.32,-.25,14.744,.0,.0,16.1,.0,.0)
WINK=K(13.031,.0,13.142,.27,13.245,.933,13.295,1.,14.148,1.)
BLINK=K(8.918,.0,8.967,.364,9.013,1.,9.042,1.,9.11,.41,9.194,.0)
MIRTH=K(7.33,.0,8.416,.17,8.866,.22,9.156,.27,9.506,1.,9.901,.868,
         10.817,.811,11.715,.754,12.115,.512,12.322,.77,
         12.601,.883,13.041,.628,13.316,.724,13.83,.59)
GLOW=K(7.432,.13,8.321,.0,9.053,.0,9.417,.91,9.985,.0,11.74,.0,
       12.108,.0,12.505,.627,13.066,.0,13.707,.22,14.202,.34,14.3525,1.,14.526,.625,14.734,.0)
OPEN=((469.2,406.2,435.2,383.2,503.5,318.6,548.4,368.7),
      (717.,366.9,745.3,337.7,660.8,290.7,633.1,357.4))
SHUT=((446.,400.8,465.8,374.,520.3,365.4,544.9,385.5),
      (731.4,360.4,711.,341.2,661.2,340.6,636.9,365.8))
BASE=((469.,405.8,492.,416.9,514.87,403.5,541.9,397.5),
      (717.,366.9,702.7,379.4,679.3,380.13,649.2,381.7))
PUPIL=((506.2,374.93,31.08,35.51,-19.8),(671.75,349.73,28.9,33.51,-12.4))
SPOTS=(((492.32,364.12,7.78,9.6,38.),(521.82,376.1,5.46,5.71,-6.2),(512.36,393.6,12.08,8.26,-8.)),
       ((660.12,337.24,7.83,9.46,39.2),(685.11,352.7,5.72,5.78,-8.),(673.39,368.4,11.68,8.23,-6.)))
def under(v):
 # Renew each fine stroke from an intact section of its root. Only the
 # eyelid region is cleared. The two eyebrows remain continuous.
 v.curve([(431.5,344.),(442.,338.,457.,321.,467.,318.),
  (510.,307.,529.,313.,545.,338.),(556.,344.,563.,358.,562.,371.),
  (551.,407.,535.,411.,511.,418.),(492.,425.,475.,425.,462.,416.),
  (449.,406.,433.,396.,424.,374.),(418.5,350.,427.,351.,431.5,344.),()],PEARL)
 v.curve([(605.,364.),(614.,343.),(630.,292.),(654.,281.,683.,279.,708.,294.),
  (717.,297.,734.,319.,736.,331.),(746.,352.,741.,368.,712.,382.),
  (681.,392.,657.,389.,621.,384.),(606.,374.),()],PEARL)
 v.curve([(456.8,312.),(464.,326.,474.,335.,483.,339.),
        (473.,330.,466.,321.,462.8,312.)],NAVY)
 v.curve([(497.5,309.),(504.,317.,513.,322.,518.,324.),
           (511.,320.,504.,314.,499.6,309.)],NAVY)
 v.curve([(505.5,306.),(516.,322.,531.,333.,542.4,337.),
   (529.,328.,522.,319.,514.,306.)],NAVY)
 v.curve([(431.05,336.),(435.,349.,440.,353.,445.9,356.4),
           (440.8,350.8,439.,345.,436.7,336.)],NAVY)
 v.curve([(418.,343.),(420.,357.,423.,367.,434.,371.),
           (430.,364.,425.,356.,423.4,343.)],NAVY)
 v.curve([(639.,281.),(641.,301.,639.,312.,632.,326.),
        (642.,314.,645.,299.,643.,281.)],NAVY)
 v.curve([(596.,323.),(604.,332.,611.,339.,622.,337.),
   (610.,360.),(602.,368.),(592.,371.),(600.,350.,598.5,339.,596.,323.)],PEARL)
 v.curve([(595.,323.),(604.,333.,615.,336.,629.,339.),
   (620.,339.,607.,339.,596.,330.)],NAVY)
 v.curve([(621.2,283.),(623.,317.,623.,345.,609.3,365.2),
           (628.9,348.,635.,311.,631.6,283.)],NAVY)
 v.curve([(680.9,278.),(685.,294.,682.,299.,678.,306.),
           (685.,301.,690.,292.,687.3,278.)],NAVY)
 v.curve([(705.8,287.),(711.,297.,718.,305.,722.,318.),
           (721.,307.,715.,297.,711.2,287.)],NAVY)
CLOSED=0
def eye(v,t,j,settling=False):
 c=v.c
 close=max(BLINK(t-.0057*j),WINK(t) if j==CLOSED else .0)
 squint=.103*(MIRTH(t)-.68)+.054*WINK(t)
 a=lerp(squint*.63,1.,close)
 b=lerp(squint*.86,1.,close**1.34)
 o=tuple(lerp(x,y,a)for x,y in zip(OPEN[j],SHUT[j]))
 f=tuple(lerp(x,y,b)for x,y in zip(BASE[j],SHUT[j]))
 k=S(close,.615,.881) if settling else S(close,.646,.944)
 f=tuple(lerp(x,y,k) for x,y in zip(f,o))
 width=13.91 if not j else 12.65
 sign=1-2*j
 if close<(.883 if settling else .953):
  pad=1.34*(S(close,.869,.677) if settling else S(close,.946,.69))
  gate=shape((o[0],o[1]-pad),(o[2],o[3]-pad,o[4],o[5]-pad,o[6],o[7]-pad),
             tuple(f[6:]),(*f[4:6],*f[2:4],*f[0:2]),())
  with v.at():
   v.clipshape(gate)
   x,y,rx,ry,tilt=PUPIL[j]
   dx=LINES[0](t)*(.97+.04*j)-.329*sign*close
   dy=LINES[1](t)-.075*ry*close
   hi=GLOW(t);g=1.+hi*.033+.012*close
   oval(c,x+dx,y+dy,rx*g,ry*g,tilt,NAVY)
   for i,(p,q,sw,sh,r) in enumerate(SPOTS[j]):
    mx=p+.856*dx;my=q+.913*dy
    amp=g*(1.+.075*hi*(i==0))*S(close,.847,.532)
    oval(c,mx,my,sw*amp,sh*amp,r,LIGHT)
    if not i:light(c,mx,my,sh*1.17*hi*amp,9.81)
  l=(S(close,.791,.541) if settling else S(close,.945,.774))*2.43
  if l>.01:
   x0,y0=cubic(f,.301)
   x1,y1=cubic(f,.54)
   x2,y2=cubic(f,.711)
   xe,ye=cubic(f,.986)
   v.curve([(x0,y0+.28*l),(x1,y1-.684*l,x2,y2-.62*l,xe,ye),
     (x2,y2+.46*l,x1,y1+.69*l,x0,y0+.28*l)],NAVY)
   for u in (.068,.179,.303):
    x,y=cubic(f,u)
    v.curve([(x,y),(x-1.6*sign*l,y+.08*l,x-sign*l*2.09,y+1.46*l),
     (x-1.1*sign*l,y+1.1*l,x+1.13*sign*l,y+.3*l)],NAVY)
 _ribbon(c,o,width*(1.-.141*close),3,1.,close)

def smile(v,t):
 # Settle the jaw before the wink. The teeth slide behind the upper
 # edge, leaving a single stroke before the dials reach her cheek.
 u=S(t,12.734,13.124)
 k=MIRTH(t)
 v.oval(611.,423.,19.,40.,PEARL)
 v.curve([(608.7,412.9),(609.9,417.,614.1,419.3,612.1,424.3),
          (612.2,421.,606.4,418.,608.7,412.9)],NAVY)
 with v.at(614.8,463.4,1.,-10.55):
  v.oval(1.,19.,126.,89.,PEARL)
  w=lerp(39.4+7.5*k,30.24,u)
  h=24.3+29.9*k
  f=1.6+3.4*k
  with v.at(-.736*u,lerp(6.68-6.82*k,10.13,u),w/47.,3.3212*u,1.):
   def ribbon(before,after):
    return shape(*(tuple(lerp(x,y,u)for x,y in zip(a,b))for a,b in zip(before,after)),())
   lip=ribbon([(-47.,.23),(-44.,-5.,-14.,-8.8,5.,-7.81),
     (22.,-7.68,46.,-4.6,48.,.13),(48.8,.26*h,27.,h,4.,h),
     (-17.,h,-41.2,.61*h,-47.,.23)],
    [(-47.,-.24),(-28.,6.1,-14.,7.47,1.,7.47),
     (16.,7.47,35.,4.1,48.,-.44),(40.21,3.97,24.41,11.85,1.,11.85),
     (-21.84,11.85,-40.76,4.71,-47.,-.24)])
   v.path(lip,NAVY)
   if u>=.992:return
   with v.at():
    inside=ribbon([(-45.25,.28),(46.21,.19),(46.8,.26*h,26.,h-1.61,4.,h-1.61),
     (-16.,h-1.61,-39.65,.61*h,-45.25,.28)],
    [(-35.,3.3),(35.,3.3),(34.,6.,19.,9.06,1.,9.06),
     (-16.,9.06,-32.,5.75,-35.,3.3)])
    tooth=ribbon([(-36.6,.356),(-28.,-5.2,16.,-8.68,38.,-.84),
      (33.,2.83,21.,f+.47,7.,f+.37),(-23.,f+.3,-33.,3.64,-36.6,.356)],
      [(-17.,6.9),(-14.,8.7,12.,10.2,17.,6.9),
       (15.,8.15,10.,8.71,5.,8.71),(-11.,8.71,-16.,7.92,-17.,6.9)])
    r=1.-S(u,.128,.645)
    if r>=1.:v.path(tooth,LIGHT)
    elif r>.001:
     cy=lerp(-1.84,8.14,u)
     with v.at(.0,cy,.628+.372*r,0.,r):
      v.c.translate(.0,-cy)
      v.path(tooth,LIGHT)
    if u>0.:v.clipshape(lip)
    v.clipshape(inside)
    top=lerp(f+2.57+h*.041,12.09,u)
    v.curve([(-48.,top+18.),(-32.,top-5.1,0.,top+1.12,20.,top-1.7),
         (36.3,top-2.8,41.,top+4.8,43.,top+12.05),(47.,h+2.),(-50.,h+2.),()],RED)
def expression(v,t):
 under(v)
 for j in range(2):eye(v,t,j,t>12.734)
 smile(v,t)
