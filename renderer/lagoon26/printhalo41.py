"""Flower behind the rim of a photograph. Keep the negative and the
woman's eyes as they were, the paper hand is still a separate layer."""
from paper import *
from dataclasses import replace
import motion,motion_eyes as eye,rp_lustre as light
import albumcurve41 as atlas,citrine41 as pin
from velvettouch41 import glaze
from floret30 import lenses
from voyage_whale import pathxy
SHADE=0xff101e3e
RUSSET=light.RUSSET
def knot(v,t,a):
 # Shading just under the sailor knot stays behind the top seam.
 v.curve([(856.,884.),(867.,902.,897.,890.,914.,894.),
         (910.,898.,880.,890.,863.,902.)],RUSSET,.0,.382*a)
def tendril(v,t,q,p):
 j=q.hair-1
 bias,width,lift,lit=[
 (-1.,2.1,1.,.61),(-.52,1.63,.96,.41),(1.4,2.39,1.,.36),
 (2.41,3.21,1.23,.61),(1.24,2.81,.96,.396),(-2.61,2.13,.73,.64),
 (3.16,1.72,.88,.65),(5.91,2.19,1.04,.35)][j]
 if not q.hair:return
 d=lift*(atlas.bow(t-.12)-.56*atlas.bow(t-.03))
 def hair(w,h):
  dx,dy,rot=[(-3.,-2.,4.),(1.,-.5,.0),(4.,-3.,-1.),(4.,-3.,.0),(-4.,-1.,3.),(4.,-4.,.8),(-2.,-2.,3.),(4.,-4.,1.2)][j]
  x=dx+.2*h+1.6*d
  y=dy+h+1.43*d
  if j<3 or j==6:
   return shape((745.+x,279.+y+rot),(762.+x,280.+y,802.+x,274.+y,831.+x-d,256.+y),
            (801.+x,278.+y,763.+x,279.+y+w,745.+x,279.+y+rot),())
  return shape((870.+x,217.+y),(861.+x,243.+y,842.+x,259.+y,816.+x-d,269.+y),
             (843.+x,263.+y+w,862.+x,243.+y,870.+x,217.+y),())
 with v.at():
  v.clipshape(p)
  v.path(hair(width*1.4,1.7),0xff932223,a=.421)
 v.path(hair(width,.0),SHADE)
 v.path(hair(.59,.0),0xff647da2,a=.34*lit)
def brush(v,t,q,provider=atlas.field):
 for x,y,r in [(818.,167.,30.21),(848.,213.,29.6),(816.,254.,30.2),
               (766.,237.,30.5),(766.,186.,30.17),(804.,210.,49.42)]:
  v.dot(x,y,r,SHADE)
 m,L,cast=provider(t,q)
 c,A,G=lenses(m)
 strength=.29+.635*atlas.bow(t)
 with v.at(804.,210.,q.size):
  path=sk.Path()
  for pts in cast:path.addPath(pathxy(pts,True))
  v.path(path,0xff05122d,a=.631*q.fog)
  style=replace(pin.rig.forms[22],light=q.fog,bias=.943)
  under=glaze(v,m,L,c,A,style,strength,(4,0,3,1,2))
 data=sk.Matrix.Scale(q.size,q.size)
 data.postTranslate(804.,210.)
 under.transform(data)
 tendril(v,t,q,under)
def wire(q,provider=atlas.field):
 light.flame=knot
 previous=motion.animate_face
 def actor(name,t,out,outside,mirrored=False):
  previous(name,t,out,outside,mirrored)
  if name=='print' and 94.39<t<96.8 and not outside(695.,102.,913.,316.):
   sf=eye._surface(out)
   brush(Paper(sf.getCanvas(),t),t,q,provider)
   sf.flushAndSubmit()
 motion.animate_face=actor
def install():wire(atlas.plans[5])
