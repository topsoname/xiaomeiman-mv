"""A melody becomes a row of flowers and ultimately a star field."""
from prints import *
from cut import *
from curiosity import act
from music import hit,bands

@cue(101.485,'melody',1.047,'旋律 · 从五线谱上走过去')
def staff(v,u,d,p):
 from melody import staff as score
 score(v)

@cue(104.553,'bottlesong',.914,'把一点一滴收在玻璃罐里')
def rainjar(v,u,d,p):
 from bottlesong import blue
 blue(v)
@cue(106.292,'cut',.1,'三颗露珠')
def three(v,u,d,p):
 v.all(C)
 for i in range(3):
  f=v.t-Q['collect'][1][6+i]
  if f<-.2:continue
  k=fly(f,-.18,.40,1.22)
  x=448+512*i;y=544+44*cos(4*u-1.3*i)
  co=[N,R,U][i]
  with v.at(x,y,k,-14+i*13+4*cos(5*u-1.5*i)):
   v.dot(0,0,216,co)
   v.arc(0,0,191,209,23,C,14)
   v.dot(-93,-165,9,C)
   v.char('小美满'[i],0,0,223,C,'m900')
   v.arc(0,0,233,-45,136,co,3,.8)
  if i!=1:
   v.star(x-142,y+213,45*k,co,1,f*34)
   v.flower(x+179,y-193,63*k,co,C,f*44)
  else:v.flower(x,y+288,59*k,R,C,50*u)
 glints(v,960,522,1802,979,17,R,6,1.58)

def garland(v,x,y,r,t,p,seed):
 # A rosette of alternating cherry petals, leaves, buds and warm pinpoints.
 with v.at(x,y,r/500,7*t):
  for i in range(18):
   v.push(0,0,1,i*20)
   k=fly(t,.012*i-.08,.52)
   if k>0:
    shy=S(v.t,110.081,110.331) if i==8 else .0
    v.line(277,0,lerp(327+68*k,278.,shy),0,N,5,1.-shy)
    v.star(335-52.*shy,0,(13+10*sin(t*4+i))*k*(1.-shy),N)
    if i%2==0:
     if i!=8 or v.t<110.047:v.flower(443,0,(69+7*sin(t*3+i))*k,R if i%4 else U,C,i*15+t*37)
    else:
     leaf(v,397,6,159*k,21*sin(t*2+i),N,C,.81)
     v.dot(475,-38,10*k*(1.-S(v.t,110.089,110.209) if i==9 else 1.),R)
    v.dot(300,38,10*k,R if i%2 else U)
   v.end()
  v.dot(0,0,282,C)
  v.dot(0,0,282,N,1,5)
  v.dot(0,0,266,R,1,2)
  for i in range(10):v.arc(0,0,247,36*i-23*t,24,U,5)
@cue(107.811,'flower',.47,'花样 · 旋转的印纹')
def ornaments(v,u,d,p):
 v.all(C)
 v.sing('pattern',393,381,112,N,'m700',1.19,0,2,how='bloom')
 v.sing('pattern',446,609,203,[R,R],'m900',1.08,2,4,how='bloom')
 v.sing('pattern',748,634,96,N,'m700',1,4,5,how='rise')
 x=1397+19*sin(2*u)
 garland(v,x,518,463+17*p,u,p,36)
 v.sing('pattern',x,522,160,N,'m900',1.07,5,how='pop',r=-10+8*p)
 v.star(x+66,658,33*arrive(u,1.4,.41),R,1,tau*u)
 v.star(x-62,392,23*arrive(u,1.28,.32),U,1,tau*u)
 v.line(202,816,202+582*arrive(u,.37,1.04),816,N,2)
 v.flower(202+582*arrive(u,.37,1.02),816,25*fly(u,0,.48),R,C,u*175)
 if v.t>=110.047:
  from sunlace import window
  window(v,v.t,x,3)
@cue(110.888,'cut',.18,'太阳先眨了眨眼')
def delight(v,u,d,p):
 from glee import day
 day(v,u)
@cue(114.003,'silvered',1.134,'打扮平凡的一天')
def mirror(v,u,d,p):
 from vanity import dressing
 dressing(v,u,p)
@cue(116.917,'hem',.939,'合身 · 裁缝线绕成裙摆')
def couturier(v,u,d,p):
 from spool import original
 original(v,u,d,p)
@cue(120.184,'thread',1.024,'绣线引着它挑中红领结')
def favourite(v,u,d,p):
 from spool import current
 current(v)
 if v.t>=122.579:
  from pinwhorl import glint
  glint(v,v.t)
@cue(123.913,'attentive',1.176,'抬头 · 耳畔那一点红')
def kindness(v,u,d,p):
 from pinwhorl import room
 room(v,v.t)
