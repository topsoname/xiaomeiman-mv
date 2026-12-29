"""A real open paper hull and a small passenger, rolling into sight."""
from night import *
from canvasail import spin
from math import asin
SHEET=157.801
def pair(z):return z.real,z.imag
WIND=125.
K=tau/1570.
OMEGA=pi/B-K*WIND
G=(OMEGA*OMEGA)/K
K2=tau/646.
def water(t,x):
 # Opposing current in the moving camera. One broad crest on 温.
 a=(OMEGA+WIND*K)*(t-1.249)-K*x
 b=(sqrt(G*K2)+WIND*K2)*(t-.528)-K2*x
 return -26.7*cos(a)-4.26*cos(b)
def balance(u,span=199.):
 a=0.
 for _ in range(5):
  r=span*cos(a)
  bow,stern=water(u,-r),water(u,r)
  a=asin((stern-bow)*.5/span)
 return a,.5*(bow+stern)
class Skiff:
 def __init__(self,u,m=0):
  self.u=u
  self.p=p=sat((u+.044)/2.345)
  self.glow=S(u,-.079,.614)
  self.horizon=h=864.-167.*S(u,-.265,.683)
  self.z=z=.226+.786*S(u,-.395,.813)+.069*p
  self.x=x=2097.-592.*S(u,-.979,.227)-205.*p
  self.roll,self.dip=balance(u)
  self.heel=.032*sin(4.13*u+.81)+.006*sin(8.65*u)
  self.heading=angle=radians(-27.+16.*S(u,-.292,.751)+4.2*sin(3.2*u+.705))
  self.down=down=.18+.083*S(u,-.217,.448)-.044*S(u,1.375,2.18)
  self.m=m
  if m==1:self.heading*=.58;self.down*=1.18
  if m==2:self.heading=-self.heading
  # Orient the open deck first. Its cross-section retains the low paper crease.
  self.lens=spin(0,self.down)@spin(1,self.heading)
  self.drift=spin(2,self.roll)@spin(0,self.heel)
  self.R=self.lens@self.drift
  self.fog=3.51e3
  self.y=y=h+z*(61.+self.dip*cos(down))
  self.O=np.array([x,y])
  # Project the luff in the same view as the deck.
  A=self.at(16.,-511.,0.)
  B=self.at(16.,-103.,0.)
  D=(B-A)/408.
  self.seat=seat=B-16.*D/1j+103.*D
  self.boat=seat.real,seat.imag,abs(D),degrees(atan2(-D.real,D.imag)),u
  self.pole=seat
 def camera(self,p):
  a=p@self.lens.T
  dist=a[...,2]
  return self.O+self.z*a[...,:2]/(1.+dist[...,None]/self.fog)
 def project(self,p):
  return self.camera(np.asarray(p)@self.drift.T)
 def reflect(self,p):
  a=np.asarray(p)@self.drift.T
  a[...,1]=2.*(72.-self.dip)-a[...,1]
  return self.camera(a)
 def sea(self,x,d=-93.):
  x=np.asarray(x)
  phase=(OMEGA+WIND*K)*(self.u-1.249)-K*x
  secondary=(sqrt(G*K2)+WIND*K2)*(self.u-.528)-K2*x
  y=72.-26.7*np.cos(phase)-4.26*np.cos(secondary)-self.dip
  return self.camera(np.stack([x,y,np.full_like(x,d,dtype=float)],axis=-1))
 def at(self,x,y,d):
  return complex(*self.project([x,y,d]))
 def xyz(self,z):
  return self.at(z.real,z.imag,0.)
 def polygon(self,v,P,c,sw=0,a=1.):
  v.poly(self.project(P),c,sw,a,not sw)
 def mast(self,v):
  from h_sail import flag_ribbon
  x,y,z,tilt,u=self.boat
  with v.at(x,y,z,tilt):
   v.line(16,34,16,-576,N,16)
   v.line(11,-69,11,-562,C,5)
   v.poly(flag_ribbon(u,.57+.43*S(u,.481,.769)+.201*event(u,.475,.501))[0],R)
   # The small, unbleached staysail is secured to the spar under
   # the trailing pennant. The same double hem runs on both sails.
   luff=311.+19.*sin(4.*u)
   v.line(17.,-415.,38.,-415.,C,5.4)
   v.line(17.,-129.,38.,-129.,C,5.4)
   v.curve([(31.,-455.),(109.,-293.,luff-7.,-279.,330.,-88.),
            (188.,-159.,166.,-58.,31.,-96.),()],P)
   v.line(40.,-409.,40.,-115.,0xffffedba,3.65)
   for e in (-129.,-415.):
    v.dot(40.,e,5.83,C)
    v.line(17.,e,40.,e,R,2.68)
   v.curve([(56.,-395.),(150.,-276.,luff-38.,-275.,315.,-109.)],0xffffedba,3.44,.87)
 def inside(self,v):
  self.left=L0=(-450.,-89.,0.)
  self.right=R0=(445.,-89.,0.)
  self.F=F0=(-91.,-27.,-154.)
  self.H=H0=(-91.,-27.,154.)
  self.lo=lo=(-211.,93.,-87.)
  self.hi=hi=(211.,93.,-87.)
  self.polygon(v,[L0,H0,R0,F0],N)
  self.polygon(v,[L0,H0,R0],MN)
  self.polygon(v,[L0,H0,R0],L,3.2*self.z)
 def outside(self,v):
  A0,B0,F0,lo,hi=self.left,self.right,self.F,self.lo,self.hi
  self.polygon(v,[A0,lo,hi,B0,F0],C)
  self.polygon(v,[A0,lo,hi,F0],L)
  # A thumb-sized warm fold along the raised stern.
  Q=lerp(np.array(F0),np.array(B0),.34)
  self.polygon(v,[B0,Q,hi],X)
  self.polygon(v,[A0,F0,B0],C,3.*self.z)
  self.polygon(v,[F0,Q,lerp(Q,np.array(B0),.49)],0xffd09163,2.91*self.z,.78)
  self.polygon(v,[lo,hi],L,4.35*self.z)
  tag=lerp(np.array(Q),np.array(B0),.51)
  dx=lerp(.86*tag+.14*np.array(hi),.93*tag+.07*np.array(hi),.5)
  self.polygon(v,[dx,dx+[21.,-3.,6.]],R,5.85*self.z)
  self.polygon(v,[dx+[33.,-5.,10.],dx+[42.,-6.,12.]],R,5.85*self.z)
 def sail(self,z):
  x,y,q,a,u=self.boat
  return x+y*1j+q*z*complex(cos(radians(a)),sin(radians(a)))
 def rider(self,v):
  from curiosity import act
  z=self.z
  t=self.u
  c=self.at(158.,-105.+5*sin(t*3),-27.)
  with v.at(*pair(c),z,self.boat[3]+5*sin(t*2)):
   kitty(v,0,0,.68,tilt=4.*sin(t*2),acting=act('ride',t),tail=False)
 def ferrule(self,v):
  # Two short loops fasten the cloth to the pole, from hem to spar.
  x,y,z,a,u=self.boat
  with v.at(x,y,z,a):
   for i,h in enumerate((-466.,-204.)):
    f=S(u,.375+.051*i,.553+.067*i)
    if f>.001:
     v.line(-27.+43.*(1.-f),h,16.,h,N,4.*f)
     v.line(12.,h,22.,h,R,7.*f)
     v.dot(-26.+42.*(1.-f),h,5.65*f,P)
 def print(self,v):
  import deckhand
  self.inside(v)
  self.mast(v)
  self.ferrule(v)
  deckhand.seat(v,self)
  self.outside(v)
  deckhand.paws(v,self)
  rail,end=deckhand.railing(self)
  axis=(end-rail)/abs(end-rail)
  with v.at(*pair(rail),self.z,deckhand.turn(axis)):
   v.clip(-580.,-710.,1400.,708.)
   v.c.rotate(-deckhand.turn(axis))
   v.c.scale(1./self.z,1./self.z)
   v.c.translate(-rail.real,-rail.imag)
   deckhand.under(v,self)
