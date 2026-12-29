"""The grip and the window are tracked on separate planes. Transfer
the reflection to her eye without re-posing the grips for the handoff."""
from paper import *
import rollingglass as rr,rail,coastline as sea,moonbow26 as sky,reflection
from relay import pool,ray,tint
from softstop26 import e

standard=sea.grips
def location(t,q,s):
 pl=rr.rig.sample(t)
 # Let the narrow rim arrive at the contour used by the eyelashes.
 # Nothing shifts the physical grip, it remains in the foreground.
 settle=S(t,47.696,49.287)
 if settle>0.:pl['bead']=lerp(pl['bead'],pl['glass'],settle)
 return pl
def hand(v,data,q,i,d):
 length=sea.GRIPS[i][0]*584.
 points=data['pend'+str(i)]
 t=v.t
 # The turning car swings the grips by different amounts. Light grazes
 # the circumference and travels a little, away from the horizon.
 with v.at():
  v.c.concat(rr.transform(points,76.,312.))
  h=(q.left,q.right)[i]
  v.box(-8.,-17.,16.,length-30.,N)
  v.sq(.0,length-45.,25.,41.,N,6.)
  v.line(-3.6,-21.,-3.6,length-68.,0xff7294b5,2.34,.677)
  v.line(3.,-23.,3.,length-68.,0xff112444,2.13,.648)
  r=46.
  v.dot(0.,length,r,N,1.,13.)
  v.dot(.0,length-47.,4.,L)
  gleam=(e(t,47.237,47.694,48.248),e(t,47.729,48.253,48.923))[i]
  angle=27.-degrees(h)*1.37+19.*sin(1.8*t-.84*i)
  v.arc(.0,length,r,angle+152.,64.,0xff6f9ecb,2.38,.865)
  v.arc(.0,length,r,angle,65.,0xffd5b28a,2.16,.79)
  v.dot(-.81,length-48.,1.64,C,.738)
  if gleam>.0001:
   a=angle+18.+14.*sin(3.225*t+1.214*i)
   x,y=pt(.0,length,r,a)
   pool(v,x,y,26.,29.,P,.331*gleam)
   v.arc(.0,length,r,a-13.,24.,C,2.48,.928*gleam)
def real(v,q):
 # During the last contraction, reflection.Lens has placed us in the
 # old 1560 x 742 coordinate system. Undo only that placement.
 if not 49.254<v.t<49.708:return standard(v,q)
 with v.at(960.,472.,1./q.z):
  v.c.translate(-960.-q.drift,-472.-q.bounce)
  rr.straps(v,rr.rig.sample(v.t),q,1.)
def steady(v,q,options=0,fold=0.):
 if not 47.117<v.t<49.394 or fold or options:return rr.berth(v,q,options,fold)
 v.all(N)
 rr.glass(v,q,1.,location(v.t,q,1.),1.-S(v.t,48.282,49.284))
def install():
 sky.install()
 rr.strap=hand
 rr.layers=location
 sea.berth=steady
 sea.grips=real
