"""An easing wink, from the last held eye cel to her finger frame."""
from graphics import *

def framepose(t,p):
 from rangefinder import camera
 return camera(t)
def framegirl(v,p,a=1.):
 h,angle=framepose(v.t,p)
 v.art('frame',966,1132,h,.5,1,angle,a=a)
def opening(v,a=1.):
 v.sing('pause',269,510,139,N,'m800',1.24,0,3,vert=True,how='bloom',a=a)
def rubbing(v,u,a=1.):
 t=v.t
 for j in range(2):
  x=1614.+ (2*j-1)*91.04
  d=event(t,50.275+.19*j,.251+.086*j)
  k=event(t,50.425+.229*j,.314)
  pulse=.833*(d-.27*k)
  with v.at(x,308.+pulse*8.,1.+.038*pulse,(2*j-1)*2.*(1.-.48*pulse),1.-.125*pulse):
   v.sing('rub',0,0,160,0xffed4938,'m900',1.,j,j+1,how='rise',a=a,amplitude=.354,lead=.15)
 v.sing('rub',1614,522,115,N,'m700',145./115.,2,5,how='rise',a=a,amplitude=-.448,lead=.146)
 v.sing('rub',1614,755,187,N,'m900',1.062,5,7,how='rise',a=a,amplitude=.474,lead=.151)
def landing(v,clock,A,B):
 from viewline import transfer
 transfer(v)

def second(v,a=1.):
 # The two accents open in opposite directions. A single, quieter
 # horizontal stroke stretches between the two gestures.
 from coastline import drift
 t=v.t
 for j,i in enumerate((3,5)):
  d=t-Q['pause'][1][i]
  u=S(d,-.159,.073)
  tilt=(-1,1)[j]
  light=event(d,-.117,.276)
  x,y=(1647.,337.64) if not j else (1645.,682.36)
  with v.at(x+tilt*(1.-u)*4.,y+tilt*13.*(1.-u),.83+.17*u,tilt*(6.*(1.-u)-light),.917+.083*u):
   v.sing('pause',0,0,142*(1.+.043*light),0xffc93727,'m900',1.,i,i+1,how='flat',a=a,lead=.164)
 wide=drift((t-53.702)/.258,.28,.426)
 with v.at(1647.,510.,.52+.48*wide,0.,.966+.034*wide):
  v.sing('pause',0,0,133,N,'m900',1.,4,5,how='flat',a=a,lead=.161)

def exposure(v,p):
 # The diagonal of the frame. Catch the moving thumb on the second accent.
 from framehands import pose
 t=v.t
 h,a=framepose(t,p)
 with v.at(966,1132,h/1254.,a):
  v.c.translate(-627.,-1254.)
  for j,(on,duration,radius) in enumerate(((53.269,.447,32.8),(53.926,.494,39.7))):
   if not on<t<on+duration:continue
   z=(t-on)/duration
   r=radius*sin(pi*z)**1.54
   x,y=pose(t)[0].p(782.,484.) if j else (434.,322.)
   dx,dy=(5.75,26.25) if j else (-30.6,3.)
   x+=dx*(.64+z*.76)
   y+=dy*(.64+z*.76)
   theta=(31. if j else -28.)+24.*(z-.5)
   v.star(x,y,1.07*r,P,1.,theta,.886)
   v.star(x,y,.592*r,C,1.,theta,.886)
   v.dot(x+(.895 if j else -.95)*r,y-(.671 if j else -.386)*r,.116*r,C)
