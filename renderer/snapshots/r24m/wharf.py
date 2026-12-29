"""The two silhouettes on a seat with daylight underneath.
All distances inside the rig are in original cel units. +Z faces the lens.
The hips and the palm are at independent depths in the plane of the seat.
"""
from paper import *
from footwork import World,studio,profile,BONE,MILK,NAVY,sock,slipper,smoothpipe,Rxyz,vec
from dangle import angle
from types import SimpleNamespace

WINDOW=(65.,770.,614.,890.)
AXIS=(512.,950.8)
def knee(scene,t,s):
 # Left/right in the seated actor's own frame. The viewer sees her back.
 a,w=angle(scene,t,s)
 # The sea at night is seen obliquely. She turns on the seat so
 # the receding tip of one shoe stays clear of the nearer heel.
 if scene=='day':width,veer,yaw,spin,point=73,-.45,3.7,-3.7,-30.
 else:width,veer,yaw,spin,point=75,.17,-6.,-7.,-25.
 A=vec(376+width*s,928,-376+8*s)
 B=Rxyz(0.,yaw+180.,0.)@Rxyz(a,0.,-4.22+veer*s)
 ankle=A+B@vec(0.,476.,0.)
 # Relax the heel a few frames after changing direction.
 q,h=angle(scene,t-.096,s)
 point-=q*.32+.030*h
 foot=B@Rxyz(point,spin*s,-3.5*s)
 return SimpleNamespace(joint=A,terminal=ankle,B=B*1.115,C=foot*1.115,s=-s)

def shin(w,l,g,back=True):
 s=l.s
 w.form(l.joint,l.B,(1,0,2),profile([
   (-24,37,42,0,0),(4,39,43,0,0),(37,37,39,-1.,-1.),
   (78,42,48,-1.,-7.),(121,45,52,-1.64,-10.5),(163,44,48,.83,-9.),
   (218,38,42,1.36,-6.5),(274,29,32,1.2,-2.6),(329,22.6,24,.6,-1.),
   (391,19.,21.,0.,0.),(428,16,18,0,0)]),BONE,g,4.)
 sock(w,l,g+1)
 if not back:
  slipper(w,l,g+2)
  return
 for top,r,d,k in [(-58,28.7,30.1,1),(-28,27,27,-1)]:
  a=np.linspace(-1.49,1.49,33)
  q=np.stack((r*np.sin(a),top+7*np.cos(1.78*a+.66*s*k),-d*np.cos(a)-1.23),1)
  smoothpipe(w,l.terminal+q@l.B.T,np.sin(np.linspace(.02,3.13,len(a)))*3.66,NAVY,g+1,7)
 slipper(w,l,g+2,True)

def model(scene,t):
 w=World(None)
 for s in (-1,1):shin(w,knee(scene,t,s),4+2*s)
 return w
def calves(v,cam,scene,t,edge=5.2,window=WINDOW):
 img=studio().image(model(scene,t),edge,window,cam)
 from wakeglint import wash
 filter_=sk.Paint(ColorFilter=wash()) if scene!='day' and SIDELIGHT==6 else None
 v.c.drawImageRect(img,rect4(*window),sampler('best'),filter_)

# Remove the static legs while keeping the small folds under the actual hem.
@lru_cache(None)
def edge():
 return shape((238,1065),(260,1056),(268,1041,268,1037,274,1037.3),
    (294,1043,306,1063,333,1056.8),(341,1057,358,1062,367,1065),
    (374,1047),(384,1033,404,1026,431,1028.4),
    (442,1029,450,1040,457,1053),(492,1072),(533,1577),(139,1577),())
@lru_cache(None)
def plate():
 import cv2
 pix=np.zeros((1200,1024,4),np.uint8)
 s=sk.Surface.MakeRasterDirect(sk.ImageInfo.Make(1024,1200,sk.ColorType.kRGBA_8888_ColorType,
                        sk.AlphaType.kPremul_AlphaType),pix,pix.strides[0])
 return pix,s,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11))

