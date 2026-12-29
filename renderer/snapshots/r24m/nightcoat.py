"""Second sighting of the puppy. The view has moved to its left flank.
A low camera puts the muzzle in profile but keeps a small far eyebrow
and the star on its collar. The weight is on the planted forefoot."""
from shibainu import *
from breezy import breath
from dataclasses import replace

START=141.266
GOLD=0xffffd370
IVORY=0xfffff3d9
LILAC=0xffbecdfd
BELL=0xff638ae8
DEEP=0xff294283
DUSK=Coat(line=D,back=0xff4d76db,face=0xfffff5df,inner=0xffff9677,collar=R,gleam=C,
            blush=R,lip=0xff592d4a,tongue=0xfffa543e,eye=D,bead=GOLD,shade=0xffa8c7fb)
WARM=replace(DAY,collar=D,back=0xffff7647,face=IVORY,gleam=C)
MOON=replace(DUSK,back=0xff304982,face=LILAC,inner=0xff9fbfff,blush=0xfffb6848,eye=D)
AIR=replace(DUSK,back=0xff5c86ee,face=0xffbedaf8,inner=0xffffb185,shade=0xff87a8ec)
ORANGE=replace(DUSK,back=0xffdb4c42,face=IVORY,inner=0xffff9771,collar=D)
YELLOW=replace(DUSK,back=0xffffb85d,face=IVORY,inner=0xfffc8154,collar=R)
COATS=(DUSK,MOON,AIR,WARM,ORANGE,YELLOW)

# At the face turn, the nose overlaps the far eye in projection but not
# the near eye. A short vertical furrow joins upper lip to nose leather.
AURICLE=((995.,349.),(980.,318.,961.,206.,980.,164.),
         (991.,125.,1007.,129.,1030.,138.),(1052.,146.,1073.,158.,1095.,174.))
TOP=((1095.,174.),(1103.,170.,1118.,164.,1128.,161.))
FAR=((1128.,161.),(1135.,134.,1157.,64.,1171.,64.),
     (1184.,62.,1211.,105.,1225.,153.))
CHIN=((1225.,153.),(1257.,164.,1271.,182.,1290.,211.),
      (1315.,205.,1334.,221.,1341.,246.),
      (1369.,326.,1323.,400.,1292.,426.),(1284.,449.,1275.,464.,1257.,471.),
      (1154.,514.,1036.,448.,1011.,434.),(1018.,421.),
      (984.,424.),(993.,407.,1000.,397.,1004.,391.),
      (966.,387.),(979.,375.,986.,363.,995.,349.))
PINNA=((1022.,283.),(1001.,243.,988.,159.,1004.,153.),
       (1016.,149.,1057.,179.,1077.,208.),(1051.,225.,1031.,257.,1022.,283.))
INNER=((1166.,148.),(1163.,124.,1166.,80.,1173.,76.),
       (1184.,73.,1209.,126.,1218.,150.),(1191.,145.),())
BASE=((999.,180.),(1001.,231.,1015.,267.,1022.,281.),
      (1033.,248.,1050.,221.,1074.,208.),
      (1066.,194.,1057.,184.,1044.,173.),
      (1063.,188.,1074.,197.,1083.,209.),
      (1054.,232.,1030.,266.,1023.,295.),(1006.,266.,995.,210.,999.,180.))
RIM=((1173.,76.),(1163.,103.,1163.,124.,1163.,147.),
     (1157.,148.,1150.,151.,1143.,155.),(1178.,149.,1205.,152.,1227.,157.),
     (1217.,149.,1187.,144.,1169.,146.),(1169.,133.,1166.,101.,1173.,76.))
PATCH=((1031.,385.),(1071.,331.,1097.,293.,1149.,294.),
      (1161.,265.,1191.,246.,1221.,265.),(1253.,227.,1258.,222.,1318.,201.),
      (1387.,212.),(1374.,422.),(1272.,512.),(1142.,480.),(1165.,465.),
      (1138.,461.),(1154.,457.),
      (1125.,451.,1078.,431.,1050.,420.),
      (1051.,402.,1054.,391.,1062.,378.),())
def sphere(x,y):
 return 63.+91.*np.maximum(.0,1.-((x-1167.)/219.)**2-((y-317.)/219.)**2)**.69
def muzzle(x,y):
 return sphere(x,y)+46.*np.exp(-.5*(((x-1269.)/91.)**2+((y-261.)/81.)**2))
ROOT=local(1127.,419.,51.)
def hinge(parent,a,b,dz,angle):
 # Turn the whole pinna about the line through its two roots. The depth
 # gradient towards the tip is smooth, even at profile angles.
 A=complex(*a);B=complex(*b)
 u=(B-A)/abs(B-A)
 az=sphere(*a);bz=sphere(*b)
 ap=local(*a,az)
 bp=local(*b,bz)
 x,y,z=(bp-ap)/np.linalg.norm(bp-ap)
 K=np.array([[0.,-z,y],[z,.0,-x],[-y,x,.0]])
 R=np.eye(3)+sin(radians(angle))*K+(1.-cos(radians(angle)))*(K@K)
 def plane(x,y):
  h=(x+1j*y-A)*u.conjugate()
  return az+h.real*(bz-az)/abs(B-A)+h.imag*dz
 return Fabric(parent.joint(ap,R),plane)

