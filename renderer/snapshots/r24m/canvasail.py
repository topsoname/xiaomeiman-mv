"""Two returns and a final diagonal. The sun shines through the hem."""
from night import *
from math import acos
def turning(x,a,b):
 # Ease the projected edge of a turning panel. Near the profile the
 # angle moves more slowly and the ink on its back remains legible.
 return acos(min(1.,max(-1.,1.-2.*sc(S(x,a,b)))))/pi
import linen
from linen import Bolt
from moonwake import blend
W=1576.
H=669.
SIDE=(W-H)/W
LIP=(W-2.*H)/W
NORM=np.array([1.,-1.,0.])/sqrt(2.)
def Q(axis,a):
 x,y,z=axis
 G=np.array([[0.,-z,y],[z,0.,-x],[-y,x,0.]])
 return np.eye(3)+sin(a)*G+(1.-cos(a))*(G@G)
def spin(axis,a):
 return Q(np.eye(3)[axis],a)
def bend(Z,R,hinge):
 return (Z-hinge)@R.T+hinge
class Sheet:
 def __init__(self,u,boat,kind=2):
  self.t=t=u+1.575
  self.u=u
  self.boat=boat
  self.kind=kind
  x,y,z,tilt,_=boat
  self.air=air=S(u,.673,.975)
  self.lock=lock=S(u,-.19,.492)
  self.a=a=turning(u,-.172,.10)
  self.b=b=turning(u,-.049,.33)
  self.d=d=turning(u,.33,.673)
  self.A=spin(1,-a*pi)
  self.B=spin(1,pi*b)
  self.C=Q(NORM,-pi*d)
  self.base=base=Bolt(t,slack=1.-S(u,-.313,-.173))
  self.scale=lerp(1.,z*408./H,lock)
  pop=event(u,-.183,.631)
  tilt0=lerp(.571+.018*sin(3.4*t),0.,lock)
  yaw0=lerp(.054*sin(3.77*t+1.89)+.085*sin(2.9*t-.52),0.,lock)
  roll0=lerp(radians(-6.+4.6*ease(t/1.5)),radians(tilt),lock)
  pitch=tilt0-.363*pop
  yaw=yaw0+.347*pop
  angle=roll0+.13*pop
  self.view=spin(2,angle)@spin(1,yaw)@spin(0,-pitch)
  # The center of the hem at the right edge is the axis of the move.
  # Arrive at the two canvas loops on the mast before taking the wind.
  end=np.array([x,y,0.])+z*(spin(2,radians(tilt))@[-21.,-307.,0.])
  begin=base.grid(.5*W,0.)
  up=60.*event(u,.067,.366)
  dart=47.*event(u,.085,.372)
  self.pivot=lerp(begin,end,lock)+np.array([35.*pop-dart,-126.*pop-up,0.])
  if air>0:
   # The final triangle keeps its full length when it takes the wind.
   self.rr=np.linspace(0.,1.,385)
   t=self.rr[1:]-1./768.
   theta=air*((.904+.193*sin(4.11*u-1.06))*np.sin(t*1.24*pi+.6)-.31*t+.11)
   self.ribbon=np.r_[0,np.cumsum(np.exp(1j*theta))*H/384.]
  self.pitch=.247
 def cold(self,f,k,face):
  x,y=np.broadcast_arrays(W*np.asarray(f),.5*H*(np.asarray(k)+1.))
  z=np.stack([x,y,np.zeros_like(x)],axis=-1)
  if face==0:z=bend(z,self.A,[LIP*W,0.,0.])
  if face<2:z=bend(z,self.B,[SIDE*W,0.,0.])
  if face==2:z=bend(z,self.C,[W,0.,0.])
  return z
 def shape(self,f,k,face):
  z=self.cold(f,k,face)
  if self.air>0. and face==3:
   r=(W-z[...,0])/H
   d=np.interp(r,self.rr,self.ribbon)
   z[...,0]=W-d.real
   z[...,2]=d.imag
  return z
 def map(self,f,k,face=3):
  if self.u<=-.313:return self.base.map(f,k)
  if self.u<-.173:
   a=self.base.grid((np.asarray(f)-.5)*W,.5*H*np.asarray(k))
   a=(a-self.base.grid(W*.5,0.))@self.base.pose
  else:
   a=self.shape(f,k,face)-np.array([W,.5*H,0.])
   if self.air>0:a[...,1]-=self.pitch*a[...,2]
  return (self.pivot+self.scale*(a@self.view.T))[...,:2]
 def point(self,f,k,face=3):return complex(*self.map(f,k,face))
 def jac(self,f,k,face):
  eps=.001
  dx=self.map(f+eps,k,face)-self.map(f-eps,k,face)
  dy=self.map(f,k+eps,face)-self.map(f,k-eps,face)
  return (dx[0]*dy[1]-dx[1]*dy[0])/(2.*W*H*eps*eps)
def polyline(S,face,knots,n=11):
 pts=[]
 for j,(p,q)in enumerate(zip(knots,knots[1:])):
  pts.extend(S.map(*np.linspace(p,q,n).T,face))
 return pts
def keys(face):
 if face in (0,1,4):
  f,g={0:(0.,LIP),1:(LIP,SIDE),4:(SIDE,1.)}[face]
  return [(f,-1.),(g,-1.),(g,1.),(f,1.),(f,-1.)]
 if face==2:return [(SIDE,-1.),(1.,-1.),(SIDE,1.),(SIDE,-1.)]
 return [(SIDE,1.),(1.,-1.),(1.,1.),(SIDE,1.)]
