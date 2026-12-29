"""The mark left by the kitten opens on a smile.
The red pad changes shape before the outer gold reaches the corners.
"""
from dazzle import *
from prints import PAD,TOES
import imprint as im
from d_roll import paper_load
from math import atan2,degrees
INK=np.array([[x,y] for p in PAD for x,y in zip(p[::2],p[1::2])],float)
def circle():
 seq=[]
 for i in range(5):
  ang=radians(157.5+90*i)
  P=np.array([cos(ang),sin(ang)])
  H=.55228475*np.array([-P[1],P[0]])
  if i>0:seq.append(P-H)
  seq.append(P)
  if i<4:seq.append(P+H)
 return np.array(seq)
TARGET=circle()
def origin(u):
 def RS(s,phi):
  theta=radians(phi);a,b=cos(theta),sin(theta)
  return s*np.array([[a,b],[-b,a]])
 dx,dy,z,a=paper_load(im.contact(u))
 T=RS(.94,im.angle(u));M=RS(z,a)
 xy=np.array([959.,536.])+np.array([dx,dy])@T+np.array([0.,im.MARK])@M@T
 A=RS(1.8,-12.)@M@T
 return xy,A
def start(v,t,draw):
 u=t-im.ROOT
 im.layout(v,u,paper_load(im.contact(u)),draw)
def cloud(t):
 a,b=origin(t-im.ROOT)
 m=a+(0,20)@b
 q=S(t,98.147,98.339)
 c=lerp(m,np.array([960.,527.]),q)
 return a,b,c
WARM=K(98.126,.0,98.196,171.,98.252,421.,98.295,546.,98.346,633.,
       98.413,839.,98.505,1078.,98.56,1141.)
SEAL=K(98.091,83.,98.127,77.,98.215,162.,98.314,358.,98.383,461.,98.481,508.)
OPEN=K(98.211,0.,98.245,123.,98.278,276.,98.306,465.,98.346,578.,98.454,826.)
LOWER=K(98.232,31.,98.26,-7.,98.317,0.)
def sun_ink(v,a,M,c):
 t=v.t
 u=t-im.ROOT
 x,y=c
 r=lerp(SEAL(t),488+58*radiance(t),S(t,98.327,98.472))
 k=S(t,98.128,98.276)
 ink=lerp((INK-(0,20))@M*r/83.,TARGET@M*r/1.692,k)+c
 if k==1.:
  v.dot(x,y,r,R)
 else:
  v.curve([tuple(ink[0]),*[tuple(q) for q in ink[1:].reshape(4,6)],()],R)
 # Each bean starts exactly on its own print. Stretch and lighten in
 # sequence. All four clear the cat before her hands reach the border.
 for j,(x1,y1,alpha) in enumerate(TOES):
  h=S(t,98.104+.012*j,98.248+.012*j)
  off=1.-S(t,98.213+.006*j,98.303+.006*j)
  p=a+(x1,y1)@M
  delta=p-c
  d=np.linalg.norm(delta)
  angle=degrees(atan2(delta[1],delta[0]))
  if off<.001:continue
  rr=lerp(d,r+76.,h)
  cen=c+delta*(rr/d)
  scale=(1.-.64*h)*off
  if scale<.0001:continue
  color=mix(R,C,S(t,98.203+.004*j,98.24+.004*j))
  with v.at(*cen,1.692*scale,lerp(im.angle(u)-11.66+alpha,angle+90.,h)):
   v.oval(0.,0.,35.,50.+88.*h,color)
def through(v):
 t=v.t
 if t<=98.091:
  start(v,t,True)
  return
 if t>98.57:
  take(v)
  return
 a,M,c=cloud(t)
 x,y=c
 ring=WARM(t)
 if ring<1109.:start(v,t,False)
 if ring>.001:
  with v.at():
   v.disc(x,y,ring)
   v.all(P)
   fans(v)
   sparkle(v)
 sun_ink(v,a,M,c)
 # Let the iris find the smile. Keep the incoming cel on its own
 # camera move so that her hair and the fingers remain legible.
 g=1.-S(t,98.214,98.313)
 dy=118.*g+LOWER(t)
 dx=17.*g
 opening=min(OPEN(t),ring-hypot(dy,dx)-12.)
 if opening>.1:
  with v.at():
   v.disc(x+dx,y+dy,opening)
   girl(v)
 if ring>1.:
  with v.at():
   v.disc(x,y,ring);printwords(v)
