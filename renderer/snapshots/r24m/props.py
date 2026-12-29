"""Printed objects whose paths change with the song."""
from graphics import *
def printdots(v,x,y,w,h,c,step=14,rad=2,fade=1):
 # groups drawn in one call per row for repeatable subpixel geometry
 for j in range(int(h/step)):
  yj=y+j*step;z=rad*(1-j*step/h)**fade
  if z<.22:break
  pts=[sk.Point(x+i*step+step*.5*(j%2),yj) for i in range(int(w/step))]
  v.c.drawPoints(sk.Canvas.kPoints_PointMode,pts,pm(c,1,z*2))
def raybursts(v,x,y,r0,r1,num,c,t,spin=4,w=4,seed=10):
 rng=rseed(seed)
 for i in range(num):
  a=360*i/num+t*spin
  start=r0*rng.uniform(.94,1.08)
  end=r1*rng.uniform(.84,1.03)
  v.line(*pt(x,y,start,a),*pt(x,y,end,a),c,rng.uniform(.36,1.15)*w)
def servecamera(v,x,y,z,t,click=0):
 # turntable with a body and top dial, centre of the shutter button at x = -224
 with v.at(x,y,z):
  v.oval(0,207,973,57,N,.14)
  camera(v,0,0,turn=t*18,click=click)
def tower(v,x,y,z,active=0,glow=1):
 with v.at(x,y,z):
  v.box(-23,-657,46,1090,N)
  v.sq(0,0,227,636,N,65)
  v.sq(0,0,208,615,C,55,1,5)
  for j in range(3):
   yy=-197+197*j
   v.dot(0,yy,85,0xff35486E)
   if j==active:
    c=(R,P,U)[j]
    v.dot(0,yy,85,mix(c,N,.09))
    v.dot(0,yy,75,c)
    v.arc(0,yy,64,190,62,C,6,.66)
    for k in range(8):
     a=k*45+15
     if abs(cos(radians(a)))>.6:
      v.line(*pt(0,yy,129,a),*pt(0,yy,129+32*glow,a),c,6,glow)
   else:v.arc(0,yy,68,202,69,C,4,.23)
  for i in [-1,1]:
   for j in [-1,1]:v.dot(83*i,278*j,3,C)
from trolley import car as train
def village(v,u,night=False,cat=False,driftx=36):
 sky,dark,sun1,light,water,ac=(D,D,P,L,N,U) if night else (L,N,R,C,U,R)
 v.all(sky)
 sx=1294+37*sin(u*.5);sy=350+19*sin(u)
 v.dot(sx,sy,175,sun1)
 if night:
  glints(v,960,237,1900,466,46,C,30,1)
  v.dot(sx-64,sy-47,155,sky)
 else:clouds(v,u,C,-21)
 v.poly([(-40,510),(110,440),(442,504),(614,394),(901,512),(1342,531),(1596,474),(1867,420),(2001,524),(2001,645),(-80,633)],U if night else J)
 sea(v,525,water,C if not night else L,N,u,642,90,sx,105)
 coast(v,366-u*driftx,655,1.20,dark,light,ac)
 boat(v,967+u*60,724+7*sin(2*u),.91,C,D,R)
 if not night:flock(v,u,743,300,1.05,N,166)
 town(v,u,1103,-driftx*2,10,True,night)
 town(v,u,1160,-driftx*4.6,11,False,night)
 if cat:
  v.box(-100,950,2120,430,N)
  walkingcat(v,840+u*154,951,.96,u,light,R)
def reel(v,y,h,color=N,holes=C,direction=1,offset=0):
 v.box(-1,y,1922,h,color)
 for j in range(-2,35):
  x=(j*66+v.t*171*direction+offset)%2376-236
  v.sq(x,y+23,37,22,holes,3)
  v.sq(x,y+h-23,37,22,holes,3)
def perforations(v,x,offset,color=C,count=19,step=66,wide=22):
 for j in range(count):v.sq(x,(j*step+offset)%(step*count)-55,wide,step*.55,color,4)
def fallingrain(v,u,n=27,c=U,x0=0,w=1920,vy=595,h=1080,seed=13,lean=-.29,a=1):
 rng=rseed(seed)
 for j in range(n):
  cond=rng.uniform(.74,1.28)
  x=x0+(rng.random()*w+u*vy*cond*lean)%w;y=(rng.random()*(h+143)+u*vy*cond)%(h+143)-88
  length=rng.uniform(16,70)
  v.line(x,y,x+length*lean,y+length,c,rng.uniform(3,10),a)
def cloudfish(v,x,y,z,c=C,ink=N,rot=0):
 with v.at(x,y,z,rot):
  v.curve([(-201,-12),(-175,-127,-12,-85,99,-26),(144,-2,172,-1,190,-12),(170,-37,168,-70,180,-87),(189,-55,216,-47,216,-16),(230,-36,273,-33,296,-20),(276,-13,249,-2,224,1),(178,50,122,54,27,65),(-131,94,-228,70,-201,-12),()],c)
  v.curve([(-45,46),(-13,100,26,122,89,104),(44,90,45,59,26,41)],c)
  v.dot(-135,7,6,ink)
  v.curve([(-197,25),(-177,43,-140,47,-115,37)],ink,3)
  v.star(-28,-45,14,ink)
from eyelid import lash
def tear_drop(v,x,y,z,c=U,light=C,angle=0):
 with v.at(x,y,z,angle):
  v.curve([(0,-83),(-8,-35,-55,-1,-55,31),(-55,101,55,101,55,31),(55,-1,8,-35,0,-83)],c)
  v.oval(-22,26,12,24,light);v.dot(-18,48,4,light)
def breeze_lines(v,u,c,y=600,f=1,seed=5,n=6):
 rng=rseed(seed)
 for j in range(n):
  ty=y+rng.uniform(-407,391)
  p=shape((-420,ty),(352,ty-241,876,ty+251,1406,ty),(1699,ty-130,1724,ty-192,2516,ty+12))
  end=((u*rng.uniform(.44,.85)+rng.random())%1.53)
  v.trace(p,end,c,rng.uniform(1,4),f,end-rng.uniform(.18,.56))
