"""The kitten folds her elbow and lays a single paw across a bow.
An open contour, in the same ink as the face, grows out of the shoulder.
The little toes are the front of the forepaw, pads facing down onto silk."""
from harbour import *
from stagebody import bend

ORIGIN=1210.+705.j
def point(x,y,z):return local(x-ORIGIN.real,y-ORIGIN.imag,z)
ARM=point(1323.,617.,-20.)
ELBOW=point(1307.,732.,80.)
WRIST=point(1160.,726.,132.)
UP=ELBOW-ARM

@dataclass(frozen=True)
class Step:
 # The reach curve is split at the apex. The wrist settles before the elbow.
 home:float=.0
 loose:float=.0
 high:float=.0
 press:float=.0
 move:complex=.0j
 wrist:complex=.0j
 twist:float=.0

class Arm:
 def __init__(self,g):
  self.g=g
  a=g.move
  top=point(1323.+a.real,617.+a.imag,-20.)
  delta=g.wrist
  w=point(1160.+delta.real,726.+delta.imag,132.-g.home*59.+21.*g.high)
  pole=vec(-16.+31.*g.home,109.,23.+18.*g.loose)
  self.upper,self.front,self.elbow,self.wrist,self.error=bend(ARM,ELBOW,WRIST,top,w,pole=pole)
  self.foot=Bone(WRIST,Rxyz(2.*g.high-1.46*g.press,1.57*g.home,g.twist),self.wrist)
 def bind(self,x,y):
  g=self.g
  z=132.-99.*smooth(x,1160.,1320.)+48.*smooth(y,681.,764.)*smooth(x,1180.,1280.)
  p=point(x,y,z)
  w=smooth(x,1204.,1293.)*(1.-smooth(y,737.,832.))
  h=smooth(x,1217.,1141.)
  # Keep the thin upper contour anchored below the scarf.
  t=smooth(x,1189.,1258.)*smooth(y,683.,621.)
  q=lerp3(self.front(p),self.upper(p),w)
  foot=self.foot(p)
  pad=smooth(y,713.,793.)*smooth(x,1210.,1165.)
  foot[...,1]-=g.press*6.14*pad
  foot[...,0]+=g.press*pad*(x-1114.)*.039
  q=lerp3(q,foot,h)
  base=p+vec(g.move.real,g.move.imag,.0)
  return project(lerp3(q,base,t))+ORIGIN
 def curve(self,ops):
  x,y,w=coords(ops);a=self.bind(x,y)
  seg=[];j=0
  for k in w:
   seg.append(tuple(n for c in a[j:j+k//2]for n in xy(c)));j+=k//2
  if ops[:2]==OUTLINE[:2]:
   start=complex(1267.+self.g.move.real+15.*self.g.home,545.+self.g.move.imag)
   pivot=complex(*seg[1][-2:])
   aft=complex(*seg[2][:2])
   lead=start+complex(-5.-31.*self.g.high,abs(start-pivot)*(.53-.43*self.g.high))
   tail=pivot+unit(pivot-aft)*max(16.,abs(pivot-start)*(.343-.255*self.g.home))
   seg[0]=xy(start)
   seg[1]=(*xy(lead),*xy(tail),*xy(pivot))
   # Fold the last contour into the breast. Never expose the point
   # at which a hanging outline changes into an elbow crease.
   c0=complex(*seg[5][-2:])
   c1=complex(*seg[6][:2])
   c2=complex(*seg[6][2:4])
   c3=complex(*seg[6][4:])
   g=self.g
   # The elbow turns under her fur while the paw travels to screen left.
   c3=lerp(c3,complex(1344.+11.*g.home+5.*g.high,744.+13.*g.home-26.*g.high),.69)
   v=c3-c0
   axis=unit(complex(.75-.16*g.home,-.63-.11*g.high-.32*g.home))
   cross=S(v.imag,-7.,61.)
   c2=c3-axis*min(74.,abs(v)*.51)
   c1=c0+complex(v.real*.421,18.+v.imag*.926+19.*cross)
   c1=lerp(c1,c0+complex(v.real*.164,38.),cross)
   self.nib=(c3,axis)
   seg[6]=(*xy(c1),*xy(c2),*xy(c3))
  return shape(*seg)

OUTLINE=((1256.,563.),(1251.,630.,1224.,663.,1163.,666.),
      (1104.,665.,1052.,682.,1059.,742.),
      (1061.,763.,1070.,779.,1089.,785.),
      (1107.,791.,1121.,791.,1131.,789.),
      (1153.,789.,1169.,777.,1173.,759.),
      (1222.,777.,1309.,784.,1354.,751.))
DIGITS=(
  ((1089.,786.),(1085.,777.,1086.,764.,1092.,755.),
     (1090.,764.,1092.,780.,1096.,787.),()),
  ((1127.,790.),(1131.,778.,1130.,766.,1127.,755.),
    (1136.,765.,1137.,779.,1134.,791.),()))
def outline(v,m):
 # The upper contour starts behind the face. The lower one tapers on the chest.
 v.path(m.curve(OUTLINE+((1374.,700.,1361.,611.,1349.,597.),(1284.,568.),())),FUR)
 v.path(m.curve(OUTLINE),INK,9.08)
 for small in DIGITS:v.path(m.curve(small),INK)
 p,d=m.nib
 z=d*4.53j
 v.curve([xy(p-z),(*xy(p+18.*d-z),*xy(p+36.*d-16.*z*.25)),
    (*xy(p+17.*d+z),*xy(p+z)),()],INK)
HOME=K(.0,1.,.792,1.,1.038,.78,1.349,.211,1.524,.018,1.59,.0)
X=K(.0,130.,.58,127.,.848,125.,1.159,62.,1.388,3.,1.52,-17.,1.607,-16.)
Y=K(.0,14.,.693,17.,.817,13.,1.035,-58.,1.204,-86.,1.336,-82.,1.503,-25.,1.585,.0)
TILT=K(.0,-9.5,.859,-8.,1.223,8.,1.368,9.,1.538,.63,1.59,.0)
HIGH=K(.0,.0,.74,.0,1.236,1.,1.489,.32,1.598,.0)
PUSH=K(1.495,.0,1.584,.22,1.793,1.,1.992,.72,2.227,.807,2.711,.75,3.635,.69)
def pose(u,shift=.0j):
 a=HOME(u);press=PUSH(u)
 w=complex(X(u)+2.9*press,Y(u)+21.3*press)
 return Step(a,S(u,.93,1.27),HIGH(u),press,shift,w,TILT(u)-press*1.71)
