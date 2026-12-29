"""Hand-keyed tapered silhouette for the five shots with a travelling cat.

Coordinates for the rig are in its own tangent plane, paw contacts in
the filmed world. The unwrapped phase gives a deterministic floor lock
even if an exposure crosses a cycle. See study/steps/ for experiments.
"""
from paper import *
from dataclasses import dataclass

@dataclass(frozen=True)
class Paw:
 side:int
 front:bool
 root:tuple
 joint:tuple
 wrist:tuple
 pad:tuple
 tilt:float
 phase:float
 planted:bool
 lift:float
 contact:tuple

@dataclass(frozen=True)
class Rig:
 rear:tuple
 chest:tuple
 head:tuple
 tip:tuple
 tension:float
 gait:float
 paws:tuple
 origin:tuple
 zoom:float
 theta:float
 turn:float
 height:float

def triangle(A,B,r,s,direction):
 # Two rigid links. Smooth the elbow as the leg approaches full extension.
 x,y=A; dx=B[0]-x;dy=B[1]-y
 L=max(1e-6,hypot(dx,dy));u=dx/L;v=dy/L
 a=(L*L+r*r-s*s)/(2*L)
 a=lerp(a,L*r/(r+s),S(L,r+s-3,r+s+3))
 height2=r*r-a*a
 h=sqrt(.5*(sqrt(height2**2+47**2)+height2))
 h*=direction*.74
 return (x+a*u+v*h,y+a*v-u*h)

def foot(q,front,running,stride):
 duration=(.237 if front else .234) if running else .612
 u=sat((q-duration)/(1-duration))
 sweep=sin(pi*u)
 # The toe recovers along an arc. A little more peel in the forefoot.
 w=sc(u)
 x=stride*(duration*.5-q+w)
 lift=sweep**1.58
 lift*=1+(.14 if front else -.065)*sin(tau*u)
 y=lift*((43 if front else 39) if running else (30 if front else 24))
 angle=(31 if front else 13)*sin(2*pi*u)*sweep+(16 if front else 11)*lift
 return (x,y,q<=duration,angle,u)

def pose(x,y,z,t,stride=232,run=False,ground=None,ang=0,accent=0,look=0):
 q=t%1
 a=radians(ang)
 sn,cs=sin(a),cos(a)
 speed=float(run)
 fall=0.
 if run:
  reach=cos(tau*(q-.446))
  hoist=sin(pi*sat((q-.165)/.56))**2
  fall=hoist*accent
  hx=-68-10*reach; sx=70+10*reach
  hy=-83-10*cos(tau*(q-.458))-fall
  sy=-87-12*cos(tau*(q-.307))-fall
  hxhead=109+10*reach
  turn=1+6*sin(tau*(q-.412))-look*9
 else:
  reach=.07*cos(2*tau*(q+.075))
  hx=-72+3*cos(2*tau*(q+.026))
  sx=73+2*sin(2*tau*(q+.052))
  # Hips crest on their stance leg, shoulder a quarter stride later.
  hy=-85+5.9*cos(2*tau*(q-.045))
  sy=-88+4.8*cos(2*tau*(q-.303))
  hxhead=102+1.9*cos(2*tau*(q-.28))
  turn=-3.8+2.8*cos(2*tau*(q-.395))-look*11
 head=(hxhead,sy*.54+hy*.17-63.7+3.9*sin(tau*q-.35)-6*look-.29*fall)
 root=(hx,hy);chest=(sx,sy)
 paws=[]
 for side in (0,1):
  for front in (False,True):
   lead=((.612 if front else -.048)+.093*side) if run else ((.251 if front else 0)+.5*side)
   ph=(t-lead)%1
   shift,lift,planted,angle,off=foot(ph,front,run,stride)
   # The flat part of each foot follows a fixed X and the actual
   # current height of the ruled line, including its local tilt.
   dx=(79 if front else -68)+shift
   wx=x+z*dx
   wy=ground(wx) if ground else y
   localX=(wx-x)*cs/z+(wy-y)*sn/z
   localY=-(wx-x)*sn/z+(wy-y)*cs/z
   slope=degrees(atan2(ground(wx+1)-ground(wx-1),2)) if ground else 0.
   angle+=slope-ang
   if run:lift+=fall*S(lift,0,9)
   ty=localY-lift
   # Mark the actual plantar surface, then set the ankle a little behind.
   cx=localX+8.5*sin(radians(angle))
   cy=ty-8.5*cos(radians(angle))
   if front:
    anchor=(sx+4*cos(tau*(ph-.033)),sy+2.6*sin(tau*ph))
    wrist=(cx-6-6*sin(off*tau)-shift*.13,cy-14+6*sin(pi*off))
    knee=triangle(anchor,wrist,40,43,-1)
   else:
    anchor=(hx+4.8*cos(tau*ph),hy-1.9*sin(tau*ph))
    wrist=(cx-11-10*sin(pi*off)-shift*.18,cy-20+3*sin(pi*off))
    knee=triangle(anchor,wrist,39,48,1)
   paws.append(Paw(side,front,anchor,knee,wrist,(cx,cy),angle,ph,planted,lift,(wx,wy)))
 return Rig(root,chest,head,(hx-24,hy-12),reach,speed,tuple(paws),(x,y),z,ang,turn,fall)
