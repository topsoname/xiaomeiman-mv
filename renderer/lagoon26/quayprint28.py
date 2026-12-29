"""Same tower on negative 02, with one exposure through the lantern.
One set of bearings and the same floor height for every subsequent print."""
from paper import *
from relay import pool,wavelet,ray
from dataclasses import dataclass
from cape28 import Lantern
import baynegative as plate,prints,album,voyage_photos
@dataclass(frozen=True)
class Emulsion:
 frame:float=47.14
 width:float=1.388
 axis:float=128.
 height:float=550.97
 room:float=.84
 water:float=.83
 core:float=.81
 stone:float=.64
outlook=Emulsion()
def cottage(v,ink):
 # Cabin in the lee of the keeper's house. A single glint faces the sun.
 v.poly([(201.,554.),(201.,518.),(258.,518.),(258.,556.)],C)
 v.poly([(201.,554.),(201.,518.),(217.,518.),(217.,556.)],L,a=.88*ink)
 v.box(201.,518.,57.,6.68,0xff30467d,a=.64*ink)
 v.box(205.,498.7,7.6,17.,0xff3c5285,a=ink)
 v.line(204.5,498.8,214.,498.8,N,2.88,ink)
 v.poly([(190.,520.),(230.,492.),(269.,520.)],R)
 v.poly([(190.,520.),(230.,492.),(212.,520.)],0xffd73932,a=ink)
 v.poly([(259.,520.),(230.,492.),(269.,520.)],0xffffa162,a=.83*ink)
 v.sq(231.,539.,14.64,16.7,N,1.8)
 v.sq(231.,539.,9.22,11.29,0xff7894be,.78,a=ink)
 v.sq(231.,537.,8.74,5.6,0xffffe7c1,.45,a=ink)
 v.line(224.,548.,239.,548.,L,2.68,ink)
 v.poly([(186.,553.),(269.,553.),(269.,566.),(278.,572.),(221.,571.),(191.,564.)],N)
 v.line(221.,559.47,264.,559.47,0xff3c5991,1.75,.712*ink)
def shoal(v,x,l,g):
 # Reflections run vertically in quiet water and break at the same rock.
 v.oval(64.,585.43,127.16,2.88,L,.914)
 wavelet(v,252.,592.,53.,2.98,C,.918)
 with v.at(x,581.):
  v.oval(5.,2.,212.,4.63,N,.54*g)
  for i,(w,dx,dy,c)in enumerate([(53.,-41.,7.1,D),(34.,9.,11.,L),(27.,-1.,16.,N),(87.,2.,22.,N),
     (21.,19.,23.,C),(61.,-16.,26.,C),(36.,4.,31.,R),(25.,23.,34.,R),(29.,-24.,38.,R),
     (73.,-7.,43.,N),(51.,-18.,46.,C),(24.,10.,54.,C),(64.,2.,81.,P),(28.,-9.,86.,C),(55.,5.,112.,C)]):
   amp=g*(.8-.57*S(dy,22.,145.))
   if i>11:amp*=l.flash
   wavelet(v,dx,dy,w,2.53+1.199*sin(i*3.84),c,amp)
  v.line(7.,4.23,49.,4.23,L,2.3,.597*g)
def shore(v):
 q=outlook
 l=Lantern('window',q.frame)
 shoal(v,q.axis,l,q.water)
 v.poly([(-6.,558.),(37.,534.),(94.,531.),(152.,531.),(179.,535.),(182.,547.),(223.,557.),
          (249.,561.),(271.,572.),(319.,579.),(-6.,579.)],N)
 with v.at(q.axis,q.height-173.*q.width,q.width):
  # The back limb is completely inside the shadow. Do not lighten the
  # whole headland; leave only the stepped path to the cabin in sunlight.
  l.tower(v)
  x,y=l.pivot
  with v.at(x,y):
   g=q.core*(.148+.852*l.flash)
   pool(v,.0,.0,41.,43.,0xffffdf92,.334*g)
   pool(v,.0,.0,23.,21.,P,.41*g)
   if g>.003:
    ray(v,.0,.0,14.41*g**.351,.972*g,3.8,.993)
    v.oval(-2.,1.,48.*g,2.,C,.61*g)
  v.poly([(-36.,161.),(-11.,165.),(26.,164.),(37.,170.),(38.,178.),(-36.,178.)],N)
  v.line(10.,166.3,27.,166.3,0xff6895da,1.67,q.stone)
  v.line(23.,169.6,37.,169.6,0xff5f83c6,1.08,q.stone)
  v.line(-38.,164.1,-15.,163.6,0xff50699d,1.75,.82*q.stone)
 v.poly([(q.axis+34.,q.height-12.),(180.,539.),(186.,548.),(219.,557.),(212.,561.),(189.,557.),(185.,551.)],
        0xff34548e,a=.728*q.stone)
 cottage(v,q.room)
class Prints:
 # Two long marks used to end one pixel beyond the right-hand wall.
 # Shorten those glints and let the return of the tower take their place.
 def __init__(self,v):self.v=v
 def __getattr__(self,k):return getattr(self.v,k)
 def bar(self,x,y,n,angle,color,w,a=1.):
  if angle==.0:
   if x==136. and 489.<y<490.:return
   if x==221. and 534.<y<535.:return
   if x==116. and 602.<y<603.:return
   if x==211. and 594.<y<595.:return wavelet(self.v,219.,598.2,20.,3.3,C,.66)
   if x==191. and 422.<y<423.:x,n=214.,37.
   if x==181. and 448.<y<449.:x,n=208.,33.
  return self.v.bar(x,y,n,angle,color,w,a)
def forget():
 for q in [prints.printglass,prints.masterpixels,prints.print_tile,album.negative,voyage_photos.memory]:
  if hasattr(q,'cache_clear'):q.cache_clear()
def setup(g):
 global outlook
 outlook=g
 if not getattr(plate,'_quayprint28',False):
  flow=plate.current
  def simplify(v,h):flow(Prints(v) if h==408. else v,h)
  plate.current=simplify
  plate._quayprint28=True
 plate.shore=shore;forget()
def install():setup(Emulsion())