SIDELIGHT=6
def pair(v,rim=True,scene='day',u=None):
 import cv2,purring as cat
 if u is None:u=v.t-55.034
 pix,surface,brush=plate()
 c=surface.getCanvas()
 c.clear(0)
 q=Paper(c,v.t)
 with q.at():
  for exclude in (edge(),cat.unhook(),cat.old_ear()):
   q.clipshape(exclude,True)
  if scene=='day':
   import waterside
   waterside.pose(q,u)
  else:
   q.art('together',0,0,1536,0,0)
 cat.ear(q,u,scene)
 cat.rump(q)
 cat.tail(q,cat.wrap(u,scene))
 # An evenly inked rim on the outside. Keep internal gaps between fingers.
 if rim and SIDELIGHT:
  from wakeglint import details
  return details(v,surface,pix,scene!='day',SIDELIGHT)
 if rim:
  alpha=pix[...,3].copy()
  dilate=cv2.dilate(alpha,brush)
  bright=cv2.GaussianBlur(dilate,(3,3),.57)
  reflected=sk.Image.frombytes(bright.tobytes(),(1024,1200),
            sk.ColorType.kAlpha_8_ColorType,sk.AlphaType.kPremul_AlphaType)
  v.c.drawImage(reflected,0,0,sampler('best'),pm(C))
 v.c.drawImage(surface.makeImageSnapshot(),0,0,sampler('best'))
class Seat:
 def __init__(self,camera,night=False):
  self.camera=camera
  self.night=night
 def uv(self,x,y,z):
  a,b,f=self.camera
  return a+(x-a)/(1.-z/f),b+(y-b)/(1.-z/f)
 def shape(self,v,p,c,w=0):
  v.poly([self.uv(*i) for i in p],c,w,close=True)
 def block(self,v,a,b,y,h,f,r,front,top,side):
  for x in [a,b]:
   if (x==a)==(x>self.camera[0]):
    self.shape(v,[(x,y,r),(x,y,f),(x,y+h,f),(x,y+h,r)],side)
  self.shape(v,[(a,y,r),(b,y,r),(b,y,f),(a,y,f)],top)
  self.shape(v,[(a,y,f),(b,y,f),(b,y+h,f),(a,y+h,f)],front)
 def bench(self,v,lo=-558,hi=1428):
  c=U if self.night else N
  a=0xff2e467a if self.night else 0xff295091
  b=0xff18264d if self.night else D
  for x in (lo+103,hi-203):
   for z in (-125,88):
    self.block(v,x,x+81,1004,711,z,z-92,c if z>0 else a,a,b)
   self.block(v,x-22,x+102,991,115,115,-227,c,c,b)
  self.block(v,lo+57,hi-57,990,64,84,1,c,c,b)
  self.block(v,lo,hi,955,44,136,-239,c,J,b)
  for z in (-121,-13,94):
   v.line(*self.uv(lo,955,z),*self.uv(hi,955,z),a,3.2)
  v.line(*self.uv(lo,955,136),*self.uv(hi,955,136),C,3.8)
  for x in (lo+143,hi-161):
   for j in (-1,1):v.dot(*self.uv(x+j*23,1027,85),7,L)
 def shadows(self,v):
  for x,y,z,w,h in ((395,955,5,529,28),(773,955,-3,183,16),(708,955,-1,163,16)):
   v.oval(*self.uv(x,y,z),w,h,D,.81)
def sit(v,x,y,h,u,scene='day',horizon=465,focus=2050,plank=(),crossing=False,covered=False):
 s=h/1536.
 cam=((960.-x)/s+AXIS[0],(horizon-y)/s+AXIS[1],focus/s)
 seat=Seat(cam,scene!='day')
 with v.at(x,y,s):
  v.c.translate(-AXIS[0],-AXIS[1])
  if not crossing or v.t<166.124:
   with v.at():
    if covered or crossing:
     # The shin turns around the *far* edge. The top of the cylinder is
     # inside the seat and must remain behind its solid front apron.
     _,front=seat.uv(0.,976.,136.)
     v.clip(-1100.,front,2800.,1800.)
    # Preserve the subpixel phase at 1.5 times the drawing resolution.
    window=(-225.,770.,646.,890.) if crossing else WINDOW
    calves(v,cam,scene,u,window=window)
  seat.bench(v,*plank)
  seat.shadows(v)
  if not crossing or x-512*s<2280:pair(v,True,scene,u)
