"""An upward glance over the left shoulder.
The cat turns under one lamp. A real near ear passes in front of the temple,
then the far one appears. A very long lens matches the drawn portrait.
"""
from paper import *
from footwork import World,profile,cardinal,studio,Rxyz,vec,smoothpipe
from acting_curves import Curve as K
from functools import lru_cache
from dataclasses import dataclass

INK=0xff142445
BISCUIT=0xffffefdc
DARK=0xff0f2041
BERRY=0xfffa5737
PIXEL=3.
STAGE=(-378.,-402.,756.,750.)
CAM=(0.,0.,1.e7)

@lru_cache(None)
def cheeks():
 # Horizontal sections of the skull. The two cheeks are softly flattened
 # where they meet the ruff. The muzzle has its own extended profile.
 return profile([(-64.,.2,.2,-2),(-62,20,21,-2),(-54,40,48,1),
   (-43,56,63,2),(-30,66,76,2),(-17,73,80,1),
   (-7,75,80,0),(3,77,81.4,0),(21,78.6,81.2,.3),(33,74,77,1.55),
   (44,65,69,2.22),(53,52,60,2.87),(61,37,44,3.62),(66,21,26,4),
   (68.3,4,8,4),(68.4,.1,.1,4)],7)

def snout(x,y):
 bridge=10.9*np.exp(-.5*((x/18.)**2+((y-8.)/6.4)**2))
 jowl=8.1*np.exp(-.5*((x/43.)**2+((y-21.)/18.)**2))
 return bridge+jowl
def atlas(y,k):
 P=cheeks()
 return np.interp(y,P[:,0],P[:,k])
def spot(x,y,off=0.):
 # Positions of the eyes and whiskers on the forward-facing surface.
 rx=atlas(y,1)
 c=np.sqrt(np.maximum(0.,1.-(x/rx)**2))
 z=atlas(y,3)+atlas(y,2)*c+snout(x,y)*c**4+off
 return np.stack(np.broadcast_arrays(x,y,z),-1)
def key(a,y):
 x=atlas(y,1)*np.sin(a)
 c=np.cos(a)
 z=atlas(y,3)+atlas(y,2)*c+snout(x,y)*np.maximum(c,0.)**4
 return np.stack(np.broadcast_arrays(x,y,z),-1)

