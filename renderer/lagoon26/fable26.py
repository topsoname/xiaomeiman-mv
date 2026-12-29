"""The red flower reaches both eyes before the camera is raised.
One pressure curve drives the register, the shutter cap and index.
Work in the second pose only; do not alter the first portrait."""
from paper import *
import instamoment as set2
import daywind as hair,dayfinger as digit,dayeyes as eyes,daybox as box
from stagebody import matte
from indicate import xy
from relay import pool,tint
from softstop26 import e
from acting_curves import Curve as K
import silhouette
import copy
import sunhands,shutter
from flutter6_hand import wedge
from petalcatch import FLOWER

press=K(69.555,.0,69.646,.399,69.723,1.59,69.812,2.281,69.988,2.318,70.20,2.35,
        70.278,2.489,70.319,3.319,70.345,4.518,70.36422,5.1,
        70.411,5.1,70.441,3.874,70.47535,.732,70.5,.097,70.532,.296,70.573,.0)
@lru_cache(4)
def second_rig(t):
 q=copy.copy(set2.scene(set2.CLOCK(t)))
 q.drop=press(t)
 # The cap paint is 0.137 units above its brass shoulder.
 q.pad=q.drop-.137
 return q

oval0=eyes.oval
active=.0
def reflection(c,x,y,rx,ry,tilt,color,*a,**kw):
 oval0(c,x,y,rx,ry,tilt,color,*a,**kw)
 if not active or color!=eyes.NAVY or not 27.<rx<34. or not 31.<ry<39.:return
 t=active
 v=Paper(c,t)
 g=e(t,67.119,67.716,68.309)*.776+.682*e(t,68.221,68.93,69.58)
 with v.at(x,y,rx/30.,tilt,ry/34.):
  v.oval(0.,0.,58.9,66.8,0xff243f60,.331)
  v.curve([(-28.,-3.),(-16.,13.,9.,19.,28.,-.1),
    (26.,15.,15.,32.,.0,32.),(-13.,32.,-27.,20.,-28.,-3.),()],0xff578cdd,0.,.228+.196*g)
  v.curve([(-27.,4.),(-15.,17.,9.,20.,27.,5.),(11.,23.,-15.,19.,-27.,4.),()],
    0xffffcb8a,.0,.426+.432*g)
  pool(v,-14.3,3.,10.2,10.7,0xffff895e,.186*g)

def paperflowers(v,t):
 z=e(t,67.106,67.482,68.116)+.481*e(t,69.373,69.82,70.386)
 a=S(t,67.201,67.538)
 if a<.002:return
 # The five lobes have the same local axes as the morning portrait.
 with v.at(384.,234.):
  for j,(x,y,r) in enumerate(((3.,-39.,-85.),(38.,-7.3,-8.),(21.,31.,53.),(-26.,31.,131.),(-37.,-9.,194.))):
   with v.at(x,y,1.,r+90.):
    edge=.54+.45*cos(radians(72.*j+15.))
    v.curve([(-15.,-2.),(-13.,-13.,1.,-22.,13.,-9.),(-2.,-17.,-9.,-9.,-15.,-2.),()],0xffffc474,0.,edge*a*(.698+.294*z))
    v.curve([(-2.,10.),(3.,9.,9.,6.,14.,2.),(12.,14.,1.,17.,.0,22.),()],0xffcd3126,0.,a*(.572-.147*edge))
  v.arc(.0,.0,12.5,3.,169.,0xffffac76,2.15,.822*a)
  pool(v,-5.7,-6.8,18.,18.,0xffffbd60,a*z*.691)
  v.dot(-4.,-4.,4.37,WH,a*(.741+.253*z))
@lru_cache(4)
def cel(t):
 global active
 active=t
 try:im=set2.expression(t)if t<68.535 else hair.face(set2.CLOCK(t))
 finally:active=.0
 if t<67.201:return im
 def light(v,src):
  v.c.drawImage(src,.0,.0)
  paperflowers(v,t)
 return matte(im,light)

def contact(v,m,q,f):
 for x,y,u,r,a in ((539.4,754.8,1.,27.,.58),(537.84,781.8,.87,19.,.32),(531.,805.,.718,11.,.206)):
  with v.at(*xy(m(x,y)),u,r):
   v.oval(.0,.0,12.41,7.91,0xfff0c9b4,.321*a)
   v.curve([(-6.,1.8),(-7.,-4.,2.,-6.,6.,-1.),(2.,-4.,-4.,-2.,-6.,1.8),()],0xffad6d58,.0,.761*a)
   v.oval(-.3,-.41,5.,1.82,WH,a*.653)
 a,b,j,k=f.screen(q)
 unit=sunhands.unit(k-j)
 pressure=q.drop/5.1
 with v.at(*xy(k),1.,degrees(atan2(unit.imag,unit.real))):
  v.curve([(-12.,.0),(-9.,-6.,2.,-7.,5.,-2.),(1.,-5.,-7.,-3.,-12.,.0),()],0xffad6352,.0,.629)
  v.curve([(-9.,-.7),(-5.3,-5.5,4.,-5.1,4.,.0),
      (5.,5.,-8.,5.6,-9.,-.7),()],0xfff6d3c1,.0,.749)
  v.oval(-3.,-1.9,6.5,1.91,WH,.596+.306*pressure)
  v.curve([(-13.,8.36),(.0,6.51,7.67,5.57,7.12,.0),
        (6.68,7.,1.37,9.45,-13.,8.36),()],0xffe78b58,0.,.36+.486*pressure)
 with v.at(*xy(j),1.,degrees(atan2(unit.imag,unit.real))):
  v.curve([(-6.3,-5.3),(-4.45,-3.,-1.2,-3.,.2,-5.1),
    (-1.5,-1.,-5.4,-1.4,-6.3,-5.3),()],0xffc1876e,0.,.541)
 # The pad travels together with the upper plane of the button.
 if pressure>.02:
  key=box.Plate(q.box,409.)
  x,y=xy(key(537.,digit.CAP+q.drop+1.77))
  v.oval(x+3.1,y,17.1,1.83,0xff982c21,.647*pressure)