class Howl:
 def __init__(self,g,style=DUSK):
  self.g=g
  self.c=style
  self.neck=bone=Bone(ROOT,Rxyz(g.pitch,g.yaw,g.roll),ROOT+vec(g.dx,g.dy,7.*g.breath))
  self.near=hinge(bone,(995.,349.),(1095.,174.),-.35,1.88*g.near)
  self.back=hinge(bone,(1128.,161.),(1225.,153.),.702,1.73*g.rear)
  self.skull=Fabric(self.mandible,sphere)
  self.colour=Fabric(self.mandible,muzzle)
  self.plane=Plate(self.neck,muzzle)
  self.nose=self.plane(1306.,221.)
  self.nip=self.plane(1316.,258.)
  self.eye=self.plane(1183.,277.)
 def mandible(self,A):
  x,y=project(A).T
  d=1.-self.g.voice
  w=smooth(y,262.,405.)*smooth(x,1078.,1273.)
  A[...,0]+=8.*w*d
  A[...,1]-=w*(22.*d+2.*self.g.breath)
  A[...,2]+=w*5.*d
  return self.neck(A)
 def outline(self):
  # Endpoints of all four sections have identical depths at the join.
  return shape(*self.near.controls(AURICLE),*self.skull.controls(TOP)[1:],
      *self.back.controls(FAR)[1:],*self.skull.controls(CHIN)[1:],())
 def ears(self,v):
  c=self.c
  self.near.mark(v,PINNA,c.inner)
  self.back.mark(v,INNER,c.inner)
  self.near.mark(v,BASE,c.line)
  self.back.mark(v,RIM,c.line)
  self.near.mark(v,[(1081.,168.),(1093.,177.,1098.,184.,1103.,191.),
        (1094.,187.,1080.,175.,1067.,163.)],c.line)
  self.near.mark(v,[(987.,356.),(993.,351.,1002.,339.,1008.,332.),
       (1003.,346.,991.,363.,982.,369.)],c.line)
 def gaze(self,v):
  m=self.plane
  c=self.c
  q=self.g
  z=self.eye
  e=(m(1216.,265.)-m(1153.,286.))/66.4
  k=abs(e);a=degrees(phase(e))
  # The far eye is a narrow glimpse behind the cheek.
  f=m(1264.,221.)
  with v.at(*xy(f),.342*k,a-14.,.436*k):
   almond(v,1,q.lid,q.eye-4.+2.j,c,1.02)
  with v.at(*xy(z),.837*k,a,.834*k):
   almond(v,-1,q.lid,q.eye,c,1.021)
  s=m(1169.,200.-9.*q.brow)
  with v.at(*xy(s),k,a+20.):
   v.curve([(-23.,1.),(-24.,-10.,-13.,-15.,-4.,-15.),
      (11.,-15.,24.,-6.,23.,4.),(21.,18.,-23.,18.,-23.,1.),()],c.face)
  t=m(1228.,178.-4.*q.brow)
  with v.at(*xy(t),.733*k,a+63.):
   v.oval(0.,0.,39.,24.,c.face)
 def cheeks(self,v):
  c=self.c
  for x,y in ((1142.,327.),(1161.,321.),(1178.,318.)):
   self.colour.mark(v,[(x-8.,y+13.),(x-10.,y+7.,x+1.,y-13.,x+7.,y-14.),
          (x+11.,y-12.,x+1.,y+16.,x-8.,y+13.),()],c.blush)
 def profile(self,v):
  q=1.-self.g.lid
  patch=list(PATCH)
  patch[2]=(1161.,265.+26.*q,1191.,246.+28.*q,1221.,265.+4.*q)
  self.colour.mark(v,patch,self.c.face)
  self.cheeks(v)
  self.gaze(v)
 def snout(self,v):
  c=self.c
  h=self.g.voice
  p=self.nip
  vec=(p-self.plane(1257.,282.))/64.
  k=abs(vec);d=degrees(phase(vec))
  with v.at(*xy(p),k,d):
   a=complex(-69.,-4.-5.*h)
   b=complex(12.4,7.-h)
   top=[xy(a),stamp(a+15.+11.j,-19.+6.j,0.j)]
   if h>.003:
    y=9.+84.*h
    m=complex(-51.+9.*h,y)
    l=complex(-69.-7.*h,5.+h*44.)
    r=complex(-18.+12.*h,6.+49.*h)
    bottom=[stamp(r,m+27.,m),stamp(m-22.,l,a)]
    z=shape(*top,*bottom,())
    alpha=S(h,.003,.083)
    v.path(z,c.lip,0.,alpha)
    with v.at():
     v.clipshape(z)
     v.curve([(-85.,10.),(-47.,-1.,-13.,11.,-21.,85.),
        (-24.,112.),(-83.,103.),()],c.tongue,0.,alpha)
     v.curve([(-51.,18.),(-45.,24.,-43.,37.,-47.,44.),
           (-46.,31.,-49.,25.,-51.,18.)],c.lip,0.,.45*alpha)
    v.curve([(.0,.0),*bottom],c.line,4.3*alpha)
   v.curve([*top,stamp(2.+5.j,8.+9.j,b)],c.line,5.4)
   v.curve([(-1.,3.),(1.,-6.,6.,-15.,5.,-25.),(8.,-15.,4.,-4.,1.,2.)],c.line)
  with v.at(*xy(self.nose),.86*k,d,.9*k):
   nose(v,c)
 def paint(self,v,halo=False):
  c=self.c
  p=self.outline()
  if halo:v.path(p,c.shade,15.)
  v.path(p,c.back)
  with v.at():
   v.clipshape(p)
   self.ears(v)
   self.profile(v)
  v.path(p,c.line,7.5)
  self.snout(v)
  self.skull.mark(v,[(1271.,443.),(1281.,439.,1299.,426.,1306.,405.),
         (1296.,416.,1286.,429.,1271.,443.)],c.line)
