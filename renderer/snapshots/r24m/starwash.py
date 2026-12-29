"""A still star field in several depths. Middle-distance points carry
the broad gesture, tiny points only show at the full screening size."""
from paper import *
from indicate import xy
from canis import haze
from math import tanh
from dataclasses import dataclass
from functools import cached_property
COOL=0xff95b1fc
WARM=0xffffdba2
PEARL=0xffd8edff
RIM=0xffb3d6ff
INKS=(C,PEARL,RIM,WARM,PEARL,C,C,COOL,RIM)
def track(x):
 return 934.-.664*x+72.*sin(.005*x+1.93)+122.*sin(.00241*x-.831)
def track2(x):
 return 1017.-.417*x+137.*sin(.00469*x+2.7)
def linefalloff(x,y):
 # Quiet the stars only where the lyrics are actually read.
 q=S(x,968.,1127.)*S(x,1907.,1754.)
 a=S(y,111.,255.)*S(y,480.,399.)*S(x,1605.,1497.)
 b=S(y,378.,469.)*S(y,741.,629.)
 c=S(y,670.,746.)*S(y,882.,794.)
 return max(.0,1.-q*max(.84*a,.915*b,.61*c))

def glow(v,z,w,h,theta,ink,a):
 with v.at(*xy(z),1.,theta,h/w):
  haze(v,0j,w,ink,a)

@dataclass(frozen=True)
class Dust:
 seed:int=263812
 rate:float=1.
 air:float=1.
 diameter:float=1.
 slope:float=1.
 near:float=1.
 tint:int=0xff4464ae
 @cached_property
 def groups(self):
  rng=rseed(self.seed)
  spots=[]
  for i in range(31):
   x=rng.uniform(.0,1920.)
   y=track(x) if i%4 else track2(x)
   z=complex(x,y+rng.gauss(.0,46.))
   spots.append((z,rng.uniform(68.,179.),rng.uniform(21.,86.),rng.uniform(-46.,-17.)))
  return spots
 @cached_property
 def specks(self):
  rng=rseed(self.seed+7)
  out=[]
  for i in range(int(3921*self.rate)):
   n=rng.random()
   x=rng.uniform(-12.,1932.)
   if n<.423:
    y=rng.uniform(-9.,1092.)
   elif n<.742:
    norm=rng.gauss(0.,1.)
    y=(track(x) if n<.69 else track2(x))+norm*(139.+73.*cos(x*.011))
   else:
    q,w,h,theta=rng.choice(self.groups)
    dx,dy=rng.gauss(.0,w*.733),rng.gauss(.0,h*.735)
    x=q.real+cos(radians(theta))*dx-sin(radians(theta))*dy
    y=q.imag+sin(radians(theta))*dx+cos(radians(theta))*dy
   if x<0 or x>1920 or y<3. or y>1079.:continue
   z=x+1j*y
   if abs(z-(1060.+125.j))<82.:continue
   r=.741+rng.random()**2.67*1.642
   strength=rng.uniform(.237,.738)*linefalloff(x,y)
   if n<.43:
    r*=1.09
    strength*=.911
   if r*strength<.22:continue
   out.append((z,r*self.diameter,rng.choice(INKS),min(1.,strength*self.air)))
  return tuple(out)
 @cached_property
 def veil(self):
  rec=sk.PictureRecorder()
  c=rec.beginRecording(sk.Rect.MakeLTRB(-.1,-.1,1920.1,1080.1))
  v=Paper(c,141.266,1.)
  rng=rseed(self.seed-19)
  for j in range(18):
   x=-137.+j*105.
   y=track(x)+22.*sin(j*1.43)
   glow(v,x+1j*y,422.+63.*sin(j*1.23),169.+52.*sin(j*2.12),-33.,self.tint,.09*self.slope)
  for j,(z,w,h,theta) in enumerate(self.groups):
   glow(v,z,w*2.51,h*2.31,theta,COOL if j%3==1 else self.tint,rng.uniform(.035,.114)*self.slope)
   if j%3==2:glow(v,z+56.+46.j,w*1.62,h*.843,theta,D,.136*self.slope)
  # A cool dust lane interrupts rather than bisects the band.
  for j in range(13):
   x=90.+j*89.
   y=track(x)+28.*sin(j*.85)+31.
   glow(v,x+1j*y,219.+73.*sin(j*1.23),46.+24.*sin(j*2.124),-31.,D,.118*self.slope)
  for z,r,hue,a in self.specks:
   v.dot(*xy(z),r,hue,a)
  return rec.finishRecordingAsPicture()
 @cached_property
 def bright(self):
  rng=rseed(self.seed+38)
  pts=[]
  for i in range(round(156*self.near)):
   x=rng.uniform(5.,1915.)
   y=rng.uniform(7.,1071.) if i%2 else track(x)+rng.gauss(.0,144.)
   if not 8.<y<1067.:continue
   z=x+1j*y
   if min((abs(z-a) for a,*_ in pts),default=500.)<54.:continue
   if abs(z-1060.-125.j)<91.:continue
   if 736.<x<1036. and 161.<y<363.:continue
   k=linefalloff(x,y)
   rad=(2.2+rng.random()**1.66*3.42)*self.diameter
   a=rng.uniform(.54,.99)*k
   if rad*a<.76:continue
   pts.append((z,rad,rng.choice(INKS[:7]),a,rng.uniform(1.671,4.21),rng.uniform(-pi,pi)))
  return tuple(pts)
 def flood(self,v,t,static=True):
  if static:v.c.drawPicture(self.veil)
  for i,(z,r,c,a,w,phase)in enumerate(self.bright):
   x,y=xy(z)
   g=.5+.5*sin(t*w+phase)
   amp=.573+.423*g
   if r>3.97:
    haze(v,z,r*(3.43+2.42*g),c,a*.236*amp)
    if i%3!=1:
     v.star(x,y,r*(1.38+1.47*g),c,a,.0,1.23)
   v.dot(x,y,r*(.94+.12*g),c,a*amp)