def faceplate(v,q,t):
 o=box.Plate(q.box,428.)
 power=e(t,69.53,69.754,70.026)
 with v.at(*xy(o(701.,682.)),1.,lerp(-5.1,-.31,q.fit)):
  v.curve([(-18.1,-11.),(16.9,-11.),(16.9,-4.),(-18.1,6.),()],0xff6598c5,0.,.244+.301*power)
  v.line(-16.6,-9.2,1.,-9.2,0xffd7efff,1.41,.66)
 with v.at(*xy(o(605.,680.))):
  v.dot(.0,.0,3.63,P,power)
  pool(v,0.,.0,11.,11.,P,.644*power)

def flower(v,t):
 a=S(t,69.099,69.65)
 if a<.001:return
 # Match the rolled silhouette in the first frame after the click.
 d=S(t,69.136,70.295)
 angle=lerp(-178.,-146.57,d)
 k=.208+.918*d
 with v.at(29.*(1.-d),38.*(1.-d),k,angle,k*lerp(.648,.803,d)):
  v.path(FLOWER,R,0.,a)
  wedge(v,FLOWER,-3.1,-4.,0xffffa55e,a*.643)
  wedge(v,FLOWER,3.1,4.,0xffc52623,a*.577)
  v.dot(.9,1.89,15.87,0xffd02c21,a*.514)
  v.dot(0.,0.,15.,C,a)
  v.dot(3.,3.,4.24,WH,.948*a)
def glass(v,q,t):
 r=set2.scale(q)
 z=set2.point(q.box(set2.SCOPE))
 focus=S(t,68.636,69.758)
 rise=S(t,67.74,68.672)
 core=e(t,69.524,69.805,70.367)
 with v.at(*xy(z),r*.01):
  # Surrounding metal remains clear below the glass.
  v.arc(.0,.0,144.,178.-12.*rise+23.*focus,74.,0xff97badb,3.1,.713)
  v.arc(.0,.0,115.,32.-24.*rise,104.,0xffffc689,2.88,.52+.335*core)
  v.arc(.0,.0,149.,.0,48.,0xff6699e1,2.11,.586)
  with v.at():
   v.disc(.0,.0,99.97)
   v.dot(.0,.0,104.,0xff162443)
   p=sk.Paint(AntiAlias=True)
   p.setShader(sk.GradientShader.MakeRadial((11.,26.),127.,[0xff2e517a,0xff233c63,0xff132343],[.0,.651,1.]))
   p.setAlphaf(.872)
   v.c.drawPaint(p)
   v.curve([(-91.,28.),(-57.,58.,56.,58.,97.,12.),(90.,46.,21.,61.,-6.,55.),
     (-61.,55.,-82.,39.,-91.,28.),()],0xff709bcd,.0,.296+.11*rise)
   flower(v,t)
   with v.at(-34.+6.*rise-23.*focus,-55.+10.*rise-10.*focus,1.,-43.+6.*rise):
    v.oval(0.,.0,78.-44.*focus,42.-27.*focus,C,.965)
   with v.at(53.+5.*focus,47.+16.*focus,1.,-39.42):
    v.oval(0.,.0,61.-49.*focus,36.-29.*focus,C,.916-.532*focus)
   pool(v,32.,26.,92.,76.,0xffffbb74,.139*core)
   a=e(t,69.569,69.749,70.023)
   if a>.002:v.star(64.,-39.,17.*a,WH,.94,lerp(5.,27.,a),.876)
   c=S(t,70.287,70.38)
   pool(v,0.,.0,70.,70.,0xffffd791,.423*c)
def picture(v,t):
 q=second_rig(t)
 h,k=set2.placement(q,t)
 with v.at(*xy(h),k):
  sunhands.act(v,q,cel(t))
  glass(v,q,t)
  faceplate(v,q,t)
prior=shutter.samples
def samples(t):
 n,s=prior(t)
 if 67.648<t<70.598:
  g=e(t,67.691,68.249,68.647)+e(t,69.331,69.691,69.99)+e(t,70.229,70.424,70.593)
  if g>.011:return max(n,5 if g>.46 else 3),max(s,lerp(.179,.361,g))
 return n,s
def install():
 if getattr(set2,'second_rig',None) is second_rig:return
 silhouette.install()
 earlier=sunhands.detail
 def detail(v,m,q,j,f):
  earlier(v,m,q,j,f)
  if not j and 67.051<v.t<70.598:contact(v,m,q,f)
 sunhands.detail=detail
 eyes.oval=reflection
 hair.face.cache_clear()
 set2.expression.cache_clear()
 set2.second_rig=second_rig
 set2.picture=picture
 shutter.samples=samples
