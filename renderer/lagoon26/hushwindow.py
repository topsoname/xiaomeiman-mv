"""Seaward. Keep a real edge under the reflection until the far side of
the carriage has taken over. Keep the lettering in the screen plane.
"""
from paper import *
import rollingglass as rr,rail,coastline as sea
from moonwake import blend
from relay import pool
from softstop26 import e
fourth=rr.Assembly('Horizons04','a035576ee1ddec3b0a4832665d953f1a476b70eaeedf28fed9326833288c1a4e')
def depart(v,age,s,pl):
 import saltcurve as coast, upperbay as foreshore, quay
 line=rail.route()
 off=-12.5-rail.WHEEL
 frame=rail.pose(line,line.travel(age,3.543),off)
 x,y,angle,w=rail.glass(frame)
 j,k=pl['register']
 # The lettering clears before the outer window frame gets to it.
 width=rr.width(pl['glass'])/(48.*w)
 up=max(.0,width-1.)
 p=1.+up/(1.+.374*up)
 r=1.+up/(1.+.0854*up)
 # The port and the foliage move more slowly than the climbing tram.
 with v.at(.66*j+.34*x,.69*k+.31*y,p):
  v.c.translate(-x,-y)
  foreshore.sea(v,age)
  with v.at(coast.OX,coast.OY,coast.SCALE):
   foreshore.bank(v,age)
   coast.town(v,age,line)
   coast.shorebreak(v,age,line)
   coast.harbour(v,age)
   line.draw(v,age)
   quay.timber(v,age)
   quay.birds(v,age)
 with v.at(j,k,r,(-angle)*S(s,.0,.267)):
  v.c.translate(-x,-y)
  with v.at(coast.OX,coast.OY,coast.SCALE):
   rail.draw_car(v,frame,off,True)
def before(v,s,start,span):
 import saltcurve as coast
 pl=rr.layers(v.t,sea.ride(v.t-46.624),s)
 fade=S(s,.109,.494)
 if fade<1.:depart(v,span-.345+sea.catchup(s),s,pl)
 if fade>.0:
  v.all(mix(0xffd4e1eb,N,S(s,.175,.583)),fade)
  if s<.581:
   x,y=pl['register']
   w=rr.width(pl['glass'])
   pool(v,x,y,296.+.728*w,394.+w*.48,0xfffcdeb2,.622*e(s,.071,.257,.581))
 if v.t<46.544:
  with v.at(coast.OX,coast.OY,coast.SCALE):
   blend(v,1.-S(s,.123,.237),rail.type_bend)
def opening(pl,q,s):
 x,y=pl['register'];w=rr.width(pl['glass'])
 z=w/(1560.*q.z)
 ease=S(s,.0,.71)
 ax,ay,r=sea.sun(q)
 mag=lerp(w*8.2/(48.*r),z,S(s,.0,.54))
 return x+(ax-960.-q.drift)*mag*ease,y+(ay-472.-q.bounce)*mag*ease,mag,x,y,w
def trim(v,pl,s):
 k=S(s,.039,.245)*(1.-S(s,.463,.691))
 if k<.003:return
 with v.at():
  v.c.concat(rr.transform(pl['rubber']))
  v.sq(.0,.0,1610.,792.,mix(C,0xff86abde,S(s,.347,.591)),110.,k*.761,20.)
  v.sq(.0,.0,1671.,853.,C,145.,k*.524,8.63)
def install():
 rr.rig=fourth
 rr.before=before
 rr.aperture=opening
 rr.shell=trim
 rr.install()