class Patch:
 def __init__(self,a,face):
  self.t=a.t
  self.face=face
  self.a=a
 def map(self,f,k):return self.a.map(f,k,self.face)
 def rule(self,v):
  a=self.a
  j=self.face
  p=polyline(a,j,keys(j),27 if j==3 else 12)
  c=C
  fade=1.
  if j==0:
   c=mix(C,L,S(a.a,.238,.657))
   fade=1.-.69*S(a.a,.141,.347)
  elif j==1:
   c=mix(C,0xffd3e7f6,S(a.b,.048,.719))
   fade=1.-.61*S(a.b,.21,.74)
  elif j==2:
   c=mix(C,X,S(a.d,.032,.611))
   fade=1.-S(a.d,.41,.577)
  # An extra hairline hides antialias cracks between adjoining faces.
  # Only the shared edges need cover. A stroke all around would change the outline.
  v.poly(p,c)
  if abs(a.jac(.78,.03,j))<.001:return
  with v.at():
   v.clipshape(polygon(p))
   if fade>.001:
    if j!=3:linen.hem(v,self,fade)
    else:selvage(v,self)
   if j==0:linen.flower(v,self,-1.,1.-S(a.a,.187,.487))
   if j in (3,4):crest(v,a)
def dye(a,mode=1):
 q=fly(a.u,.592,.409,1.132)
 if mode==0:f,k,rad=.842,.63,30.
 elif mode==1:f,k,rad=.92-.06*q,.623-.135*q,37.
 elif mode==2:f,k,rad=.92-.071*q,.623-.122*q,40.
 else:f,k,rad=.92-.048*q,.623-.145*q,32.
 x,y=a.map(f,k)
 dx,dy=a.map(f+.016,k)-a.map(f-.016,k)
 r=lerp(34.*a.scale,rad*a.boat[2],q)
 return x,y,r,degrees(atan2(dy,dx)),q
def crest(v,a,mode=1):
 x,y,r,tilt,b=dye(a,mode)
 if b>.01 and mode in (1,2):
  x0,y0=a.map(.92,.623)
  v.curve([(x0,y0),(x0-9*b,y0-25*b,x,y)],J,4.2*a.scale,b)
  v.dot(x0,y0,5.*a.scale*b,P,b)
 with v.at(x,y,r/34.,tilt):
  if a.u<=1.079:v.star(-45,-25,10.,P)
  v.dot(-55,2,4.6,R)
  v.flower(0.,0.,34.,R,C,14.+26*b)
def hinge(v,a,f0,k0,f1,k1,j,h):
 if h>.61:return
 x=a.map(f0,k0,j)
 y=a.map(f1,k1,j)
 n=1.52*(y-x)/max(1.,np.linalg.norm(x-y))
 v.line(*(x+n),*(y-n),C,2.73,1.-S(h,.218,.565))
def paint(v,a):
 if a.u<-.313:
  linen.patch(v,a.base)
  return
 if a.u<-.172:
  q=Patch(a,3)
  v.poly(Bolt.edges(q),C)
  linen.hem(v,q)
  linen.flower(v,q,-1.)
  crest(v,a)
 elif a.u<.33:
  hinge(v,a,LIP,-1.,LIP,1.,1,a.a)
  hinge(v,a,SIDE,-1.,SIDE,1.,4,a.b)
  Patch(a,1).rule(v)
  if a.b<.994:Patch(a,0).rule(v)
  Patch(a,4).rule(v)
 else:
  if a.d<.9999:
   hinge(v,a,SIDE,1.,1.,-1.,3,a.d)
   Patch(a,2).rule(v)
  Patch(a,3).rule(v)
 if a.t<1.8:linen.typeface(v,a,a.t)
def selvage(v,t,how=1):
 a=t.a
 w=S(a.u,.334,.525)
 g=S(a.u,.464,.72)
 if w<1.:linen.hem(v,t,1.-w)
 if w<=.001:return
 # Set the fold back from both corners. The last two stitches no
 # longer run under the cut edge of a triangular sail.
 d=.072
 kb=.862
 fr=.97
 side=H/W
 fl=1.-side*(.5+.5*kb-d)
 kt=2.*((1.-fr)/side+d)-1.
 line=np.linspace(0.,1.,88)
 k=lerp(kt,kb,line)
 f=lerp(fr,fl,line)
 z=.57+.43*a.boat[2]
 v.poly(a.map(fr,k),L,4.23*z,w)
 v.poly(a.map(f,kb),L,4.83*z,w)
 if how>0:v.poly(a.map(f,k),L,3.67*z,g*.85)
 pts=np.linspace(.034,.934,13)
 dash=np.stack([pts,pts+.041],-1)
 path=sk.Path()
 for p,q in a.map(.979,lerp(kt,kb,dash)):path.moveTo(*p);path.lineTo(*q)
 for p,q in a.map(lerp(fr,fl,dash),kb+.047):path.moveTo(*p);path.lineTo(*q)
 v.path(path,J,3.05*z,w)
 for i,x in enumerate(((fr,kt),(fl,kb),(fr,kb))):
  if i==2:v.star(*a.map(*x),10.*z,SB,w)
  elif how==2:v.star(*a.map(*x),8.7*z,U,g)
  elif how==1:v.dot(*a.map(*x),4.1*z,J,g)
 for i,b in enumerate((-466.,-204.)):
  k=2.*(b+307.)/408.
  # Two gold eyelets on the two runs of thread.
  a0=S(a.u,.42+.058*i,.553+.058*i)
  x,y=a.map(.993,k)
  v.dot(x,y,4.8*z,P,a0)
  v.dot(x,y,2.57*z,N,a0)
