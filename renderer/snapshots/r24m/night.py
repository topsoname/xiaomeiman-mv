"""Night exteriors, stars and astronomical events."""
from prints import *
MN=0xff293d79
SB=0xff658fea
def stars(v,t,count=76,seed=42,ink=C,drift=13,bright=1,avoid=(),size=1):
 rng=rseed(seed)
 for j in range(count):
  x=(rng.uniform(0,2290)+t*drift*(.73+rng.random()))%2290-160
  y=rng.uniform(-12,1100)
  k=sin(t*rng.uniform(1.31,3.36)+j*23)
  r=rng.uniform(1,4)*size
  a=(.64+.33*k)*bright
  if any(ax<=x<=bx and ay<=y<=by for ax,ay,bx,by in avoid):continue
  if j%7==0:
   v.star(x,y,(9+6*k)*size,P if j%3==0 else ink,a,12*sin(.31*t+j),1.28)
  else:v.dot(x,y,r,ink,a)
def comet(v,t,x0,y0,x1,y1,sz=43,color=P,tail=.29):
 if t<-.1 or t>1+tail:return
 k=sat(t)
 x=lerp(x0,x1,k);y=lerp(y0,y1,k)
 theta=degrees(atan2(y1-y0,x1-x0))
 a=arrive(t,0,.12)*(1-S(t,.95,1.09))
 with v.at(x,y,1,theta):
  w=hypot(x1-x0,y1-y0)*max(0,k-sat(t-tail))
  v.poly([(-w,-1),(0,-sz*.11),(0,sz*.11)],color,0,.76)
  v.line(-w*.64,sz*.24,-w*.17,sz*.24,color,2,a)
  v.star(0,0,sz*a,color,1,45-theta+64*t,1.15)
  v.dot(0,0,sz*.17*a,C)
def lagoon(v,u,y,x,seed=15,ink=MN,top=U,margin=0,shine=1.):
 v.box(-100-margin,y,2150+margin,1250,ink)
 v.line(-10-margin,y,1950,y,top,3,.74)
 glittering(v,u,y,x,seed,top,shine)
def glittering(v,u,y,x,seed,top,shine=1.):
 rng=rseed(seed)
 for j in range(110):
  z=rng.random()**1.4
  xx=(rng.uniform(-50,2257)+32*u*(1+2*z))%2360-145
  yy=y+(1090-y)*z
  w=19+z*177
  l=cos(tau*z*5.34+u*(3+z))*.23+.54
  v.bar(xx,yy,w*l,0,top if j%3 else D,1+z*5,.56)
 if shine<.001:return
 for j in range(53):
  z=rng.random()**1.6
  xx=rng.uniform(-1,1)*(115+192*z)+x
  yy=y+6+z*(1120-y)
  k=.56+.45*sin(2*u+j)
  v.line(xx-(17+z*45)*k,yy,xx+(17+68*z)*k,yy,C if j%3 else P,2+z*11,(.91*k+.07)*shine)
  if j%7==0:v.star(xx,yy,(8+15*z)*k,C,shine,0,1.56)
def ray(v,a,rad0,rad1,x,y,col,alpha,sw=2):
 xy0=pt(x,y,rad0,a);xy1=pt(x,y,rad1,a)
 v.line(*xy0,*xy1,col,sw,alpha)
def nimbus(v,x,y,r,bright=C):
 v.dot(x,y,r,bright)
 v.dot(x,y,r*1.09,bright,.37,2)
 v.dot(x,y,r*1.28,bright,.21,2)
def paper_moon(v,x,y,r,rot,fg=C,shape=.72):
 # Subtraction produces a single genuine vector crescent, including the points.
 with v.at(x,y,r/200,rot):
  v.disc(-91*shape,-74*shape,192,True)
  v.dot(0,0,200,fg)
def sparkle_ring(v,x,y,r,n,turn=0,ink=P):
 for j in range(n):
  a=j*360/n+turn
  f=1 if not j%2 else .47
  v.star(*pt(x,y,r*(1.06+.06*sin(radians(3*a)))),f*21,ink,1,turn+21*j)
