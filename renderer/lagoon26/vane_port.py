"""Morning on the reverse of the photograph.
The small exposure is live through the first turn, then held in its own plane.
Nothing is written into the album's numbered negatives.
"""
from graphics import *
from relay import pool,tint
from vane_flight import stroke,push,AMBER,ICE,RIM
from indicate import xy
import tender,voyage,pounce,vane_calico,vane_wake
START=175.355
STOP=181.666
RIVER=0xff3e68cb
MIST=0xffedf8ff
DEW=0xfffef9ed
GOLD=0xffffcc70
def background(v,t):
 w=S(t,-.25,.377)*(1.-S(t,2.547,2.893))
 if w<.002:return
 z=pounce.action(t)
 # A very distant shelf rolls past under the words. No second horizon.
 pool(v,1382.,474.+z.mass.imag*.82,779.,724.,C,.409*w)
 pool(v,1475.,421.+z.mass.imag*.7,451.,508.,RIM,.174*w)
 with v.at(.0,13.*sin(t*1.51)):
  shelf=sk.Path()
  for j,(x,y,r) in enumerate(((-312.,995.,192.),(-53.,1032.,198.),(226.,1113.,159.),
      (1411.,1101.,144.),(1652.,1071.,166.),(1952.,1042.,211.),(2211.,1136.,177.))):
   z=63.*t-48.
   shelf.addCircle(x+z,y,r)
  v.path(shelf,WH,0,.163*w)
  v.curve([(-4.,1079.),(107.,944.,317.,927.,457.,1026.),(586.,947.,844.,985.,905.,1105.),
           (1228.,1011.,1423.,1025.,1545.,1049.),(1675.,954.,1786.,899.,1953.,943.),
           (1969.,1199.),(-36.,1199.),()],WH,a=.254*w)
def outside(v,t):
 # Short soft contact in the local axes of the print.
 k=1.-S(v.t,181.417,181.64)
 d=9.+6.*push(t,.62,1.747,2.553)-4.*push(t,2.493,2.621,2.918)
 v.sq(-.32*d,1.71*d,487.,547.,0xff7299be,10.,.081*k)
 v.sq(-.21*d,d,483.,542.,0xff52769e,6.,.123*k)
 v.sq(-1.3,3.8,480.,540.,0xff8096a9,4.,.458*k)
 v.sq(.0,.0,480.,540.,C,3.5)
 v.sq(.0,.0,480.,540.,N,3.5,1.,3.15)
 v.line(-234.,-265.,232.,-265.,WH,2.4,.832*k)
 v.line(-232.,265.,232.,265.,0xfff1deb9,2.44,.539*k)
def hills(v,t):
 # Far peninsula and one low ridge behind the lighthouse, rising
 # towards the edge of the frame. Keep the centre clear for the jump.
 v.curve([(-229.,17.),(-191.,13.,-176.,15.,-145.,24.),
          (-109.,21.,-74.,40.,-39.,44.),(9.,43.,44.,48.,86.,46.),
          (166.,42.,175.,18.,236.,21.),(236.,57.),(-229.,57.),()],0xffa1c6e7)
 v.curve([(-227.,29.),(-173.,22.,-149.,35.,-118.,38.),
          (-99.,36.,-67.,43.,-52.,47.),(-225.,51.),()],0xff7ca7d5)
 v.curve([(229.,31.),(201.,30.,182.,41.,153.,45.),(237.,53.),()],0xff92b0d6)
 v.line(-176.,38.,-148.,38.,MIST,1.2,.486)
 for i in range(5):
  x=-166.+i*7.76
  h=(4.,7.,5.,4.,3.)[i]
  v.box(x,44.-h,6.2,h,DEW,.0,.733)
  v.line(x,44.-h,x+5.,44.-h,0xffcc7771,1.1,.84)
def summer(v,t,gold):
 stroke(v,(0.,-249.),(0.,49.),[0xffa7cff2,0xffbddffa,0xffebeddc],[0.,.658,1.])
 pool(v,94.,-80.,179.,207.,C,.657)
 v.dot(94.,-113.,109.,C,.233)
 v.dot(94.,-113.,105.,P if gold else R)
 with v.at():
  v.disc(94.,-113.,104.92)
  stroke(v,(89.,-223.),(109.,-21.),
      [tint(RIM,.409),tint(P,.0),tint(0xffff9355,.437)],[.0,.42,1.])
 v.arc(94.,-113.,102.1,202.,81.,C,1.79,.53)
 for x,y,width in ((-136.+9.*t,-134.,144.),(166.+3.*t,-49.,128.)):
  cloud(v,x-2.,y+3.,width,MIST,a=.637)
  cloud(v,x,y,width,C)
  v.bar(x+width*.063,y+width*.127,width*.43,0.,WH,2.31,.776)
 tender.flock(v,t)
 hills(v,t)