def link(v,A,B,r,s,ink):
 dx,dy=B[0]-A[0],B[1]-A[1]
 l=hypot(dx,dy)
 if l>abs(r-s)+.03:
  p=atan2(dy,dx)
  w=(r-s)/l
  h=sqrt(1-w*w)
  e,f=cos(p),sin(p)
  xx=e*w+f*h;yy=f*w-e*h
  ax=e*w-f*h;ay=f*w+e*h
  v.poly([(A[0]+r*xx,A[1]+r*yy),(B[0]+s*xx,B[1]+s*yy),(B[0]+s*ax,B[1]+s*ay),(A[0]+r*ax,A[1]+r*ay)],ink,close=True)
 v.dot(*A,r,ink);v.dot(*B,s,ink)

def paw(v,p,ink):
 link(v,p.root,p.joint,19 if p.front else 23,12.2 if p.front else 15,ink)
 link(v,p.joint,p.wrist,12.3 if p.front else 15,8.1 if p.front else 9.0,ink)
 link(v,p.wrist,p.pad,8.3,7.4,ink)
 with v.at(*p.pad,1,p.tilt):
  v.curve([(-7,0),(-6,-6,0,-10,8,-9),(16,-8,20,-1,19,4),(18,9,14,8.5,3,8.5),(-4,8.5,-8,6,-7,0),()],ink)
def tail(v,r,t,c):
 a,b=r.tip
 # Distribute a wave down an inextensible tail. The tip turns last.
 n=13;P=[(a,b)]
 for i in range(n):
  k=(i+.5)/n
  ang=185+90*sin(k*2.16)-67*S(k,.67,1.02)
  ang-=r.gait*(52*sin(k*2.16)-28*S(k,.74,1))
  ang+=(6+9*k)*sin(t*tau*.52-k*2.52)+3.9*cos(t*tau*1.13-k*4.76)
  if r.gait:ang=187+22*sin(2.36*k)-21*S(k,.59,1)+8*sin(t*tau*.52-k*2.53)+15*cos(t*tau-k*2.58)
  a,b=pt(a,b,14.8,ang);P.append((a,b))
 # Midpoint quadratic segments keep the outer contour fluid under rotation.
 p=sk.Path();p.moveTo(*P[0])
 for i in range(1,n):p.quadTo(*P[i],(P[i][0]+P[i+1][0])*.5,(P[i][1]+P[i+1][1])*.5)
 p.lineTo(*P[-1])
 v.path(p,c,20.5);v.dot(*P[-1],10.5,c)
