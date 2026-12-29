"""A single five-petal barrette seated in the bob. The same pose is
visible at the day and night piers, on the turning print and in memory.
One rest shape is shaded by two different skies before projection."""
from paper import *
import backpleat as collar,waterside,wharf
from stagebody import matte
from relay import pool
import motion
from softstop26 import e
old=collar.sea_collars
def rosette(v,evening=False):
 # Slightly edge-on towards the water; set the crown high on the pin.
 with v.at(449.4,159.05,.896,9.7,1.):
  for i in (3,2,1,4,0):
   a=i*72.-8.
   with v.at(.9,2.18,1.,a):
    v.oval(.0,-20.,29.4,36.5,0xff0b1837,.773)
  for i in (3,2,1,4,0):
   a=i*72.-8.
   d=.48+.48*cos(radians(a+55.))
   with v.at(.0,.0,1.,a):
    x=(.0,-.2,1.1,-.74,.48)[i]
    y=(.92,-.6,-.12,-.27,.16)[i]
    with v.at(x,y,1.,(.0,-2.5,.4,-.2,1.1)[i]):
     v.curve([(-.1,2.1),(-5.,-3.,-14.9,-10.,-15.59,-22.2),
        (-15.87,-40.6,12.4,-42.84,15.1,-24.4),(16.2,-13.4,5.77,-5.,-.1,2.1),()],
        mix(0xfff54331,0xffff6245,.156+.715*d))
     v.curve([(-1.,-5.),(-10.2,-10.,-10.8,-15.,-11.58,-22.82),
         (-9.5,-15.1,-1.56,-12.2,5.1,-9.19),(2.,-7.),()],0xffc62925,0.,.557-.181*d)
     v.curve([(-14.2,-23.2),(-14.3,-35.4,2.,-40.,11.,-29.23),
         (.0,-36.72,-9.65,-33.2,-14.2,-23.2),()],
         0xffe8eaff if evening else 0xffffd791,0.,.16+.68*d)
  v.oval(1.4,1.57,20.8,19.1,0xffac3227,.639)
  v.oval(.0,.0,20.34,18.43,C)
  v.curve([(-4.9,6.),(.1,8.1,6.,6.15,9.14,-.24),(8.65,7.18,1.,10.,-4.9,6.),()],
     0xffffc375,0.,.807)
  v.dot(-3.7,-3.7,3.18,WH)
def seated(v,img,dusk=False):
 v.c.drawImage(img,.0,.0)
 # Fill the hair behind the clasp and continue the broken reflection.
 v.curve([(414.,139.),(432.,132.,430.,118.,451.,119.),
    (479.,113.,491.,144.,490.,164.),(486.,181.,470.,210.,454.,200.),
    (438.,195.,428.,201.,416.,185.),(412.,173.,412.,151.,414.,139.),()],0xff152645)
 v.curve([(422.,137.),(434.,118.,444.,108.,464.,100.),
    (455.,116.,446.,126.,445.,139.),()],0xff152645)
 v.curve([(423.26,140.),(424.12,128.4,434.7,118.48,450.6,109.4),
    (438.9,119.,434.3,126.1,433.,143.),()],C)
 rosette(v,dusk)
 # Just the tip of a lock in front of the far lobe.
 v.curve([(416.9,117.4),(411.9,138.1,413.8,148.,427.,157.),
     (419.,154.,415.,150.,412.2,141.7),(413.,130.,416.9,117.4),()],N)
@lru_cache(4)
def versions(style=0):
 if style not in (0,3):return old(style)
 return matte(old(style),lambda v,img:seated(v,img,style==3))
def install():
 if getattr(collar,'_seapin',False):return
 collar._seapin=True
 collar.sea_collars=versions
 waterside.bare.cache_clear()
 waterside.body.cache_clear()
 motion._rig.cache_clear()
 import voyage_photos
 voyage_photos.memory.cache_clear()
