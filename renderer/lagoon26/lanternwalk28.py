"""Sightlines during the daylight and after-dark sit on the pier."""
from mariner28 import *
import mariner28 as lens
import morningbay as dawn, voyage as road,jetty
def bench(v,u):
 # Rock and tower are in front of the sea. The reflection and the
 # cat's ferry are still drawn just afterwards, in the old water pass.
 with v.at(702.,474.-.534*173.,.534):
  l=Beacon('bench',v.t)
  v.oval(99.08,195.21,287.,6.42,D,.408)
  v.oval(5.51,203.28,76.,3.68,C,.89)
  contour(v,l,.96)
  for j in range(5):
   xx=34.862+j*26.606+8.257*sin(j+4.6*u)
   v.bar(xx,221.62+6.423*sin(j*5+u),31.2-2.75*j,.0,C if j%2 else N,2.18,.481)
def headland(v,u,f,horizon):
 # As the light passes in front of the viewer the width of the beam
 # contracts; from the back only a little light returns from the panes.
 x=173.-21.*f
 l=Beacon('lantern',163.01+u)
 with v.at(.0,horizon):
  v.curve([(0,-22),(63,-25,100,-63,175,-58),(318,-47,338,-28,497,-21),
     (527,-14,546,-3,574,1),(-10,4)],road.DEEP)
  with v.at(x,-42.-173.*.416,.416):
   if l.aim<=0.:flank(v,l)
   l.tower(v)
   if l.aim>0.:flank(v,l)
   l.glint(v,1.04)
  with v.at(x,-42.):
   v.poly([(-15.,-5.),(14.,-5.41),(31.,-.97),(52.,.87),(38.,1.6),(-9.,-.25)],0xff121d42,a=.731)
   v.line(12.,-4.23,23.,-1.97,0xff687fa5,1.35,.728)
   v.line(10.,-1.,18.,-.114,0xff7c99ce,.91,.628)
  for xx,yy in ((57,-20),(118,-38),(125,-38),(191,-39),(251,-28),(287,-20),(332,-17)):
   v.sq(xx-14*f,yy,4.,4.,P)
def gleam(v,u,f,h):
 # These carry the earlier water motion. Gate the thin golden segments
 # by the angular displacement from the reflected eye in the water.
 a=jetty.night(v.t)
 if a<.001:return
 l=Beacon('lantern',163.01+u)
 x=173.-21.*f
 y=h-42.-173.*.416
 gain=a*lens.settings.amber
 pool(v,x,y,36.,36.,jetty.SHORE,gain*(.171+.399*l.flash))
 with v.at():
  v.clip(-100.,h+3.,557.,175.)
  for i in range(11):
   p=3.41*u+i*4.931
   x0=x+(6.+2.*i)*sin(p+.63)
   yy=h+6.38*i+7.+.318*i*i+1.3*cos(p+.811)
   wavelet(v,x0,yy,9.3+3.*cos(p),3.19,P,gain*(.286+.717*l.onwater)*(.38+.15*cos(p))*(1.-.41*i/11.))
def install():
 dawn.tower=bench
 road.headland=headland
 jetty.beam=gleam
