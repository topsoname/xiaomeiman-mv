"""Rays follow the contact. The upward rays read after the hand has
lifted away, leaving the small flower its own arc on the way to the hairpin."""
from paper import *
import gesture
from math import atan2,degrees,pi,sin
import marzipan39 as fingers
from dataclasses import dataclass,replace
@dataclass(frozen=True)
class Breath:
 start:tuple=(0,0,0,0,0,0,0,2235.27,2241.12,2243.33,2242.56,2241.02,2239.73,2240.59)
 decay:float=.0
 lift:float=0.
 width:float=1.
 shot:int=0
offsets=Breath()
def note(i,n,x,y,z,g):
 # values in the sugar plane, angles measured from the right
 a=offsets.start[i]
 if not a:return (x,y,z,g)
 b=2248.02+(i%4)*2.28
 if n<=a or b<=n or (i==9 and offsets.shot==1):return
 u=res(n,a,b)
 rot=degrees(atan2(y,x))
 size=sin(pi*sc(u))**.762
 d=299.+offsets.lift+51.*(1.-(1.-u)**1.66)
 if i==7:
  rot-=5.8;d+=12.
 if i==8:rot-=7.4;d+=15.
 if i==9:rot+=5.6;d+=33.
 px,py=gesture.pt(0,0,d,rot)
 return px,py,size*offsets.width,rot
class Pen:
 def __init__(self,v):
  self.page=v;self.n=v.t*60.;self.inarc=True
 def __getattr__(self,x):return getattr(self.page,x)
 def line(self,x,y,X,Y,c,w=3,a=1):
  if self.inarc and c==R and 214.-.02<=abs(complex(x,y))<=346.02 and w<=7.201 and a==1:
   j=round(degrees(atan2(y,x))*14./360.)%14
   if offsets.start[j]:
    b=note(j,self.n,x,y,w,0)
    if b is None:return
    x,y,k,angle=b
    r=k*(39.+32.*(.5+.5*sin(77*j)))
    X,Y=gesture.pt(x,y,r,angle)
    w=7.2*k*(.80 if j==9 else 1.)
  self.page.line(x,y,X,Y,c,w,a)
 def star(self,x,y,rad,c=R,a=1,r=0,thin=.95):
  if self.inarc and c==C and 222.98<=abs(complex(x,y))<=355.02 and rad<=18.01:
   j=round(degrees(atan2(y,x))*14./360.)%14
   if offsets.start[j]:
    b=note(j,self.n,x,y,rad,r)
    if b is None:return
    x,y,k,_=b
    rad=(15.27 if j==8 else 18.)*k
  self.page.star(x,y,rad,c,a,r,thin)
def install():
 if getattr(gesture.cotton,'_floss39',False):return
 fingers.k=fingers.Grip(steps=(9.4,-13.,-12.),spread=(.0,-1.,-4.),curl=(-.86,-1.47,-.88),cast=.487,
     band=.722,glow=.67,soft=1.013,reach=.739)
 fingers.install()
 f=fingers.hand.fore
 def edge(v,g):
  if isinstance(v,Pen):v.inarc=False
  f(v,g)
 fingers.hand.fore=edge
 old=gesture.cotton
 def openhand(v,u,pin=True):
  if 2225.6<60*v.t<2255.6:v=Pen(v)
  old(v,u,pin)
 openhand._floss39=True
 gesture.cotton=openhand
