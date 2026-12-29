"""A light left in a high window. True double leaves with a pierced stile.
Coordinates are on the pitched roof, with positive depth towards the lens."""
from night import *
from indicate import keys,turn,xy
from dataclasses import dataclass
ZERO=132.926
LAST=136.136
SKIRT=0xff13234b
PANEL=0xff2d4788
JAMB=0xff192e5b
EDGE=0xff83afff
FOCAL=2134.
PIVOT=353.
WIDTH=351.25
HEIGHT=348.
THICK=13.1
YKEY=-114.
ZA=19.
def opening(t,side):
 u=t-134.043-(.081 if side==1 else .0)
 return keys(u,((-.067,.0,.0),(.112,7.,76.),(.359,37.,142.),(.787,84.,87.),
               (1.148,107.,16.),(1.308,108.8,.0),(1.549,106.28,.0)))
def hole(cx,cy,r):
 return shape((cx-r,cy),(cx-18.*r/69.,cy-7.*r/69.,cx-8.*r/69.,cy-22.*r/69.,cx,cy-r*1.23),
   (cx+8.*r/69.,cy-22.*r/69.,cx+18.*r/69.,cy-7.*r/69.,cx+r,cy),
   (cx+18.*r/69.,cy+7.*r/69.,cx+8.*r/69.,cy+22.*r/69.,cx,cy+r*1.23),
   (cx-8.*r/69.,cy+22.*r/69.,cx-18.*r/69.,cy+7.*r/69.,cx-r,cy),())
CUT=70.
K1=YKEY-CUT*1.23
K2=YKEY+CUT*1.23
CLIP=shape((WIDTH,K1),(WIDTH-8.,YKEY-22.,WIDTH-19.,YKEY-7.,WIDTH-CUT,YKEY),
  (WIDTH-19.,YKEY+7.,WIDTH-8.,YKEY+22.,WIDTH,K2))
def cutwall():
 p=sk.PathMeasure(CLIP,False)
 a=np.asarray([tuple(p.getPosTan(t)[0]) for t in np.linspace(0.,p.getLength(),75)])
 return np.vstack([(WIDTH,-HEIGHT),a,(WIDTH,HEIGHT)])
TURNED=cutwall()
def panel_light(v,ink=U):
 # Test plate behind the real opening.
 v.sq(0.,0.,719.,722.,ink)
 v.dot(-85.,-115.,133.,C)
 v.dot(-136.,-143.,126.,ink)
