"""The two paper lanterns. A stack of split frusta, viewed from below.
The paper tucks between the bamboo rings as they nest at the waterline.
"""
from night import *
import cv2
import hanglight as line
def coord(z):return z.real,z.imag
def spin(a):return complex(cos(radians(a)),sin(radians(a)))
@lru_cache(260)
def pattern(n,a,b,neck,expo):
 l=2/expo
 top=np.arccos((neck/a)**(1./l))
 t=np.linspace(-top,top,6401)
 x=a*np.abs(np.cos(t))**l
 y=b*np.sin(t)*np.maximum(1.e-12,abs(np.sin(t)))**(l-1.)
 s=np.r_[0.,np.hypot(np.diff(x),np.diff(y)).cumsum()]
 return np.stack([np.interp(np.linspace(0.,s[-1],1+n),s,c)for c in (x,y)],1)

def fold(M,q):
 # Work in one meridian. A tucked V walks along an ellipse whose two
 # foci are the bamboo hoops. Its combined length cannot change.
 M1=M*[1.,q]
 edges=np.diff(M,axis=0)
 lengths=np.linalg.norm(edges,axis=1)
 d=np.linalg.norm(np.diff(M1,axis=0),axis=1)
 half=.5*(M1[:-1]+M1[1:])
 deep=(lengths*lengths-d*d)/(lengths*lengths-edges[:,0]**2)
 half[:,0]-=.5*lengths*np.sqrt(np.maximum(0.,deep))
 result=np.empty((len(M)*2-1,2))
 result[::2]=M1
 result[1::2]=half
 return result
@lru_cache(16)
def mesh(n,e=2.49):return pattern(n,338.,210.,108.,e)
class PaperLight:
 def __init__(self,j,u,q=.995,tilt=-.068,profile=2.49,neck=108.):
  self.j=j
  self.u=u
  self.si=sin(tilt)
  self.co=cos(tilt)
  self.q=q
  self.a=338.
  self.b=210.
  self.n=22
  self.cap=neck
  self.k=profile
  self.hot=P if j else C
  self.cool=0xfff9a65d if j else 0xffF3DCCA
  self.dark=0xfff98443 if j else 0xffD7A98E
  self.core=0xffFFE499 if j else C
  self.F=fold(pattern(self.n,self.a,self.b,neck,profile),q)
  self.h0=self.F[-1,1]
  self.h=self.h0*self.co
 def point(self,a,y,r):return np.array([r*np.sin(a),self.co*y+self.si*r*np.cos(a)]).T
 def circle(self,r,y):
  return self.point(np.linspace(-pi,pi,81),y,r)
 def contours(self):
  path=sk.Path()
  curves=[self.circle(r,y) for r,y in self.F]
  for c,d in zip(curves,curves[1:]):
   a=np.concatenate([c,d]).astype('float32')
   b=cv2.convexHull(a).reshape(-1,2)
   p=polygon(b);p.close()
   path.addPath(p)
  return path
 def strips(self):
  # Front half of the shade. Hide the opposite face behind the last
  # wide ring visible at either cap.
  self.band=[]
  for j,(r,y) in enumerate(self.F):
   a=self.point(np.linspace(-1.57,1.57,71),y,r)
   self.band.append(a)
 def smooth(self,ratio=1.0,shift=0.):
  m=pattern(168,self.a,self.b,0.,self.k)
  r=m[:,0].copy()
  h=m[:,1].copy()
  # Envelope of parallel projected meridians. Smooth optical spread
  # relative to the unbroken silhouette. Keep the zigzag on the paper.
  x=np.r_[r,-r[::-1]]*ratio
  y=np.r_[h,h[::-1]]*self.q*ratio+shift
  p=polygon(np.stack([x,y],1));p.close()
  return p

 def skin(self,v,glow=1.,ink=1.,sun=0.):
  color=mix(self.hot,0xffffdf98,sun)
  # Keep one edge right through the change from sun to paper. The two
  # thin arcs expand with the latitude before they dissolve in the light.
  path=self.contours()
  # The thin pair of solar rings is inked in world units (Lamp.draw),
  # otherwise their stroke width would vary with the aspect ratio.
  flare=S(v.t,162.802,162.972)
  for size,a in ((1.158,.144),(1.071,.277)):
   arc=mix(mix(SB,color,.227),C,flare)
   v.path(self.smooth(size),arc,0,a*glow*(1.-.53*flare))
  if sun>.001:
   v.path(self.smooth(1.),color,0,min(1.,2.*sun))
  v.path(path,color,0,min(1.,2.*(1.-sun)))
  if ink<.001:return
  self.strips()
  with v.at():
   v.clipshape(path)
   for i,(r,y)in enumerate(self.F[::2]):
    x=abs(y/self.h0)
    k=2*i
    fading=S(x,.33,.986)
    if i<self.n:
     v.poly([*self.band[k],*self.band[k+1][::-1]],self.cool,0,(.071+.61*fading)*ink)
     if self.j:v.poly([*self.band[k+1],*self.band[k+2][::-1]],self.core,0,(.062+.114*fading)*ink)
    v.poly(self.band[k],self.dark,(2.88+.92*fading)*(.37+.63*self.q),(.07+.4*fading)*ink)
 def sign(self,v,drift=0.):
  # One little flower and the print left on the seventh exposure.
  x,y=-204.,-113.
  z=self.q
  p=S(z,.43,.924)
  if p<.001:return
  with v.at((x+drift*.68),y*z,p,11.,p*z):
   v.flower(0,0,22.,R,C,7.)
  with v.at(203.+drift*.71,109.*z,p,28.,p*z):
   v.oval(0.,5.,29.,22.,R)
   for i in range(4):
    a=(i-1.5)*.69
    v.oval(21.*sin(a),1.-20.*cos(a),8.5,11.,R)
 def lids(self,v,strength=1.):
  # The lacquered ring has a small opening underneath.
  if strength<.002:return
  for n in (-1,1):
   ra=self.cap+7.
   top=n*(self.h-1.+5.*strength)
   w=21.*strength
   with v.at(0.,top,strength,0.,1.):
    v.sq(0.,0.,2*ra,w,R,4.)
    t=(ra*abs(self.si)*2.+4.)*strength
    v.oval(0,-.36*w,ra*2,t,R)
    v.oval(0,.36*w,ra*2,t,R_ON_SKY)
    v.oval(0,.38*w,ra*1.62,t*.56,N if n==1 else R,.56)
    v.bar(-.52*ra,-.21*w,.4*ra,0,P,4.4,.96)
    v.dot(-.19*ra,-.21*w,2.5,P,.96)
 def label(self,v,drift=0.,opacity=1.,size=147.):
  # Set each character on a separate tangent on the middle parallel,
  # nudging the line down a little on the side closest to the camera.
  j=self.j
  for i in range(3):
   ang=(i-1)*.497+drift/self.a
   x=self.a*sin(ang)
   y=self.a*cos(ang)*self.si+18.
   k=3*j+i
   with v.at(x,y,cos(ang)**.47,degrees(atan(-self.si*sin(ang))),1.):
    v.sing('dthink',0,0,size,N,'m900',1.,k,k+1,how='bloom',lead=[.132,.157,.161,.132,.149,.166][k],a=opacity)