@dataclass
class View:
 yaw:float=59.65
 pitch:float=25.8
 roll:float=-2.33
 eyelid:float=1.
 focus:float=0.
 flick:float=0.
 breath:float=0.
 def __post_init__(self):
  self.R=Rxyz(self.pitch,self.yaw,self.roll)
 def place(self,v):
  return (v@self.R.T)*PIXEL
 def cheek(self,w):
  phi=np.linspace(-pi,pi,105)[None,:]
  y=cheeks()[:,0,None]
  w.fabric(self.place(key(phi,y)),BISCUIT,20,9.48)
 def ear(self,w,s):
  # A pair of unequal, rounded cones with the inner faces set forward.
  sig=self.flick*(.68 if s==1 else 1.)
  E=Rxyz(-7.,s*(38.-sig*7.),s*(4.+sig*21.))
  root=vec(s*46,-34.,8.)
  nodes=profile([(-18.,8.,7.,-8.,0.),(-8.,22.,19.,-4.,0.),(1,26,23,0,0),(14.,28,21.,2.,.8),(30,24,14.,5.,1.4),
        (45,17.4,10.,8.,2.4),(56,11.,7.,12.,2.6),(62,4.,3.75,15,2.9),(63,.1,.1,15.,3.)],6)
  def local(ax,inc=0.):
   rad,x,b,dx,dz=nodes.T[:,:,None]
   A=(x+inc)*np.sin(ax)+s*dx
   B=(b+inc)*np.cos(ax)+dz
   return self.place(root+np.stack(np.broadcast_arrays(A,-rad,B),-1)@E.T)
  a=np.linspace(-pi,pi,57)[None,:]
  shell=local(a)
  w.fabric(shell,BISCUIT,20,9.9)
  if s<0:
   # Patch is painted into the near concha. Its dark reverse rolls
   # into view as the ear turns away.
   swing=S(self.yaw,78,179)
   n=nodes[:,0,None]
   a=np.linspace(-1,1,47)[None,:]
   rise=47.+24.*swing
   span=np.sqrt(np.clip((rise-n)/10.,0.,1.))
   band=-.21-1.38*swing
   width=(.813+1.936*swing)
   inc=np.minimum(.64,np.maximum(0.,rise-n)*.131)
   inner=local(band+a*span*width,inc)
   w.fabric(inner[(n[:,0]<=rise)],INK,20,8.4)
 def iris(self,w,x,y):
  # Project the pupil on the tangent plane of the eye, allowing it to
  # disappear into the silhouette on a turn. Highest at the bridge.
  e=self.place(spot(x,y,.35))
  e[2]+=PIXEL*13
  u=S(self.yaw,60,101)
  theta=radians(32+21*u+self.roll)
  c,s=cos(theta),sin(theta)
  visibility=1.-S(self.yaw,84,108)
  if visibility<=.01:return
  def coord(dx,dy,Z):
   p=np.stack(np.broadcast_arrays(dx*c-dy*s,dx*s+dy*c,Z),-1)
   return e+PIXEL*p
  if self.eyelid>.01:
   a=np.linspace(-pi,pi,53)[None,:]
   r=np.linspace(0.,1.,3)[:,None]
   dx=r*np.cos(a);dy=r*np.sin(a)
   k=visibility
   sc=self.eyelid
   w.fabric(coord(dx*10.36*k,dy*8.33*sc*k,.0),INK,20,8.4)
   if sc>.28:
    f=2.89*S(sc,.28,.88)
    w.fabric(coord((dx*f-2.1)*k,(dy*f-2.1*sc)*k,2.),0xfffff6e8,20,8.4)
  if self.eyelid<.54:
   q=np.linspace(-1,1,27)
   k=(1.-S(self.eyelid,.07,.54))*visibility
   pen=PIXEL*(3.72-3.41*abs(q)**2)*k
   smoothpipe(w,coord((q*10.66)*visibility,(-2.7+4.6*q*q)*k,1.),pen,INK,20,8)
 def face(self,w):
  # Painted patches of iris adhere to the curve of the head. No
  # expression is visible through the far cheek.
  def disk(x,y,a,b,col,off):
   theta=np.linspace(-pi,pi,49)[None,:]
   r=np.linspace(0.,1.,9)[:,None]
   dx=r*a*np.sin(theta);dy=r*b*np.cos(theta)
   G=self.place(spot(x+dx,y+dy,off))
   w.fabric(G,col,20,8.4)
  for s in (-1,1):
   x=s*35.+2.6*self.focus;y=-5.4
   if s>0 or self.yaw>117:continue
   self.iris(w,x,y)
  disk(0.,6.82,6.76,3.62,INK,1.35)
  for s in (-1,1):
   a=cardinal([(0,16.2),(s*3.,20.9),(s*8,22.4),(s*13.,21.),(s*16.,17.4)],5)
   presence=(1.-S(self.yaw,68,92)) if s==-1 else (1.-S(self.yaw,32,57))
   if presence>.01:
    smoothpipe(w,self.place(spot(a[:,0],a[:,1],.54)),PIXEL*2.91*presence,INK,20,8)
   for i in range(3):
    h=np.linspace(0.,1.,27)
    x=(43.+(1.-.025*i)*28*h-2*i)*s
    y=9.+i*5.1+(-6.5+2*i)*h+(9.+1*i)*h*h+1.5*self.breath*h*h
    tip=np.maximum(0.,h-.5)*2
    arc=spot(x,y,.59)
    # Continue the taper clear of the cheek in 3D. From behind the
    # narrow tips can be seen on either side of the silhouette.
    extra=np.array([(25-2*i)*s,5.1*(i-1),-7.])
    flare=S(self.yaw,115,178)
    arc+=flare*tip[:,None]**1.3*extra
    pen=PIXEL*np.sin(np.linspace(.001,3.136,len(h)))**.79*2.91
    gleam=mix(INK,0xffb4dbff,S(self.yaw,139.,162.))
    smoothpipe(w,self.place(arc),pen,gleam,20,8)
 def neck(self,w,c):
  # A second smooth mass in the same depth group as the head. No line
  # at the join. The red ribbon occludes the supporting neck from below.
  x,y=c
  d=PIXEL
  p=profile([(411,16,16),(433,44,34),(453,41.4,38),(468,40,37),(481,42,36),(493,39,34)])
  t=np.clip((p[:,0]-425)/49.,0.,1.)
  dx=(347.-x)*t+3.8*t*t
  a=np.linspace(-pi,pi,57)[None,:]
  X=dx[:,None]+p[:,1,None]*np.sin(a)
  Z=p[:,2,None]*np.cos(a)-2.
  Y=p[:,0,None]-y-(X-dx[:,None])*.251*t[:,None]
  w.fabric(np.stack([X,Y,Z],-1)*d,BISCUIT,20,9.48)
 def studio(self,center=None):
  w=World(None)
  self.cheek(w)
  if center is not None:self.neck(w,center)
  for s in (-1,1):self.ear(w,s)
  self.face(w)
  return studio().image(w,0.,STAGE,CAM)
 def draw(self,v,x=335,y=429,seated=False):
  import cv2
  a=self.studio((x,y) if seated else None)
  # Area-resolve the multisample stage before depositing it on the
  # native plate. This keeps edges as soft as the neighbouring ink.
  b=cv2.resize(np.asarray(a),(504,500),interpolation=cv2.INTER_AREA)
  b=cv2.GaussianBlur(b,(5,5),.82)
  img=sk.Image.fromarray(b,a.colorType(),a.alphaType(),copy=False)
  with v.at(x,y,1./PIXEL):
   v.c.drawImageRect(img,rect4(*STAGE),sampler('linear'))

