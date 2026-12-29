"""The front glass overtakes the red disc. Its holder and the viewfinder
live on two different planes. All times relative to the refrain at 181.666.
"""
from graphics import *
from dataclasses import dataclass,replace
from frontglass import sight
from bob import VIEW
START=181.666
STEP=START-179.52
RADIUS=772.
DISTANCE=1271.
@dataclass(frozen=True)
class Move:
 x:float
 y:float
 red:float
 roll:float
 lens:float
 body:float
 turn:float
 def hinge(self,v,face=False):
  return v.at(self.x,self.y,self.lens if face else self.body,self.roll)
def carriage(t,start,end,g=.257):
 u=res(t,start,end)
 x=min(u,1.-u)
 q=x**2/(2.*g) if x<g else x-.5*g
 return q/(1.-g) if u<.5 else 1.-q/(1.-g)
def camera_path(u):
 # Limit peak edge speed during the change of scale. Different lengths of
 # acceleration for the front plane and the rear plane create the parallax.
 old=378.-18.*sc((STEP+u)/STEP)
 end=.534
 x=961.+373.*carriage(u,-.127,end,.213)
 y=526.+145.32*carriage(u,-.078,end,.354)-18.2*event(u,-.107,.427)
 r=lerp(old,131.,carriage(u,-.086,.495,.264))
 z=lerp(old-7.,245.11,carriage(u,-.034,end,.221))+8.*event(u,-.097,.365)
 roll=4.7*event(u,-.127,.512)-.94*event(u,.348,.328)
 back=lerp(243.,411.48,carriage(u,-.048,end,.263))+5.*event(u,.01,end)
 turn=-33.*u+21.*(1.-S(u,-.139,.464))
 return Move(x,y,r,roll,z/193.,back/324.,turn)
def negative(v,u,k,opacity=1.):
 q,img=sight(STEP+u,S(u,-.137,.132),RADIUS,DISTANCE)
 offx,offy,m=q.position
 f=S(u,-.165,.069)
 s=lerp(m,k.red/823.,f)
 x=lerp(offx-474.*m,k.x-500.*s,f)
 y=lerp(offy-1528.*m,k.y-772.*s,f)
 v.dot(k.x,k.y,k.red,R)
 with v.at(x,y,s):
  if opacity==1.:v.c.drawImageRect(img,rect4(*VIEW),sampler('best'))
  elif opacity>0.:
   v.c.drawImageRect(img,rect4(*VIEW),sampler('best'),pm(WH,opacity))
def casing(v,k):
 with k.hinge(v):
  with v.at(0.,-16.):
   camera_case(v)
def surface_light(v,u,k):
 a=S(u,-.042,.183)*(1.-S(u,.74,1.042))
 if not a:return
 with v.at(k.x,k.y,k.red/100.,-6.+k.roll*.37):
  v.disc(0.,0.,100.)
  v.dot(0.,0.,96.,N,.157*a,8.)
  v.arc(0.,0.,91,19.,56.,P,4.2,.48*a)
  v.arc(0.,0.,91,8.,3.7,C,3.8,.8*a)
  v.dot(0.,0.,93.,N,.054*a)
  # Two very different edge widths make the surface look round.
  with v.at(0.,0.,1.,-3.-23.*S(u,-.021,.52)):
   v.curve([(-90.,-7.),(-94.,-36.,-67.,-83.,-19.,-89.),(-45.,-81.,-75.,-62.,-90.,-7.),()],C,a=.98*a)
   v.arc(0.,0.,90.,251.,5.5,C,4.5,.92*a)
  # A narrow streak from right to left across the lens.
  r=S(u,.103,.84)
  with v.at(0.,0.,1.,33.-9.*r):
   for j,(offset,width,weight) in enumerate([(-39.,10.,.19),(0.,31.,.163)]):
    x=129.-273.*r+offset
    curve=lerp(-26.,28.,r)
    v.curve([(x,-126.),(x+curve,0.,x,126.),(x+width*.63,126.),(x+width*1.2+curve,0.,x+width*.63,-126.),()],WH,a=a*weight)
  e=event(u,.258,.407)
  v.star(57.+17.*r,-46.+18.*r,11.*e,C,a,14.*r)
def develop(v,u,k):
 if u<=-.083:
  negative(v,u,k)
  return
 w=S(u,.387,.795)
 alpha=1.-S(u,.397,.711)
 rad=lerp(k.red,63.,w)
 size=min(.96,lerp(k.red/(.6*k.lens*193.),.56,w))
 core=S(u,.646,.889)
 with k.hinge(v,True):
  v.dot(.0,.0,205.,C)
  lens(v,0,0,193,k.turn,size,core=core,detail=S(u,.173,.527))
 if u<.711:
  negative(v,u,replace(k,red=rad),alpha)
 surface_light(v,u,k)
