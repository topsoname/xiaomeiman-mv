"""A small wordless performance, in the same two ink plates as the kitten.
Timing is local to a shot. Eyes, ears, whiskers and scarf have their own beats.
"""
from paper import *
from dataclasses import dataclass

def close(t,on,down=.071,hold=.018,rise=.113):
 return S(t,on,on+down)-S(t,on+down+hold,on+down+hold+rise)
def click_motion(u):
 # Tip touches the cap on the first syllable, the spring gives way on the second.
 aim=1-S(u,-.045,.615)
 pause=event(u,.247,.29)
 lift=S(u,1.373,1.581)
 gap=26*aim+12*pause+40*lift
 k=.14*S(u,.616,.705)+.86*S(u,1.018,1.220)-S(u,1.275,1.416)
 b=sin(4*pi*sat((u-1.28)/.181))*event(u,1.28,.181)
 cap=k-.037*b
 press=.49*event(u,.59,.295)+.53*S(u,.804,1.193)*(1-S(u,1.26,1.41))+.44*event(u,1.14,.19)
 return gap,cap,press
@dataclass(frozen=True)
class Acting:
 dx:float=0
 dy:float=0
 blink:float=0
 smile:float=0
 ear:float=0
 breath:float=0
 angle:float=0
 air:float=0
def act(name,t):
 if name=='finder':
  # First she looks at us, then she spots something on the camera.
  a=S(t,.838,.932)-S(t,1.37,1.49)
  f=S(t,1.471,1.644)
  return Acting(-17*a+3.4*S(t,.34,.56),-3+12*a,close(t,.365,.062,.025,.133),f,
    event(t,.736,.235)-.77*event(t,1.54,.24),-4*event(t,.714,.51)+4*event(t,1.438,.29),
    4-12*S(t,.961,1.25)+10*S(t,1.449,1.671),6*sin(t*7))
 if name=='decide':
  # First see the button. Ears and head only follow after the fixation.
  dart=S(t,.854,.94)
  return Acting(7-23*dart+2*S(t,1.97,2.113),-2+12*dart,
   close(t,1.21,.062,.026,.133),0,
   event(t,.976,.251)+.712*event(t,1.743,.201),2*event(t,1.19,.331)-7*event(t,1.992,.65),
   4-18*S(t,1.014,1.56)+6*S(t,1.928,2.534),2.5*sin(4.71*t))
 if name=='rain':
  up=S(t,.282,.44)
  return Acting(4-15*S(t,.325,.424)+21*S(t,1.294,1.383)-9*S(t,2.079,2.189),
   -14*up+2,-0.0+close(t,.135,.069,.018,.113)+close(t,1.918,.061,.061,.162),
   .09*S(t,2.141,2.56),event(t,.129,.316)-event(t,1.911,.390),
   7*event(t,.08,.418)+6*event(t,1.878,.482),
   -6*S(t,.372,.784)+14*S(t,1.37,1.861)-10*S(t,2.15,2.77),7*sin(4*t+.3))
 if name=='choose':
  return Acting(2-10*S(t,.077,.268)+18*S(t,.553,.654)-20*S(t,1.018,1.167),
   4+3*event(t,.8,.537),close(t,1.104),S(t,1.561,1.782),
   event(t,.794,.205)-event(t,1.64,.239),-4*event(t,1.5,.612),
   -3+7*S(t,.668,.99)-11*S(t,1.281,1.824),6*sin(4.52*t))
 if name=='sun':
  return Acting(10-14*S(t,.573,.781),-4+6*S(t,.786,.949),close(t,.657),S(t,1.152,1.421),event(t,1.046,.24),-3*event(t,1.23,.418),2*sin(t*3),5*cos(t*6))
 if name=='ride':
  catch=event(t,.335,.145)
  follow=event(t,.344,.238)
  return Acting(6-21*S(t,.173,.302)+11*S(t,.632,.751),-6-5*S(t,.073,.232)+8*S(t,.598,.883),
   close(t,.395,.074,.037,.126),S(t,1.033,1.263),-1.16*catch+.79*event(t,.887,.276),
   3*sin(t*3)+9*follow,-4.4*catch-3*event(t,.6,.691),7*sin(t*5))
 if name=='idle':
  return Acting(-3+19*S(t,.937,1.043),-11+9*S(t,.82,.97),close(t,1.08,.05,.011,.09),S(t,1.644,1.902),event(t,.906,.246),3*sin(t*3),.63*sin(t*6),6*sin(t*4)-14*event(t,1.329,.412))
 return Acting()
