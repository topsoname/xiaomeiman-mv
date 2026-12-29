"""Pan between two round windows over a single ledge.
The girl looks up just after the near wing lifts from the sill."""
from paper import *
from graphics import cloud,boat,trail,walkingcat
from indicate import keys
from acting_curves import Curve as K
from dataclasses import replace
import glass_view
import harbourgull as gull
import baypose as pose

SLIDE=1492.
TAKE=16.9275
SET=17.6675
WIN=(1426.,512.,446.)
SCALE=.857
ORIGIN=638.,947.1-1013.*SCALE
def room(v,dx,travel=.0,sill=937.):
 # No frame edge between the two rooms, even for subpixel pans.
 t=v.t
 with v.at(dx,0.):
  with v.at():
   v.clip(0.,0.,1920.,sill)
   v.disc(*WIN)
   v.box(967.,32.,950.,966.,L)
   v.curve([(882.,623.),(957.,523.,1006.,604.,1124.,576.),
      (1414.,622.,1637.,524.,1724.,576.),
      (1807.,506.,1872.,521.,1953.,422.),(2001.,706.),(903.,706.)],J)
   u=t-17.302
   cloud(v,829.+32.*u,248.,424.,C)
   v.box(872.,601.,1131.,395.,U)
   for j,(x,y,w) in enumerate(((1667.,641.,28.),(1873.,665.,78.),(1586.,716.,77.),
          (1735.,724.,43.),(1524.,761.,85.),(1796.,794.,161.),(1648.,854.,89.),
          (1587.,661.,36.),(1568.,820.,44.),(1082.,714.,113.),(1709.,786.,65.))):
    drift=11.2*sin(.81*j+2.19*u)
    ww=w*(.681+.305*sin(.96*j+3.15*u))
    v.sq(x+drift,y,ww,6.4 if j<6 else 4.81,C,4.,.91 if j<6 else .54)
   px=1707.+14.85*u+travel;py=684.-3.1*sin(2.91*u)
   boat(v,px,py,.566)
   v.sq(px-109.,686.,83.+9.*sin(5.73*u),4.36,C,3.,.86)
   v.sq(px-71.,697.,33.+9.*sin(.625-5.6*u),4.15,C,3.,.61)
def foreground(v,dx):
 q=pose.scene(v.t)
 with v.at(dx+ORIGIN[0],ORIGIN[1],SCALE):
  pose.lady().act(v,q)
def text(v,first=True,twinkle=1.):
 t=v.t
 # The wish is written after the figure comes to rest, first in
 # navy type, then in one further unbroken red gesture.
 with v.at():
  if first:v.sing('wish',427.,328.,91.,N,'m600',1.25,0,3,how='rise',amplitude=.784,lead=.172)
  v.sing('wish',465.,529.,198.,[0xffef4934,N,N],'m900',1.052,3,how='bloom',amplitude=.72,lead=.172)
  wake=fly(t,18.184,.423,1.133)
  if wake>.0:
   v.star(774.,286.,33.*wake*twinkle,R,1.,-9.+21.*wake,1.266)
   v.star(817.,238.,11.51*twinkle*fly(t,18.557,.28,1.14),R,1.,-6.,1.282)
  mark=keys(t,((18.377,.0,.0),(18.81,.309,.951),(19.11,.666,1.014),
        (19.426,.855,.64),(19.821,1.,.0)))
  if mark>0:
   trail(v,[(160.,697.),(340.,680.,503.,733.,662.,704.),
          (782.,682.,715.,607.,685.,684.),(661.,755.,766.,772.,840.,706.)],R,5.42,mark)
def passing(t):
 x=keys(t,((16.41,-275.,1578.),(16.811,431.,1756.),(17.063,793.,746.),
        (17.271,865.,.0),(17.526,703.,-464.),(17.71,701.,298.),(18.276,922.,579.)))
 y=keys(t,((16.41,531.,-153.),(16.828,333.,-659.),(17.197,199.,-51.),
        (17.466,204.,7.),(17.762,156.,-352.),(18.011,12.,-780.),(18.274,-199.,-975.)))
 k=K(16.37,1.078,16.982,1.176,17.341,1.167,17.78,.838,18.33,.752)(t)
 cycle=(t-16.453)*1.835+.311
 glide=S(t,16.984,17.245)*(1.-S(t,17.401,17.69))
 power=1.-.894*glide
 roll=S(t,17.415,18.131)
 v=replace(gull.drawing(.76),cycle=cycle,bank=10.93*sin(t*5.8)-12.91-8.*roll,
       yaw=34.22+4.31*sin(t*3.82)+22.63*roll,power=power,air=.16+.31*roll,look=.029,
       tilt=-12.5+10.1*glide-20.*roll-3.6*gull.BOB(cycle%1.)*power)
 return (x,y+14.6*power*gull.BOB(cycle%1.)),k,v
class Border:
 """Draw a continuous contour behind the cream bird. Individual
 wing and neck lines would split its body against the pale paper."""
 def __init__(self,v,width=3.491):
  self.v=v
  self.width=width
 def __getattr__(self,k):return getattr(self.v,k)
 def path(self,p,c,sw=0,a=1):
  if sw==0:
   self.v.path(p,N);self.v.path(p,N,self.width*2)
 def curve(self,ops,c,*args):self.path(shape(*ops),c)
 def dot(self,x,y,r,c,*aa):
  self.v.dot(x,y,r+self.width,N)
def sketch(v,q):
 with v.at(.0,.0,1.,q.tilt):
  e=Border(v)
  gull.pen(e,q,-1)
  gull.tail(e,q)
  gull.hull(e,q)
  gull.pen(e,q,1)
  gull.face(e,q)
  gull.pen(v,q,-1)
  gull.walk(v,q)
  gull.tail(v,q)
  gull.hull(v,q)
  gull.pen(v,q,1)
  gull.face(v,q)
def crossing(v):
 if not 16.417<v.t<18.311:return
 (x,y),k,q=passing(v.t)
 with v.at(x,y,k):
  sketch(v,q)
def portion(t):return S(t,TAKE,SET)
def coast(v,f=0.,bird=True):
 t=v.t;u=t-glass_view.CLICK
 dx=SLIDE*f
 xx=SLIDE-dx
 v.all(C)
 if dx<1410.:
  with v.at(-dx,0.):
   with v.at():
    v.clip(0.,0.,1920.,937.)
    glass_view.window(v)
 if xx<1012.:room(v,xx)
 v.line(-4.,936.,1924.,936.,N,3.)
 if dx<774.:
  walkingcat(v,135.+217.*u-dx,936.,.78,u*217./(232*.78),look=S(u,.46,1.12))
 if xx<1132.:foreground(v,xx)
 v.box(-3.,945.,W+6.,139.,N)
 if bird:crossing(v)
 if t>17.402:text(v)