def sea(v,t):
 with v.at():
  v.clip(-223.,45.,452.,150.)
  stroke(v,(.0,45.),(.0,191.),[0xff618fe2,0xff4c76d8,RIVER],[.0,.375,1.])
  v.box(-224.,45.,448.,3.42,J)
  v.line(-216.,45.5,216.,45.5,C,1.35,.512)
  pool(v,99.,48.,117.,63.,GOLD,.261)
  for j in range(13):
   s=j/12.
   wave=sin(t*(3.+.37*(j%3))+j*1.89)
   y=51.+s**1.31*124.
   x=92.+(14.+41.*s)*sin(j*1.75)+8.*wave
   width=(104.-58.*s)*(.64+.21*cos(1.79*j)+.14*wave)
   v.bar(x,y,width,0.,C if j%3 else 0xffffe19f,2.08+1.29*s,.641+.23*wave)
  for j in range(25):
   u=sin(t*(2.34+.27*(j%3))+j*1.89)
   y=50.+(j*37)%139
   x=(j*177)%542-269.+19.*cos(j+t*1.64)
   length=18.+34.*(.5+.5*u)+19.*(j%4==3)
   v.bar(x,y,length,.0,C if j%4 else J,1.6+.573*(j%3),.44+.196*u)
  for j,x in enumerate((64.,111.,72.,146.,128.)):
   y=(58.,65.,76.,93.,131.)[j]
   r=.5+.5*sin(2.56*t+j*1.82)
   v.star(x+3.1*sin(t*3.+j),y,r*(3.84+1.33*(j%2)),DEW,r*1.0,4.,1.246)
 tender.beacon(v)
 for j in range(3):
  v.bar(-187.+2.5*sin(2.*t+j),55.+j*3.4,18.-j*3.,0.,N,1.71,.398-j*.06)
 v.bar(-156.,54.,31.,0.,C,1.98,.809)
def ship(v,q):
 t=q.t
 tender.ship(v,q)
 with v.at(*xy(q.boat.p),1,q.boat.angle):
  # Broad hull facets. A few tiny reflections move together across the
  # glazing as the deck heaves; the inked silhouette stays uninterrupted.
  v.curve([(-123.,42.5),(-61.,51.,47.,57.,116.,49.),
           (111.,57.,101.,63.,94.,65.),(-104.,65.),
           (-109.,61.,-119.,52.,-123.,42.5),()],0xff9fc2e6,a=.357)
  v.box(-94.,8.,187.,3.84,0xff92b5d6,.0,.524)
  v.curve([(-124.,36.),(-91.,36.),(-83.,42.),(-122.,42.),()],0xffcb403c,a=.527)
  v.line(6.,37.5,117.,37.5,0xffffb997,1.69,.52)
  for j in range(7):
   x=-73.5+24.5*j
   u=1.+3.23*sin(.137*q.boat.angle+t*.79+j*.321)
   with v.at(x,21.6):
    v.clip(-7.49,-7.5,14.86,15.,2.5)
    v.curve([(-8.+u,-8.),(-1.+u,-8.),(10.+u,8.),(4.+u,8.),()],0xff80acd9,a=.42)
    v.box(-8.,4.8,16.,3.,0xff4d7ab1,.0,.457)
  v.line(55.,3.,97.,3.,0xff709bc4,1.84,.82)
  for l in pounce.legs(q):
   z=q.boat.local(l.pad)
   g=1.-S(-z.imag,9.,42.)
   if g<.001:continue
   v.oval(z.real-1.9,3.54,29.91,5.86,0xff0b1434,.773*g)
   v.oval(z.real-3.65,8.85,26.12,2.72,0xff274887,.453*g)
def expose(v,t,gold=True):
 q=pounce.action(t)
 outside(v,t)
 with v.at():
  v.clip(-216.,-246.,432.,432.)
  summer(v,t,gold)
  sea(v,t)
  water=vane_wake.Water(q)
  water.wake(v)
  ship(v,q)
  water.cut(v)
 tender.outline(v,q,2.08*q.s)
 vane_calico.body(v,q)
def install():
 if getattr(tender,'_vane_glass',False):return
 tender._vane_glass=True
 before=tender.develop
 def postcard(v,card,t,gold=True):
  if not START<v.t<STOP:return before(v,card,t,gold)
  release=S(v.t,181.503,181.651)
  # Only the upper corner is still in frame as the print leaves.
  # Return this corner to the untreated negative before the next camera.
  if release>0.:
   before(v,card,t,gold)
   if release>=1.:return
   v.c.saveLayerAlpha(None,round(255.*(1.-release)))
  card._vane_active=True
  with card.plane(v):expose(v,t,gold)
  if release>0.:v.end()
 tender.develop=postcard
 carry=voyage.carry_card
 def printcard(v,u,p):
  if START<v.t<179.518:background(v,u)
  return carry(v,u,p)
 voyage.carry_card=printcard