@dataclass
class Lens:
 t:float
 def __post_init__(self):
  t=self.t
  self.u=u=t-ZERO
  p=ease(u/(LAST-ZERO))
  self.tilt=14.6-10.67*p
  self.bank=-5.37+4.38*p
  self.size=.849+.111*p
  self.center=1282.-9.*p+1j*(509.+27.1*p)
  ca,sa=cos(radians(self.tilt)),sin(radians(self.tilt))
  self.basis=np.array([[1.,.0,.0],[.0,ca,-sa],[.0,-sa/FOCAL,-ca/FOCAL]])
  self.c=ca;self.s=sa
 def on(self,x,y,z):
  return (x,(y*self.c-z*self.s),1.-(z*self.c+y*self.s)/FOCAL)
 def project(self,x,y,z):
  x,y,f=self.on(x,y,z)
  return self.center+self.size*turn(self.bank)*complex(x,y)/f
 def aim(self):return self.project(.0,YKEY,ZA+THICK)
 def matrix(self,theta=.0,s=0,w=.0):
  if s:
   X=np.array([[-s*cos(theta),0.,s*(PIVOT+sin(theta)*w)],
               [0.,1.,0.],[sin(theta),.0,ZA+w*cos(theta)]])
  else:
   X=np.array([[1.,.0,.0],[.0,1.,.0],[.0,.0,w]])
  p=self.basis@X
  p[2,2]+=1.
  return sk.Matrix.MakeAll(*p.ravel())
 def points(self,theta,side,coords):
  def p(u,y,w):
   x=side*(PIVOT-u*cos(theta)+w*sin(theta))
   z=ZA+u*sin(theta)+w*cos(theta)
   a,b,f=self.on(x,y,z)
   return (a/f,b/f)
  return [p(*q)for q in coords]
 def face(self,v,side,theta,front,i):
  w=THICK if front else -THICK
  ca=cos(theta)
  dark=SKIRT if front else MN
  lamp=S(self.t,133.697,134.119)*(1.-S(self.t,134.218,134.699))
  with v.at():
   v.c.concat(self.matrix(theta,side,w))
   with v.at():
    v.clip(0.,-HEIGHT,WIDTH,HEIGHT*2.)
    v.clipshape(CLIP,True)
    v.box(.0,-HEIGHT,WIDTH,HEIGHT*2.,PANEL if front else U)
    v.box(7.,-341.,WIDTH-14,682.,dark)
    if i in (1,2,3):
     # The louvres end at the wider stile beside the light.
     for j in range(9):
      y=-257.+j*64.
      length=224. if i==3 else 213. if (j in (1,2,3) and i!=1) else 248. if j in (0,4,8) else 236.
      v.box(32.,y-17.,length,35.,D,2.)
      v.box(32.,y-17.,length,31.,PANEL if front else SB,2.)
      v.line(32.,y-16.,30.+length,y-16.,U if front else L,3.74)
      a=lamp*(.18+.48*exp(-((y-YKEY)/159.)**2))
      v.line(32.,y-19.,30.+length,y-19.,L,4.,a)
    else:
     v.box(28.,-304.,230.,606.,MN,7.,1.,2.7)
    if i==2:
     v.box(256.,-219.,113.,207.,dark,21.)
     v.line(261.,-187.,261.,-42.,PANEL,4.)
    v.line(16.,-310.,16.,311.,MN,2.9)
    if i in (1,2):
     v.line(10.,-316.,WIDTH,-316.,SB,2.3,.58)
     v.line(10.,314.,WIDTH,314.,SB,2.3,.58)
    v.line(WIDTH-3.,-350.,WIDTH-3.,350.,EDGE,3.6,.74)
    v.path(CLIP,mix(L,C,lamp),6.1)
    if i==1:v.path(hole(PIVOT,YKEY,83.),P,3.8)
    if i in (0,1,2):
     v.line(299.,25.,299.,138.,MN,25.)
     v.line(299.,25.,299.,138.,C if front else L,13.)
     for y in (25.,138.):v.dot(299.,y,8.1,P if front else L)
    if i==3:
     v.oval(305.,69.,30.,52.,D)
     v.oval(305.,69.,30.,52.,PANEL,1.,3.)
     v.dot(305.,73.,11.8,P if front else L)
     v.dot(302.,69.,4.27,C)
    if i==0:
     for y in (-224.,224.):v.line(0,y,45.,y,U,8.)
   v.curve([(WIDTH,K1),(WIDTH,-HEIGHT),(.0,-HEIGHT),(.0,HEIGHT),(WIDTH,HEIGHT),(WIDTH,K2)],L if front else SB,3.43)
   v.path(CLIP,mix(L,P,lamp) if front else SB,3.5)
 def door(self,v,side,i):
  theta=radians(opening(self.t,side))
  dot=(self.c*FOCAL-ZA)*cos(theta)-PIVOT*sin(theta)
  front=dot>=0.
  # The cast edge remains visible even when a face is edge-on.
  def edge(loop,ink):
   pts=self.points(theta,side,loop)
   v.poly(pts,ink,close=True)
   v.poly(pts,L,2.32,.9,True)
  ridge=[]
  for depth in (-THICK,THICK):
   ridge.append(self.points(theta,side,[(u,y,depth) for u,y in TURNED]))
  lo,hi=ridge
  a=S(self.t,133.757,134.07)*(1.-S(self.t,134.304,134.771))
  tint=mix(mix(SB,PANEL,S(theta,radians(63.),radians(105.))),P,a*.65)
  v.poly(lo+hi[::-1],tint,close=True)
  v.poly(lo,L,2.3)
  v.poly(hi,L,2.3)
  for y in (-HEIGHT,HEIGHT):
   if self.s*FOCAL*y<=HEIGHT*HEIGHT:continue
   edge(((0,y,-THICK),(WIDTH,y,-THICK),(WIDTH,y,THICK),(0,y,THICK)),PANEL)
  if abs(dot)>1.41:self.face(v,side,theta,front,i)
  # Two fixed pivots along the axis.
  with v.at():
   v.clipshape(polygon(lo+hi[::-1]),True)
   v.c.concat(self.matrix(w=ZA+THICK+1.1))
   for y in (-219.,218.):
    v.sq(PIVOT*side,y,19.,59.,N,5.)
    v.sq(PIVOT*side,y,11.,51.,L,3.)
    v.line(side*PIVOT,y-3.,side*PIVOT,y+3.,SB,10.)
 def frame(self,v,i=2,sky=panel_light):
  with v.at(*xy(self.center),self.size,self.bank):
   with v.at():
    v.c.concat(self.matrix())
    if sky is None:
     aperture=sk.Path()
     aperture.addRect(sk.Rect.MakeLTRB(-356.,-354.,356.,354.))
     v.clipshape(aperture,True)
    v.sq(0.,0.,831.,820.,JAMB,9.)
    v.sq(0.,0.,831.,820.,L,9.,1.,4.81)
    v.sq(0.,0.,776.,771.,MN,7.)
    v.sq(0.,0.,770.,764.,SB,7.,1.,3.89)
    v.sq(0.,0.,735.,731.,N,4.)
    for x in (-391.,391.):
     for y in (-387.,387.):
      v.dot(x,y,7.85,C)
      v.bar(x,y,5.7,-37,JAMB,2.41)
    with v.at():
     v.clip(-355.9,-353.8,711.8,707.6)
     if sky is not None:sky(v)
   for d in (-1,1):self.door(v,d,i)
