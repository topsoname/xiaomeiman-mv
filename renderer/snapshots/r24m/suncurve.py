"""From hands on the sternum to open palms in the sea breeze.
Absolute time, world units before the portrait camera. +Z is toward lens.
"""
from paper import *
from stagebody import Rxyz,vec,Bone
from acting_curves import Curve as K
from indicate import xy,turn
from dataclasses import dataclass

FOCUS=3570.
PIVOT=vec(0.,447.,.0)
XV,YV,Z=np.eye(3)
def unit(v):return v/max(1.e-8,np.linalg.norm(v))
def cs(v):return cos(radians(v)),sin(radians(v))
def length(v):return np.linalg.norm(v)
def arc(a,b,x):
 c,s=cs(x)
 return a*c+b*s
def camera(p):
 f=FOCUS/(FOCUS-p[...,2])
 return p[...,0]*f+1.j*(447.+(p[...,1]-447.)*f)
def inverse(x,y,z):
 h=1.-z/FOCUS
 return np.stack(np.broadcast_arrays(x*h,447.+(y-447.)*h,z),axis=-1)
def rotate(a,b,p):return a*np.cos(np.deg2rad(p))+b*np.sin(np.deg2rad(p))
def delta(a,b):
 return degrees(np.arccos(np.clip(unit(a)@unit(b),-1.,1.)))
def xyz(x,y,z):return np.array([x,y,z],float)

# The first breath closes the fingers on '就是'. A second breath lifts
# the shoulders a little, before the wrists leave the blouse.
LUNG=K(201.87,.25,202.56,.07,203.013,.27,203.566,.84,204.012,.60,
       204.41,.88,204.79,.35,205.276,.459,205.844,.912,206.234,1.,
       206.824,.78,207.586,.15,208.58,.054,209.68,.534,210.039,.59,
       211.548,.07,212.041,.046,213.418,.402,214.502,.234)
CLOSE=K(202.189,.136,202.744,.191,203.077,.12,203.641,.958,203.879,.762,
       204.169,.727,204.489,1.,204.735,.879,205.24,.01,205.379,.0)
LIFT=K(202.282,.122,203.237,.237,203.57,.0,204.234,.207,204.585,.171,204.813,.089,
       205.338,.297,206.044,.73,206.347,.928,207.233,1.,208.287,.907,209.336,.924,
       210.77,.863,212.28,.935,214.274,.96)
ARC=K(204.621,.0,204.973,.037,205.252,.119,205.732,.337,
      206.07,.562,206.446,.814,206.87,.972,207.287,1.,207.922,.986,
      208.772,.978,209.843,.991,211.546,.97,213.217,.983,214.3,.979)
GATHER=K(204.38,.0,204.738,-.022,205.171,.124,205.616,.534,206.026,.96,
         206.276,1.,206.654,.602,207.137,.06,207.453,.0)
FREE=K(204.746,.0,205.14,.087,205.636,.231,206.104,.575,206.574,.896,207.022,1.,
       207.401,.962,208.29,.943,209.637,.986,211.75,.918,213.28,.959,214.306,.963)
SCALE=K(202.03,1.245,203.568,1.301,204.127,1.294,204.774,1.251,205.33,1.171,205.813,1.071,
           206.372,.978,207.488,.935,208.916,.94,210.537,.951,214.43,.957)
TOP=K(202.04,74.,203.61,56.,204.538,63.,205.11,68.,205.832,81.,206.335,99.,207.61,117.,
           210.67,102.,214.45,98.)
TILT=K(201.915,8.31,202.775,7.42,203.628,10.53,204.772,6.44,205.51,3.02,206.87,-1.07,
       207.342,-1.16,208.648,.24,209.738,.52,211.047,1.44,212.945,.68,214.5,.84)
NOD=K(202.11,-7.46,202.871,-6.2,203.607,-11.23,204.271,-6.2,204.776,-7.11,205.781,
       -.27,206.832,4.71,207.487,5.81,208.37,3.99,209.533,4.92,211.027,3.21,212.634,4.29,214.45,3.9)
