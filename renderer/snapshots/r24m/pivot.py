"""The dance on the sun. 3D joint score in the units of the new cel.
Clock zero is the hard cut from the picture of the cat. Positive Z faces us.
A right turn has positive yaw, left on the screen is negative X in neutral.
"""
from stagebody import *
from math import asin,hypot
from acting_curves import Curve as K
from functools import cached_property
#          越     要      轻     轻      地     旋          转
LYRIC=(.12,.36,.58,.79,.99,1.10,1.76)
WA=vec(474,626,0)
X,Y,Z=np.eye(3)
# Keep the preparatory sway, then integrate a smooth push into a glide.
# A raised arm takes an extra beat to open out as the shoulders slow.
def glide(t,a,b,c,d):
 def distance(p,q):
  if t<=p:return 0.
  if t>=q:return t-(p+q)*.5
  r=(t-p)/(q-p)
  return (q-p)*r**3*(1.-.5*r)
 return (distance(a,b)-distance(c,d))/((c+d-a-b)*.5)
stance=K(-.24,44,.2,33,.512,27,.865,33,1.318,37,1.919,34,2.127,28,2.48,23)
spotting=K(-.24,23,.19,18,.52,17,.82,24,1.084,35,1.28,36,1.544,38,1.822,41,2.29,31)
def degree(t):return stance(t)+369*glide(t,.557,1.093,1.433,2.037)
def neck(t):return spotting(t)+344*glide(t,.78,1.202,1.374,1.769)
tilt=K(-.21,-5,.43,3.8,.63,1.46,.87,-2.1,1.36,2.4,1.84,3.7,2.45,-2.6)
toe_roll=K(-.187,6,.308,-4,.675,-12,.967,-18,1.5,-14,1.774,-7,2.212,-19)
bendback=K(-.189,48,.234,70,.704,49,1.132,83,1.440,77,1.723,62,1.874,76,2.34,57)
openarms=K(-.36,-.23,.327,.22,.634,.065,.894,-.46,1.228,.70,1.534,.96,1.87,.53,2.38,.10)
# The shoulders unwind before the pelvis. The arm nearer the camera
# trails past the shoulder a moment before it catches up.
torsion=K(-.145,-8,.403,-14,.761,-7,1.014,2,1.229,10,1.408,4,1.556,4,1.807,-14,2.134,-9.8)
dip=K(-.223,-4,.317,2,.56,-1,.814,8,1.119,-6,1.443,-2,1.71,-5,1.98,.62,2.367,-2.)
rock=K(-.143,-9,.287,-13,.727,-4,.891,-11,1.236,1,1.39,0,1.589,-7,1.807,-16,2.1,-11,2.458,-8)
# In the middle the cloth is still catching up with the previous angle.
def omega(t):return (degree(t+.002)-degree(t-.002))/.004
def safeunit(v):return v/max(1e-9,np.linalg.norm(v))
def delta(a):return ((a+180)%360)-180
def angleof(rot):return degrees(atan2(rot[0,2],rot[2,2]))
def armflow(s):return 15.*(S(s.t,.746,1.161)-S(s.t,1.555,1.932))
def centered(t):return S(t,.162,.78)*(1.-S(t,1.87,2.57))
class Dance:
 def __init__(self,t,raw=False):
  self.t=t;self.spin=degree(t);self.torso=self.spin+torsion(t)
  self.head=neck(t) if not raw else self.spin
  self.speed=omega(t);self.fling=max(0,self.speed/710)
  self.bank=tilt(t)
  self.lean=dip(t)
  self.hip=Rxyz(0,self.spin,0)@Rxyz(.25*self.lean,0,.48*self.bank)
  self.chest=Rxyz(0,self.torso,0)@Rxyz(self.lean,0,self.bank)
  self.throat=WA+self.chest@vec(-3,-306,-3)
  self.face=Rxyz(0,self.head,0)@Rxyz(.52*self.lean-4,0,rock(t))
  self.skull=self.throat+self.face@vec(-2,-157,6)
  self.legs=[self.leg(side) for side in (-1,1)]
  self.arms=[self.arm(side) for side in (-1,1)]
 def leg(self,s):
  t=self.t
  # The screen-right leg carries the balance. Turnout and the direction
  # of the toe are both functions of the same anatomical knee plane.
  phase=Rxyz(0,self.spin,0)
  hip=WA+self.hip@vec(59*s,111,-8)
  if s==1:
   # The pin is on the ball of the shoe. Turn the hip until a
   # constant-length chain reaches the pin. Ease off outside the turn.
   phase=Rxyz(0.,self.spin+4.1+1.4*cos(t*4.16),0.)
   flexion=-12.-14.*event(t,.542,.553)
   reach=vec(0,366)+Rxyz(flexion)@(vec(0,299)+Rxyz(toe_roll(t))@vec(0,77,103))
   target=phase.T@(WA-hip)+vec(7.,0.,-9.)
   alpha=asin(target[2]/hypot(reach[1],reach[2]))-atan2(reach[2],reach[1])
   beta=asin(-target[0]/(Rxyz(degrees(alpha))@reach)[1])
   weight=.76+.24*centered(t)
   x=lerp(6+6.7*event(t,.542,.553),degrees(alpha),weight)
   y=lerp(3.6+self.bank*.58,degrees(beta),weight)
   upper=phase@Rxyz(x,0,y)
   lower=upper@Rxyz(flexion)
   shoe=lower@Rxyz(toe_roll(t))
  else:
   out=1.8-2.83*self.fling
   turn=Rxyz(0,out,0)
   upper=phase@turn@Rxyz(-2.5+7.05*event(t,.491,.57),0,13.3-5.4*self.fling)
   lower=upper@Rxyz(-bendback(t),0,0)
   shoe=lower@Rxyz(-6.5+6*event(t,1.271,.833),0,0)
  knee=hip+upper@vec(0,366,0)
  ankle=knee+lower@vec(0,299,0)
  heel=ankle+shoe@vec(0,76,-32)
  toe=ankle+shoe@vec(0,75,137)
  return Limb(s,hip,knee,ankle,heel,toe,upper,lower,shoe)
 def arm(self,s):
  t=self.t
  a=openarms(t-(.078 if s<0 else 0))
  pull=a*15+17*event(t,1.011, .663)+(12 if s<0 else -2)*event(t,1.145,.39)
  upperrot=Rxyz(0,self.torso,0)
  shoulder=WA+self.chest@vec(131*s,-224,-4)
  lift=(32 if s<0 else 49)+pull
  swing=(6 if s<0 else -8)-s*(7.31+armflow(self))+s*10.9*event(t,.342,.76)
  upper=upperrot@Rxyz(0,s*swing,0)@Rxyz(-9+1.2*self.lean,0,-s*lift)
  fore=upperrot@Rxyz(0,s*swing+4*s,0)@Rxyz(10+3.87*sin(t*4.78+s),0,-s*(lift+8))
  hand=fore@Rxyz(7.45+3.5*sin(6*t+.85*s),0,s*(12+9.1*sin(4.83*t+s)))
  elbow=shoulder+upper@vec(0,212)
  wrist=elbow+fore@vec(0,198)
  palm=wrist+hand@vec(0,65)
  tip=wrist+hand@vec(0,151)
  return Limb(s,shoulder,elbow,wrist,palm,tip,upper,fore,hand)
 def skirt(self,a,f=1.):
  # A sample on the actual cloth, measured in fractions of a seam.
  a,f=np.broadcast_arrays(a,f)
  rings=self.cloth
  i=np.mod(a*286/tau+143.,286)
  j=np.clip(f*44,0,43.999999)
  x,y=i.astype(int),j.astype(int)
  p=lerp3(rings[y,x],rings[y,x+1],i-x)
  q=lerp3(rings[y+1,x],rings[y+1,x+1],i-x)
  return lerp3(p,q,j-y)
 @cached_property
 def cloth(self):
  t=self.t
  A=np.linspace(-pi,pi,287)[None,:]
  V=np.linspace(0,1,45)[:,None]
  flare=max(0,(omega(t-.082)*.65+omega(t-.163)*.35)/710)**.91
  wind=.596+.203*sin(4.33*t+.83)-.21*event(t,.412,.763)+.31*event(t,1.371,.745)-.57*event(t,1.06,.529)
  swing=.45*(degree(t)-degree(t-.142))-.23*(degree(t-.08)-degree(t-.24))
  a=A+np.deg2rad(self.spin-(swing+3.*wind)*V**1.46)
  left=-np.sin(a);back=np.cos(a)
  gust=wind+np.sin(3.3*t-2.4*V)*.16
  # The wrap is turned back and the underfold sinks in. Keep the
  # repeated motif oblique. This softens as the turn opens it.
  p=A*13.+.24
  rib=-np.cos(p)+.45*np.sin(p)+.22*np.sin(2*p)
  d=rib*(1.-.22*flare)
  tilt=1.51*np.sin(3*a+3.4*t-2.3*V)+.91*np.cos(2*a-4.16*t+2.06*V)
  radius=100+np.sin(4.07*V)*27+(264+97*flare)*V+.4*V*17*tilt
  radius+=d*(1.5+13*V**1.2)+V**4*(41.-24*flare)+np.sin(8.6*V)*7.3
  X=-radius*left+129*gust*V**2.13-12.*V*np.sin(7*V)
  Z=radius*back*(.80+.027*V)-22*V+V**2*16*np.sin(5*A+t*3.94)
  Y=V*(393-118*flare)+5*(1.-V)*np.cos(A)+30.*np.sin(3.25*V)*(1.-flare*.46)
  Y-=V**1.96*(-64*left*gust+16*d+14*tilt)
  Y-=24*np.sin(V*5.36-.1)*V*left+11*np.sin(2.74*t+A+2*V)*V
  path=np.stack((X,Y,Z),axis=-1)
  # Start at the pinned band and constrain all forty-four links in
  # each contour to one common length. No elastic fabric on the spin.
  delta=np.diff(path,axis=0)
  ds=np.linalg.norm(delta,axis=-1,keepdims=True)
  result=np.empty_like(path)
  result[0]=path[0]+WA
  result[1:]=result[0]+np.cumsum(delta/ds*(479./44.),axis=0)
  return result
 @cached_property
 def y0(self):
  leg=self.legs[1]
  return max(leg.Q[1],leg.end[1])
 @cached_property
 def position(self):
  # Subtle floating photography, like the cat in the previous photo.
  t=self.t
  bob=event(t,1.,.893)
  b=self.legs[1]
  bx,by=project(b.terminal+b.C@vec(0.,77.,103.))
  h=904-17*event(t,.456,.775)+23*bob+21*event(t,1.641,.84)
  s=h/1536.
  dx=960-(bx-474)*s*.53-6*sin(t*2.3)*(1.-.76*centered(t))
  dy=1002-s*(by-1528)-5.1*sin(t*3.45)+12*event(t,.458,.774)-12*event(t,1.01,.894)
  return dx,dy,s
 def world(self,V):
  x,y,s=self.position
  return np.array([x,y])+s*(project(V)-np.array([474,1528]))
@dataclass
class Limb:
 s:int
 root:object
 joint:object
 terminal:object
 Q:object
 end:object
 A:object
 B:object
 C:object
 @property
 def order(self):return self.joint[2]*.6+self.terminal[2]*.4
