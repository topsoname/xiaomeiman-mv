"""A bedsheet sails through the night."""
from night import *
from cut import *
from curiosity import act
from gesture import wavecloth

def sea_line(v,t,y,beam=1394.,texture=False,shine=1.):
 if texture:glittering(v,t,y,beam,101,SB)
 else:lagoon(v,t,y,beam,101,MN,SB,shine=shine)
 for j in range(4):wave(v,t,y+167+91*j,19+j*3,1570,C if j%2==0 else U,j,91,j*1150,0,2)
def flag_ribbon(t,wind=1.):
 # Inextensible spine. A small secondary ripple catches the split ends.
 # The hoist stays vertical, the bend is passed along the length of the cloth.
 n=54;step=282/n
 x,y=6.,-530.
 b=t*pi/B+.26*sin(2.54*t)
 top=[];bottom=[];core=[]
 for i in range(n+1):
  s=i/n
  def tangent(q):
   fine=.19*q*q*sin(10.2*q-2.57*b+.4)
   transverse=(.25+.15*q)*sin(6.94*q-1.78*b-1.96)
   tilt=-.061+.093*sin(b-.8)
   return tilt+wind*(transverse+fine)
  if i:
   theta=tangent((i-.5)/n)
   x+=step*cos(theta);y+=step*sin(theta)
  theta=tangent(s)*S(s,0,.335)*.36
  m=25+8*S(s)+4*s*s
  dx=m*sin(theta);dy=m*cos(theta)
  top.append((x+dx,y-dy));bottom.append((x-dx,y+dy));core.append((x,y))
 return top+[core[43]]+bottom[::-1],core
def boat_eye(v,x,y,z,t,tilt=0,rider=True,fold=1):
 with v.at(x,y,z,tilt):
  # Sail. One edge stays fixed at the mast, the other follows the breeze.
  w=23*sin(4*t)
  v.line(16,34,16,-576,N,16)
  v.line(11,-69,11,-562,C,5)
  v.poly(flag_ribbon(t)[0],R)
  if fold>=1:v.curve([(-12,-509),(-75,-406,-253,-139,-401+w,-87),(-183+w,-86,-145,-156,-12,-90),()],C)
  v.curve([(37,-452),(96,-230,311+w,-263,330,-77),(188,-159,166,-58,37,-96),()],P)
  if fold>=1:
   v.curve([(-43,-370),(-72,-291,-134,-177,-218,-123)],L,6)
   v.flower(-104,-196,43,R,C,14*t)
  v.poly([(-442,-69),(-116,-22),(442,-84),(234,55),(-204,76)],N)
  if rider:
   with v.at():
    v.clip(-55,-400,492,422)
    kitty(v,171,-104+6*sin(t*3),.68,tilt=8*sin(t*2),acting=act('ride',t),tail=False)
  v.poly([(-443,-69),(-123,6),(439,-86),(213,93),(-215,93)],C)
  v.poly([(-443,-69),(-121,5),(210,92),(-215,92)],L)
  v.poly([(439,-86),(42,-14),(213,93)],X)
  v.line(-211,93,211,93,L,6)
  v.line(218,-15,243,-27,R,7)
def boat_pose(u,p):
 # The miniature slides from behind the cloth, initially smaller than its hem.
 # Soften the start of the upward camera ease across the sung phrase.
 age=0 if u<-.044 else (u+.044)**2/.176 if u<.044 else u
 k=arrive(age,.0,.89)
 emerge=S(u,-.373,.004)
 x=1324+141*emerge-184*p
 y=684+(754+17*sin(4*u)+181*(1-k)-684)*emerge
 z=(1+.076*p)*(.148+.332*emerge+.52*k)
 return k,(x,y,z,-4.6+4*sin(u*3.12),u)
def sea_boat(v,u,p):
 v.all(D)
 stars(v,u,81,178,C,21,1,((104,178,806,681),))
 k,boat=boat_pose(u,p)
 f=sat(u/.661)
 if k>0:nimbus(v,1394,398,272*k,0xffffdf98)
 horizon=864-168*k
 sea_line(v,u,horizon)
 x,y,z,angle,_=boat
 wake=S(u,-.119,.362)
 # The water carries each mark, under the bow and behind the cloth.
 if wake>0:
  v.oval(x,y+92*z+5,626*z,23*z,SB,.28*wake)
  for j in range(4):
   g=(u*.8+.25*j)%1
   xx=x+211*z+352*g;yy=max(y+79*z,horizon+77*z)+44*g
   v.bar(xx,yy,120*sin(g*pi),0,C,5,sin(g*pi)*wake)
  for j in range(3):
   v.star(936+89*j,horizon+159+77*j,(17+11*sin(u*3.3+j))*wake,P)
  for j in range(7):
   level=horizon+60+j*16
   v.line(154+67*j,level,257+131*j,level,SB,3,arrive(u,j*.11,.72))
 if u>-.376:boat_eye(v,x,y,z,u,angle,fold=f)
 if f<1:wavecloth(v,u+1.575,f,boat if u>=0 else None,letters=True)
@cue(156.226,'cut',.25,'一角床单，在深蓝色的海上')
def linens(v,u,d,p):
 from brine import lift
 lift(v)
@cue(157.801,'cut',.21,'借一点阳光，做一面帆')
def toyship(v,u,d,p):
 from brine import lift
 lift(v)

@cue(160.085,'cut',.43,'让两个念头做两盏小灯')
def floating(v,u,d,p):
 from foreshore import waterlights
 waterlights(v)