class Heart:
 def __init__(self,t):
  self.t=t
  a=self.open=ARC(t)
  g=self.hold=CLOSE(t);b=self.breath=LUNG(t)
  i=self.up=LIFT(t)
  self.pos=complex(960.+6.*(i-.5),TOP(t))
  self.scale=SCALE(t)
  base=vec(-10.,827.,.0)
  self.rib=Bone(base,Rxyz(1.25*(.5-i)-.87*b, .93*g+1.38*(1.-a)-1.62*a, .59*g-.78*i),
   base+vec(-2.07*g+4.46*i,4.7*g-8.6*b-8.2*i,8.7*b))
  neck=vec(-1.,431.,18.)
  self.head=self.rib.joint(neck,Rxyz(NOD(t), -3.27*(1.-i)+2.35*a,TILT(t)))
  self.skull=self.head(neck)
 def project(self,p):return self.pos+self.scale*camera(p)
 def shoulder(self,s):
  t=self.t
  a=ARC(t+s*.053)
  b=self.breath
  u=GATHER(t+.087*s)
  g=self.hold
  reach=FREE(t+.04*s)
  return self.rib(vec(s*(191.+14.*a-9.*g+4.72*u),
       541.+s*4.2-18.*reach-14.*u-2.24*b-5.8*g,2.+17.*g+11.*u-16.*reach))

# Target offsets are relative to the upper arm socket, in a side-local
# frame. Positive X is outward from the sternum for both arms.
WX=K(204.56,-124.,204.859,-128.,205.133,-111.,205.41,-69.,205.653,2.,
    205.894,103.,206.274,278.,206.687,404.,207.201,463.,207.9,453.,
    208.39,454.,209.847,457.,211.432,454.,213.53,458.,214.37,456.)
WY=K(204.442,149.,204.797,153.,205.297,166.,205.653,154.,206.144,106.,
    206.637,62.,207.046,26.,207.387,16.,208.17,42.,208.642,46.,
    209.93,29.,211.46,57.,213.448,33.,214.542,37.)
WZ=K(204.534,148.,204.839,154.,205.225,217.,205.743,339.,206.028,386.,
    206.286,367.,206.701,281.,207.223,206.,207.894,220.,208.593,222.,
    209.716,211.,211.435,212.,213.537,209.,214.399,208.)
FLEX=K(204.839,26.,205.196,27.,205.47,14.,205.948,7.,206.317,2.,206.763,1.,
       207.279,6.,207.875,2.,208.332,2.51,209.957,4.2,211.612,1.57,214.431,3.)
TWIST=K(204.34,-1.,204.843,-3.,205.187,7.,205.622,23.,205.941,56.,206.411,104.,
       206.92,127.,207.289,129.,208.21,118.,209.761,124.,211.585,117.,213.54,121.,214.551,122.)
LEAN=K(204.72,4.3,205.191,-2.3,205.636,-9.,206.25,-6.,206.498,-3.,206.926,2.4,
       207.413,4.,208.738,-2.1,209.894,.78,211.462,-3.22,214.4,.7)
UPPER=287.; FORE=244.
@dataclass(frozen=True)
class Spec:
 start:float=.0
 lead:float=.048
 wing:float=.0
 height:float=1.
 stay:float=.0
 rot:float=.0
 difference:float=1.
 skew:float=.0
 lean:float=.0
 wrist:float=.0