# Direction changes are led by the near ear. The chest stays over the two
# planted paws while the head traces a shallow arc round the scarf.
turn=K(-.21,60,.26,58,.628,63,.93,57.8,1.061,65,1.207,113,1.347,165,1.578,198,
        1.85,191,2.099,193,2.385,199,2.756,204,3.165,194,3.55,188)
elev=K(-.4,25.1,.52,29.2,.786,30.42,1.026,23.2,1.175,15.2,1.282,15.9,
       1.648,31.1,1.92,28.3,2.248,31,2.494,24,2.93,6.,3.259,9.,3.63,13.)
bank=K(-.37,-2,.51,-5,.993,-1.,1.22,2.38,1.48,-5.7,1.634,-9.1,1.91,-6.1,2.43,-8.2,2.88,-3.3,3.58,-6.6)
earmove=K(-.22,.14,.36,0,.578,.38,.687,.18,.884,.96,1.079,-.05,1.223,.31,1.64,.12,1.878,-.15,
           2.008,.06,2.368,.0,2.644,.74,2.795,.06,3.24,.17)
look=K(-.37,-.43,.584,-.35,.721,.58,.9,.61,1.062,.0,1.4,0.)
squint=K(-.33,1.,.247,.98,.354,0.,.393,0.,.5,1.,1.048,1.,1.174,.0,1.484,0.)
centerx=K(-.37,333,.39,334,.658,336,.996,331,1.215,317,1.541,328,1.82,333,2.164,331,2.855,322,3.18,325,3.67,331)
centery=K(-.37,427,.392,427,.753,419.,1.014,422.,1.257,429.,1.641,417.,1.945,422.,2.23,420.,2.958,431.,3.574,426.)
def pose(u):
 return (View(turn(u),elev(u),bank(u),squint(u),look(u),earmove(u),cos(u*6)),
         (centerx(u),centery(u)))
@lru_cache(None)
def mask():
 return shape((208,248),(427,253),(425.7,420),(423,468),(392,479),
   (361,486,338,490,316,495),(302,491,284,484,277,480),(215,466),())
def show(v,p):
 q,xy=p
 with v.at():
  v.clipshape(shape((121,251),(451,251),(452,481),(395,478.8),(376,480,340,495,315,495),
         (152,516),(140,468),()))
  q.draw(v,*xy,True)
 # The cloth lies over the short neck and behind the round cheek.
 v.curve([(312.,496.),(334.,496.,379.,478.,394.,478.)],INK,4.55)