def draw(v,r,t,c=N,hot=R,eyeopen=1,tilt=0,*,face=None):
 with v.at(*r.origin,r.zoom,r.theta):
  tail(v,r,t,c)
  for p in r.paws[:2]:paw(v,p,mix(c,U if c!=U else N,.31))
  x,y=r.rear;X,Y=r.chest
  flex=r.tension*6
  v.curve([(x-34,y+14),(x-49,y-14,x-25,y-46,x+2,y-44),
   (x+57,y-43+flex,X-42,Y-40+flex,X-1,Y-39),
   (X+44,Y-42,X+45,Y+8,X+23,Y+24),
   (X+3,Y+41,X-16,Y+42,X-42,Y+41),
   (x+58,y+42+flex,x+33,y+29,x+13,y+31),
   (x-13,y+34,x-30,y+29,x-34,y+14),()],c)
  for p in r.paws[2:]:paw(v,p,c)
  hx,hy=r.head
  link(v,(X,Y),(hx-8,hy+9),33,34,c)
  with v.at(hx,hy,1,r.turn):
   if face is None:
    ear=8*event((v.t+.21)%2.51,1.19,.233)
    v.curve([(-47,-3),(-56,-31,-54,-63+ear,-50,-68+ear),(-44,-70+ear,-13,-48,-6,-37),
     (11,-36,31,-61,39,-63),(46,-61,47,-30,47,-14),
     (56,-5,55,1,61,9),(60,21,49,24,42,30),
     (25,49,-24,47,-43,28),(-54,16,-54,10,-47,-3),()],c)
    v.oval(0,-2,109,86,c)
    eye=C if c!=C else N
    if eyeopen>.19:
     v.oval(27,0,12.5,15*eyeopen,eye)
     if eyeopen>.62:v.dot(28.7,-.4,2.58,c)
    else:v.curve([(19,1),(24,-3,28,-3,35,1)],eye,3.8)
    v.oval(58,7,11,9,hot)
    v.line(38,16,64,13,c,2.3)
    v.line(37,18,62,23,c,2.3)
   else:face(v,eyeopen)
   v.curve([(-43,30),(-28,38,0,45,27,36)],hot,12)
   # Two flowing strips share a knot and diverge after it.
   a=-36;b=37
   def gust(w):return (8+3*r.gait)*sin(t*tau*1.51-w*2.4)+5*sin(v.t*5.1-w*3.51)
   p=gust(.48);q=gust(1)
   v.curve([(a,b-5),(a-33,b-14+p,a-58,b-33+q,a-99,b-17+q),
    (a-89,b-10+q),(a-96,b+1+q),(a-59,b-14+q,a-41,b+5+p,a,b+4),()],hot)
   v.curve([(a,b-2),(a-27,b+12+p,a-47,b+28+q,a-79,b+14+q),
    (a-64,b+5+q),(a-69,b-1+q),(a-39,b+14+q,a-27,b-3+p,a,b-3),()],hot)
   v.dot(a,b,10.3,hot)

def walk(v,x,y,z,t,c=N,hot=R,outline=False,*,stride=232,look=0):
 r=pose(x,y,z,t,stride,look=look)
 eye=1-max(event((v.t+.67)%3.28,.93,.158),event((v.t+.67)%5.82,5.05,.145))
 draw(v,r,t,c,hot,eye)
 return r
def score_pose(u,ground):
 z=.63;x=-168+735*u
 t=(u-1.429)/.412+.445
 accent=18*(exp(-((t-.445)/.34)**2)+exp(-((t-2.445)/.34)**2))
 a=degrees(atan2(ground(x+1)-ground(x-1),2))
 return pose(x,ground(x),z,t,735*.412/z,True,ground,a,accent),t
def score_bound(v,u,ground):
 r,t=score_pose(u,ground)
 draw(v,r,t)
