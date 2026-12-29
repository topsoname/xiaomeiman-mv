"""Carry the warm light on the back of the whale out of the darkroom.
The moon falls behind the rider. Her finger returns that light to the flower.
"""
from paper import *
from relay import pool,tint
from voyage_whale import pathxy
import voyage,windflower,rideleg
from vane_fluke import notch,Wings,Feather,air
BEGIN=173.39
LAST=176.42
AMBER=0xffffc470
RIM=0xffffe2ac
MILK=0xfffffdf6
ICE=0xffd8efff
DEEP=0xff638fcf

def push(t,l,m,r):
 return S(t,l,m)*(1.-S(t,m,r))
def rise(t):
 return S(t,.001,.361)*(1.-S(t,2.682,2.932))
def stroke(v,a,b,colors,values):
 brush=sk.Paint(pm(WH))
 brush.setShader(sk.GradientShader.MakeLinear([a,b],colors,values))
 v.c.drawPaint(brush)
def vault(v,u,x,y,r):
 a=rise(u)
 if a<.001:return
 # A little blue at the zenith; leave an uninterrupted area for the type.
 stroke(v,(960.,-18.),(960.,994.),
    [tint(0xff294baf,.165*a),tint(0xff6d9bf7,.068*a),
     tint(0xffa4dbf5,.457*a),tint(0xffb7ebff,.7*a)],
    [0.,.32,.738,1.])
 pool(v,x,y,2.281*r,2.18*r,ICE,.166*a)
 pool(v,x,y,r*1.433,r*1.462,RIM,.26*a)
 # Slender strips of high cloud. Motion of the far atmosphere is slower
 # than the rolling banks under the whale. Each contour is hand-weighted.
 for j,(X,Y,h,w) in enumerate(((-87.,417.,12.,227.),(300.,339.,5.,107.),
     (1104.,443.,8.1,171.),(1464.,306.,12.,254.),(1625.,342.,4.8,93.))):
  X+=u*(44.+4.8*j)
  Y+=4.13*sin(u+1.8*j)-u*(8.3+j)
  if not -263.<X<1908.:continue
  with v.at(X,Y,w*.0065,-3.7+j*1.14,h*.15):
   v.curve([(-2.,-.82),(44.,-3.,71.,-4.,116.,-1.83),
            (134.,-.43,157.,-.07,178.,.18),
            (132.,3.31,34.,2.6,-2.,-.82),()],ICE,a=.168*a)

def moonshine(v,x,y,r,t):
 a=rise(t)
 if a<.002:return
 # Give the moon its own plane so it doesn't fuse with the cream back.
 with v.at():
  v.disc(x,y,r-.8)
  stroke(v,(x-46.,y-r),(x+46.,y+r),
    [tint(RIM,.19*a),tint(0xffffe39d,.46*a),
     tint(0xffffc878,.6*a),tint(0xffffdf96,.41*a)],[0.,.43,.836,1.])
  pool(v,x-.34*r,y-.45*r,r*.99,r*1.27,WH,.48*a)
 v.arc(x,y,r-3.92,-174.,98.,MILK,3.83,a*.87)
 v.arc(x,y,r+3.92,-109.,38.,RIM,1.3,a*.53)

def colorband(q,lo,hi,base,tilt,thickness,ink,opacity,t):
 x=q.stations
 f=np.clip((x-lo)/(hi-lo),0.,1.)
 m=(x>=lo)&(x<=hi)
 uv=base+tilt*(f-.5)
 cur=q.top+(q.bottom-q.top)*uv
 w=thickness*np.sin(pi*f)**1.21*(.91+.117*np.cos(t*1.46+f*5.))
 top=q.surface(cur-w)[m]
 bot=q.surface(cur+w)[m]
 if len(top)>1:q.v.path(pathxy(np.r_[top,bot[::-1]],True),ink,0.,opacity)
def backlight(q,t,a):
 # Long bands are measured around the moving elliptical sections, not
 # sliding over screen space. The amber ridge echoes the earlier breach.
 colorband(q,-480.,357.,.208,.042,.096,RIM,.516*a,t)
 colorband(q,-467.,-44.,.191,.101,.041,WH,.926*a,t)
 colorband(q,-439.,-321.,.212,.021,.011,RIM,.791*a,t)
 colorband(q,44.,367.,.201,.059,.046,WH,.852*a,t)
 colorband(q,-193.,288.,.476,.049,.08,ICE,.347*a,t)
 colorband(q,-466.,309.,.866,.063,.041,DEEP,.37*a,t)
 colorband(q,-397.,-72.,.82,.021,.012,ICE,.774*a,t)
 colorband(q,11.,348.,.751,.056,.017,MILK,.657*a,t)
 # Damp upper surface catches the first warm light, then gives way to the finger.
 k=push(t,.21,.631,1.134)*a
 if k>.001:
  pt=S(t,.28,1.077)
  X=-452.+161.*pt
  colorband(q,X-75.,X+36.,.143,.026,.026,AMBER,.84*k,t)
  b=np.interp(X,q.stations,q.top)
  h=np.interp(X,q.stations,q.bottom)
  x,y=q.skin(X,b+(h-b)*.145)
  pool(q.v,x,y,59.,31.,AMBER,.26*k)
  q.v.star(x,y,10.8*q.scale,AMBER,k,-16.+23.*pt,1.19)
  q.v.star(x,y,7.3*q.scale,WH,k,-16.+23.*pt,1.19)