def soft_eye(v,ex,ey,blink,grin,hue,light):
 # Single continuous ink shape at all apertures, even at 1/60 s between
 # the last open drawing and the held lid. Never stack a slit above a lid.
 b=sat(blink)
 if b<.001:
  v.oval(ex,ey,18,27,hue)
  v.dot(ex+2.1,ey-6,3.45,light)
  return
 k=S(b,.2,.979)
 width=9+11*k
 base=ey+4*b
 arc=(8.5-24*grin)*k
 h=13.5*(1-b)**1.14
 if b>.982:
  v.curve([(ex-width,base),(ex,base+arc*2,ex+width,base)],hue,6.5)
  return
 pts=[]
 for j in range(44):
  th=tau*j/44
  y=sin(th)
  pts.append((ex+width*cos(th),base+arc*y*y+h*y))
 v.poly(pts,hue)
 if k>.003:v.poly(pts,hue,6.5*k,1,True)
 if b<.68:v.oval(ex+2.1,base+arc-6*(1-b),6.9-1.8*b,6.9*(1-b),light,1-S(b,.245,.658))
def kitten_head(v,hot,light,hue,act):
 dx,dy=act.dx,act.dy
 grin=sat(act.smile);blink=max(act.blink,grin)
 tr=act.ear;air=act.air
 with v.at(0,act.breath,1,act.angle):
  # Two streams diverge at the knot. The second strand is softer and delayed.
  v.curve([(-95,40),(-57,81,74,72,92,43)],hot,35)
  with v.at(80,56,1,air*.68):
   v.curve([(0,0),(29,-21,82,-24+air,128,-13+air),(112,0+air),(131,10+air),(71,3,53,24,0,0),()],hot)
   v.curve([(0,0),(37,4,75,21+air,85,51+air),(64,47+air),(63,63+air),(22,52,19,25,0,0),()],hot)
   v.dot(0,0,19,hot)
  # The outer and inner ear always share the same moving base.
  l=-7*tr;r=13.5*tr
  p=shape((-140,-73),(-153,-172,-169+l,-222+abs(l)*.87,-66,-147),
    (-30,-156,36,-156,66,-147),(134+r,-216+abs(r)*.32,167+r,-220+abs(r)*1.06,146,-74),
    (183,41,95,51,0,51),(-82,51,-183,42,-140,-73),())
  v.path(p,light);v.path(p,hue,9)
  v.curve([(-131,-110),(-134,-159,-143+.47*l,-185+abs(l)*.6,-86,-142),()],hue)
  v.curve([(88,-142),(139+.54*r,-193+abs(r)*.49,139+.46*r,-146,130,-106),()],F)
  for i in (-1,1):
   ex=i*67+dx*.98
   ey=-48+dy*.89
   soft_eye(v,ex,ey,blink,grin,hue,light)
   v.oval(i*83+dx*.42,-13+dy*.33-2*grin,29+5*grin,12,F)
   for j in (0,1):
    y=-21+j*15+dy*.23
    v.curve([(i*109,y),(i*141,y-3+3*j+tr*2,i*175,-34+j*28+dy*.18+grin*2+i*tr*4)],hue,4)
  nx=dx*.72
  ny=dy*.61
  v.oval(nx,-24+ny,15,10,hue)
  if grin>.008:
   with v.at(nx,-13+ny,1,0,grin):
    v.oval(0,15,34,34,hue)
    v.curve([(-11,23),(-4,18,4,18,11,23),(4,32,-4,32,-11,23),()],hot)
  v.curve([(-23+nx,-11+ny),(-19+nx,3+ny,-4+nx,ny,nx,-15+ny),(5+nx,ny,20+nx,3+ny,24+nx,-11+ny)],hue,5)
def paw(v,press=0,tilt=0,wide=1):
 # Foreshortening at the carpus. The ball of the foot stays on the cap.
 a=sat(press);w=1+.067*a
 with v.at(0,0,w*wide,0,1-.101*a):
  t=tilt*.27
  p=shape((-126+tilt,-285),(-87+t,-173,-55,-139,-54,-67),
   (-54,-57,-59,-46,-56,-29),
   (-53,-10,-40,-2,-20,-1),
   (-8,0,10,0,19,-1),
   (41,-2,54,-13,55,-32),
   (56,-48,46,-58,42,-68),
   (32,-93,11+t,-147,-22+tilt,-298),())
  v.path(p,C);v.path(p,N,4)
  for j in (-1,1):
   xx=j*(17+1.8*a)
   v.curve([(xx,-2.2),(xx-1.7,-10.5,xx-1.1,-18+2.6*a)],N,2.8)
def reach(v,u):
 # A bent wrist peeks over the body of the camera. Most of the elbow is
 # occluded by the camera and the kitten's chest throughout this action.
 if u<1.875:return
 turn=S(u,1.88,2.335)
 rise=S(u,2.001,2.466)
 x=-136-87*turn-6*event(u,2.046,.426)
 y=-91-160*rise-8*event(u,2.232,.392)
 with v.at(x,y):
  p=shape((-43,-33),(-43,-56,-26,-76,-2,-76),
   (26,-78,46,-65,68,-44),
   (83,-30,111,-22,146,-20),
   (173,8,160,57,126,80),
   (75,71,62,35,40,-16),
   (34,-2,20,0,0,0),
   (-28,0,-43,-9,-43,-33),())
  v.path(p,C);v.path(p,N,5.5)
  for i in (-1,1):
   v.curve([(i*14,-2.7),(i*14+1,-8,i*14.5+1,-15)],N,2.9)