normal=Spec(start=.027,lead=.059,wing=2.0,stay=-42.,skew=-.176,lean=-5.4,wrist=-16.51,rot=-2.82,height=1.116)
class Arm:
 def __init__(self,g,side,c=normal):
  self.g=g
  s=self.s=side
  t=self.t=g.t+c.start+s*c.lead
  m=self.mirror=vec(s,1.,1.)
  a=self.open=ARC(t)
  w=self.free=FREE(t)
  h=self.hold=CLOSE(t)
  r=GATHER(t)
  b=g.breath
  self.root=A=g.shoulder(s)
  # The screen-right hand initially rests over the other hand.
  stack=1.-S(t,204.835,205.89)
  x=WX(t)-stack*(9.*h+7.7*s)+c.wing*w
  y=WY(t)+stack*(27.8*s-9.8*h-3.7*b)-c.height*w*15.*s*c.difference
  z=WZ(t)+stack*(34.6*s-4.8*h+6.65)+c.stay*r
  q=np.array((x,y,z))
  d=length(q)
  self.error=max(.0,d-(UPPER+FORE-1.))
  q=unit(q)*min(d,UPPER+FORE-1.)
  d=length(q)
  axis=unit(q)
  self.wrist=B=A+q*m
  pole=vec(.35+.142*stack+.28*r+c.skew,1.,.106+.038*w)
  high=unit(pole-np.dot(pole,axis)*axis)
  l=(d*d+UPPER**2-FORE**2)*.5/d
  self.bendaxis=high
  self.elbow=E=A+m*(axis*l+high*sqrt(UPPER*UPPER-l*l))
  self.upper=unit((E-A)*m)
  self.fore=U=unit((B-E)*m)
  # Only the last few degrees let the light reach the fingertips.
  turnup=S(t,206.21,207.381)
  self.turn=TWIST(t)+(c.rot+11.37*turnup)*w+4.*s*stack
  self.flex=FLEX(t)+(c.wrist+3.36*turnup)*w+1.87*s
  self.lean=LEAN(t)+c.lean*stack+2.2*s*stack
  thumb0=unit(np.cross(Z,U))
  face0=unit(np.cross(thumb0,U))
  p=arc(face0,-thumb0,self.turn)
  v=arc(thumb0,face0,self.turn)
  u=arc(U,p,self.flex)
  self.palm=arc(p,-U,self.flex)
  self.long=arc(u,v,self.lean)
  self.rad=arc(v,-u,self.lean)
 def at(self,x,y,z):
  return self.wrist+self.mirror*(self.long*x+self.rad*y+self.palm*z)
 def local(self,p):return p*self.mirror
 def fingers(self):
  t=self.t
  u,v,n=self.long,self.rad,self.palm
  def build(p,sp,an,ll,curve=(.0,.0,.0)):
   pts=[self.at(*p)]
   for rot,ln,dev in zip(an,ll,curve):
    d=arc(u,v,sp+dev)
    pts.append(pts[-1]+self.local(arc(d,n,rot))*ln)
   return np.array(pts)
  h=self.hold
  u0,c0,d0,g0,b0,o0=(-1.07,5.58,-5.51,9.46,1.03,1.424+.109*self.s)
  r=self.open
  # Thumb, index, middle, ring, little.
  q=[]
  q.append(build((21.6,16.,4.3),19.38-2.4*h+(17.9+u0)*r,[34.-7.*r,22.-3.6*r+c0*r,15.8+(3.6+d0)*r],
      [39.,30.,23.],[7.9+6.4*r,-4.6+g0*r,-2.36-(9.+.83*g0)*r]))
  for j,(base,dims,close,open_,curl) in enumerate([
    ((84.,29.,1.21),(37.,22.6,17.94),2.28,8.7,-1.),
    ((88.,8.75,-.37),(41.,24.,18.),.671,.9,3.4),
    ((81.,-11.21,.97),(38.,23.,17.),.32,-2.6,6.7),
    ((70.,-29.57,5.51),(31.,18.,15.),-2.07,-8.69,10.6)]):
   lag=.046*j+.029
   f=FREE(t-lag)
   catch=GATHER(t-lag)
   spread=lerp(close,open_+(.72,-2.,-1.9,.0)[j]*b0,f)+.68*catch
   add=catch*(5.62+j*1.2)+f*(curl+3.19)
   bend=3.1*h+1.4*self.s
   w=f*o0
   out=event(t,206.43+.062*j,.91)*w
   rake=1.-.56*f
   q.append(build(base,spread,[1.3+bend+.21*add+(-4.4,1.4,1.64,4.)[j]*w,7.1+bend+1.37*add+(4.6,6.,2.13,7.)[j]*w-5.*out,14.2+bend+1.69*add+(-15.,-4.17,-.42,1.3)[j]*w-3.*out],
     dims,[2.3*rake,-3.7*rake,-8.63*rake+1.4*j]))
  return np.array(q)
