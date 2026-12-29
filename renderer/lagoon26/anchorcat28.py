"""The passenger with the red scarf opens one eye, then spots the light.
Sclera and iris are clipped by one pair of moving lids so the pupil never
folds into a stripe. The first smile is held as the glass opens.
"""
from paper import *
from relay import pool,ray
from softstop26 import e
import gait, seawall28 as street
from dataclasses import dataclass
@dataclass(frozen=True)
class Moment:
 begin:float=4.413
 end:float=4.587
 slant:float=1.32
 grin:float=1.54
 chin:float=.516
 fan:float=2.36
 ivory:float=.949
 size:float=1.022
lift=Moment()
def eye(v,k,d,pose):
 t=v.t
 g=e(t,5.667,5.835,6.103)
 p=pose.fan*e(t,4.46,4.648,4.894)+13.17*g+2.62*e(t,6.026,6.17,6.344)
 a=S(t,5.745,6.004)*(1.-S(t,6.588,7.153))
 # The farther ear stays with the hull of the head. The nearer one
 # turns first, showing a sliver of the inside to the morning light.
 v.curve([(-47,-3),(-56,-31,-54-p*.36,-63+p,-50-p*.54,-68+p),(-44-p*.52,-70+p,-13,-48,-6,-37),
     (11,-36,31,-61,39,-63),(46,-61,47,-30,47,-14),
     (56,-5,55,1,61,9),(60,21,49,24,42,30),
     (25,49,-24,47,-43,28),(-54,16,-54,10,-47,-3),()],N)
 v.oval(0,-2,109,86,N)
 v.curve([(-46.-p*.44,-57.+p),(-42.-p*.37,-57.+p,-27.,-43.,-21.,-41.),(-31.,-37.,-39.,-31.,-43.,-26.),
       (-46.,-35.,-47.-p*.44,-52.+p,-46.-p*.44,-57.+p)],0xff6776a0,0.,(.319+.339*g)*d)
 v.curve([(19.,-41.),(25.,-47.,36.,-54.,37.1,-54.),(40.,-53.,41.,-39.,40.,-31.),
       (33.,-36.,25.,-39.,19.,-41.),()],0xffbcb9b2,0.,.418*d)
 x=27.84;y=-.661*a
 lead=e(t,5.595,6.119,6.751)
 size=pose.size
 xx=x+1.18+.94*lead
 yy=y-.274-.897*a
 # A soft upward arc winds down into the lower lid, then the
 # flash in the wheelhouse passes through her pupils.
 edge=8.1*size
 left=(x-edge,y+1.064-k*1.31)
 right=(x+edge,y+.87-k*1.147)
 lo=lerp(-4.14,11.76,k)
 hi=lerp(-4.14,-11.858,k)
 open=shape(left,(x-edge-.31*k,y+hi,x+edge+.12*k,y+hi+.19,*right),
  (x+edge+.14*k,y+lo,x-edge-.07*k,y+lo-.08,*left),())
 lid=S(k,.042,.313)
 if k>.016:
  with v.at():
   v.clipshape(open)
   v.all(C)
   v.oval(xx,yy,10.17,11.797,N)
   v.dot(xx-1.836,yy-2.616,1.803,C,lid*pose.ivory)
   v.dot(xx+1.487,yy+2.876,1.15,0xff9acfff,lid*.883)
   q=e(t,5.903,6.062,6.357)
   if q>.001:
    pool(v,xx-1.96,yy-1.89,7.61,7.22,P,.691*q)
    v.star(xx-1.537,yy-2.33,4.313*q,0xfffff8ce,q,-8.)
 if lid<.999:
  v.curve([left,(x-6.13,y-3.48,x+3.28,y-3.24,*right)],C,3.027,1.-lid)
 v.oval(58.,7.,11.+.43*d,9.,R)
 v.dot(57.6,5.4,1.29,C,d*.654)
 v.curve([(37.,15.5),(45.,12.2,57.,12.,68.,13.),(61.,12.,45.,15.,37.,15.5)],N,1.91)
 v.curve([(37.,19.1),(47.,18.,60.,20.,65.,23.4),(52.,20.,44.,20.,37.,19.1)],N,1.83)
 for i in (0,1):v.line(14.+i*4.2,10.,12.5+i*4.2,13.8,0xffff9268,1.67,d*(.218+.643*a))
 q=S(t,4.221,4.36)*(1.-S(t,6.872,7.342))
 smile=(.561+.439*a)*pose.chin*q
 if smile>.007:
  s=pose.grin
  v.curve([(41.,23.+s),(44.,23.+1.9*s,48.6,23.+1.58*s,51.1,20.9),(48.12,25.+1.69*s,43.74,24.77+1.72*s,41.,23.+s)],0xffffd19c,a=smile)
  v.curve([(40.,16.4),(44.04,15.49,47.,15.2,54.8,15.61),(47.,16.11,41.49,16.069,40.,16.4)],0xffb2def9,1.18,smile*.81)
def actor(v,x,y,r,phase):
 t=v.t
 light=S(t,4.119,4.619)*.927
 opened=S(t,lift.begin,lift.end)*(1.-e(t,5.401,5.477,5.611))
 gait.draw(v,r,phase,N,R,opened,face=lambda p,k:eye(p,k,light,lift))
 street.cat.loose(v,r,phase,light)
 return r
def install():
 street.install()
 street.actor=actor