def eyelight(q,t,a):
 roll=event(q.clock,.67,.23)
 a*=1.-S(roll,0.,.54)
 if a<.002:return
 X,Y=q.skin(-251.,.19)
 Z=q.skin(-222.,.19)
 k=hypot(*(Z-[X,Y]))/29.
 with q.v.at(X,Y,k,degrees(atan2(Z[1]-Y,Z[0]-X)),k*(1.-roll)):
  q.v.oval(3.15,4.6,7.98,5.1,0xff5f93d9,.733*a)
  q.v.dot(4.2,4.32,1.83,RIM,.993*a)

def wink(q):
 # One eyelid moves through the close. Crossfading a dark iris and the
 # closed curve made both contours turn grey on the middle frames.
 a=event(q.clock,.67,.23)
 if a<.0001:return False
 v=q.v
 X,Y=q.skin(-251.,.19);Z=q.skin(-222.,.19)
 k=hypot(*(Z-[X,Y]))/29.
 with v.at(X,Y,k,degrees(atan2(Z[1]-Y,Z[0]-X))):
  shape=S(a,.228,.91)
  h=(12.-10.07*S(a,.0,.922))
  def at(f):
   c=np.cos(f)
   return np.stack((c*11.,np.sin(f)*h+shape*(6.-5.12*c*c)),axis=1)
  v.path(pathxy(at(np.linspace(.0,tau,52)),True),q.ink)
  if shape>.54:
   v.curve([(-10.,1.),(.0,1.+10.*shape,11.,1.)],q.ink,3.68*S(shape,.54,1.))
  if a<.72:
   v.dot(-3.,-3.*h/12.+shape*4.33,3.9*(1.-S(a,.0,.72)),q.bright)
  for j in range(3):v.line(13+j*7,16,9+j*7,23,q.accent,3.8)
 return True

def glint(v,t,x,y,tip):
 a=S(t,.916,1.166)*(1.-S(t,1.759,2.323))
 if a<.001:return
 pressure=push(t,1.177,1.391,1.617)
 pool(v,x,y,81.,76.,AMBER,(.11+pressure*.21)*a)
 if pressure>.001:
  i,j=tip
  pool(v,i,j,51.,46.,AMBER,.44*pressure)
  pool(v,i,j,19.,17.,WH,.58*pressure)
  # The same two radiating strokes will return when the paw catches it.
  for m,ang in enumerate((114.,141.)):
   s=res(t,1.238+.024*m,1.574+.017*m)
   energy=sin(pi*s)
   if energy<.004:continue
   X,Y=pt(x,y,40.+18.*out(s)+5.*m,ang)
   v.bar(X,Y,(10.2+4.4*m)*energy,ang,0xfff7a745,3.41*energy**.36,.952*energy**.38)

def install():
 if getattr(windflower,'_vane_light',False):return
 windflower._vane_light=True
 class Sky(windflower.Whale):
  def tail(self):
   v=self.v
   if not BEGIN<v.t<LAST:return super().tail()
   self.wings=Wings(v)
   self.v=self.wings
   try:super().tail()
   finally:self.v=v
  def fin(self,i):
   v=self.v
   if i>0 or not BEGIN<v.t<LAST:return super().fin(i)
   amount=rise(v.t-BEGIN)
   wing=Feather(v,self,amount)
   self.v=wing
   try:super().fin(i)
   finally:self.v=v
   wing.rim(v.t-BEGIN)
  def draw(self):
   super().draw()
   if hasattr(self,'wings'):
    t=self.v.t-BEGIN
    notch(self,self.wings,rise(t))
    air(self,self.wings,t,rise(t))
   return self
  def abdomen(self):
   super().abdomen()
   if BEGIN<self.v.t<LAST:
    u=self.v.t-BEGIN;backlight(self,u,rise(u))
  def eye(self):
   if not (BEGIN<self.v.t<LAST and wink(self)):super().eye()
   if BEGIN<self.v.t<LAST:
    u=self.v.t-BEGIN;eyelight(self,u,rise(u))
 windflower.Whale=Sky
 disk=voyage.moon
 def moon(v,x,y,r,t,*rest,**kw):
  if BEGIN<v.t<LAST:vault(v,v.t-BEGIN,x,y,r)
  disk(v,x,y,r,t,*rest,**kw)
  if BEGIN<v.t<LAST:moonshine(v,x,y,r,v.t-BEGIN)
 voyage.moon=moon
 petals=windflower.scatter
 def scatter(v,t,x,y):
  if BEGIN<v.t<LAST:
   p=windflower.tether(t)
   glint(v,t,*p[:2],(x,y))
  petals(v,t,x,y)
 windflower.scatter=scatter
