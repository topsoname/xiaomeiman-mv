"""Light spills onto the wall beyond the pillow. A few leaves move,
the sash stays fixed, and one in-breath passes through the room."""
from paper import *
from laurel import bud,Enamel,tendon
from indicate import xy,turn
from breezy import breath
from dataclasses import replace
from moonbranch import cubic

T0=72.731
FRESH=0xffdcecf2
PALE=0xffe9f1f6
FAR=0xffafd2ec
SKY=0xffa3c9ec
SLATE=0xff759fce
def slant(v,x,w,m,c,a=1.):
 v.poly([(x+50.*m,-50.),(x+w+50.*m,-50.),(x+w-1150.*m,1150.),(x-1150.*m,1150.)],c,.0,a)
def shoot(v,u,c):
 # Wind moves from the bright window in the upper right.
 sway=4.*sin(2.31*u)
 p=-48.-74.j;q=162.+123.j;r=315.+76.j;d=531.+35.j+1j*sway
 pp=(p,q,r,d)
 face=Enamel(*([c]*4))
 for j,(k,ang,width,bank)in enumerate(((.19,84.,239.,.885),(.324,57.,153.,.743),
    (.457,-37.,147.,.819),(.496,62.,181.,.794),
    (.667,38.,139.,.836),(.766,-48.,107.,.715),(.862,62.,104.,.842),(.983,26.,114.,.746))):
  a=ang+4.43*sin(2.41*u-.31*j)+1.7*cos(3.6*u-.94*j)
  z=cubic(p,q,r,d,k)
  root=z+turn(a+9.)*width*.183
  bud(v,z,root,width/460.,a,bank,face,None,.26,.14,-3.6)
 tendon(v,*pp,27.,2.4,c)

def window(v,u,n):
 turns=23.*S(u,-.4,2.464)
 if n==0:
  v.all(L)
  for i in range(5):slant(v,i*586+179*u-770,316.,.62,C,.53)
  v.dot(1467,663,464,C)
 if n==1:
  v.all(L)
  slant(v,639.,848.,.57,PALE)
  slant(v,1534.,417.,.57,PALE)
  v.poly([(.0,182.),(1930.,354.),(1930.,394.),(.0,230.)],L)
  v.dot(1424.,632.,474.,C)
  with v.at(1970.,-20.,-1.,-6.,1.):shoot(v,u,SKY)
 if n==2:
  v.all(FRESH)
  slant(v,1567.,907.,.63,L)
  slant(v,-560.,1179.,.63,L)
  v.dot(1501.,699.,620.,C)
  with v.at(-35.,-50.,1.26,-3.):shoot(v,u,SKY)
 if n==3:
  v.all(0xffb7d5ee)
  slant(v,472.,711.,.51,FRESH)
  slant(v,1260.,344.,.51,FRESH)
  v.dot(1536.,551.,473.,C)
  with v.at(.0,-51.,1.13,4.):shoot(v,u,SKY)
  with v.at(1901.,17.,-1.16,-12.,1.16):shoot(v,u+.926,FAR)
 if n==4:
  v.all(L)
  slant(v,894.,329.,.628,C,.51)
  slant(v,1263.,676.,.628,C,.51)
  with v.at(-37.,-17.,1.18,-.52):shoot(v,u,SKY)
  v.dot(1506.,659.,512.,C)
 if n==5:
  v.all(PALE)
  slant(v,1694.,1325.,.47,L)
  slant(v,1491.,148.,.47,L)
  v.dot(1495.,667.,514.,C)
  with v.at(-43.,-4.,1.21,-8.):shoot(v,u,0xffc4dff0)
  with v.at(1917.,-29.,-1.08,-8.,1.08):shoot(v,u+.673,0xff93bde5)
def rest(v,u,p):
 v.art('snooze',1305-85*p,1098,794+52*p,.495,1,-4+3*p)

def words(v):
 v.sing('awake',366,337,120,N,'m650',1.24,0,2,how='rise')
 v.sing('awake',473,525,133,N,'m900',1.08,2,how='rise',lead=(.15,.15,.15,.256))

def sleeping_face(v,t):
 # The near ear stays dark. A small fold turns away in the other ear.
 from harbour import NOSE
 v.curve([(394.,552.),(395.,516.,397.,494.,406.,476.),
          (420.,481.,459.,524.,471.,555.),(449.,545.,420.,547.,394.,552.)],0xfffdf3e2)
 v.curve([(430.,497.),(418.,493.,412.,515.,412.,536.),
          (430.,540.,447.,546.,452.,553.),(432.,545.,422.,545.,398.,546.),
          (398.,529.,402.,503.,407.,487.),(415.,488.,421.,492.,430.,497.)],N)
 q=breath(t,73.017,73.682,74.526)
 with v.at(475.1,689.6-1.94*q,.682+.026*q,-28.,.70+.012*q):
  v.path(shape(*NOSE),N)
 for x,y,r in ((421.,720.,1.),(517.,679.,.728)):
  with v.at(x,y,r,-27.):
   for j in (-1,0,1):
    v.line(9.*j+2.77,-5.8,9.*j-2.77,5.8,0xfffb7359,3.47,.793)

def wall(v,u,variant=0):
 # Light falls across a stationary window-frame. A narrow upright casts
 # the short interior shadow. The wider bar runs out through her sleeve.
 v.all(0xffe8f1f5)
 slant(v,1716.,1190.,.488,L)
 slant(v,1571.,94.,.488,L)
 v.dot(1494.,649.,509.,C)
 with v.at(-60.,-39.,1.204,-9.3):shoot(v,u,0xffc5deee)
 if variant==0:
  with v.at(2027.,-80.,-1.096,-14.,1.096):shoot(v,u+1.2,0xff94bde5)
 elif variant==1:
  with v.at(2015.,-40.,-.868,-4.,.833):shoot(v,u+1.2,0xff94bde5)
 if variant!=1:
  # Broken reflection on the bed at screen left, cast by the same leaves.
  v.curve([(-40.,963.),(279.,896.,501.,1010.,810.,955.),
      (1258.,864.),(1200.,1168.),(-63.,1196.),()],C)
  v.curve([(-27.,1028.),(267.,956.,483.,1081.,861.,1020.),(391.,1127.,384.,983.,-5.,1050.),()],0xffc0dcef)
 if variant==2:
  with v.at(1666.,-112.,.883,23.):shoot(v,u+.913,0xffafd1ee)
def hush(v,u,style=1):
 for j in range(2):
  g=res(u,.073+.491*j,1.681+.501*j)
  a=breath(g,.0,.448,1.)
  if a<.01:continue
  z=complex(806.+154.*g+28.*sin(5.42*g),314.-249.*g)
  k=(.55+.56*g)*(.82 if j else 1.)
  with v.at(*xy(z),k,15.-27.*g):
   if style==0:v.latin('z',.0,.0,73.,N,'ital',.0,a,10.*sin(pi*g))
   else:
    v.curve([(-22.,-13.8),(-21.,-21.,-16.,-27.,-7.,-26.),
      (3.,-24.,8.,-19.,20.,-23.),(24.,-17.),(12.,-9.,.0,.0,-11.,17.),
      (-2.,12.,14.,27.,22.,8.),(26.,10.),(23.,30.,18.,31.,6.,28.),
      (-4.,25.,-12.,19.,-21.,25.),(-25.,21.),(-12.,9.,2.,-2.,10.,-16.),
      (-3.,-12.,-13.,-27.,-19.,-14.),()],N,0.,a*.817)
def line(v,j=0):
 v.sing('awake',327.,327.,116.,N,'m650',1.22,0,2,how='rise',amplitude=.63)
 v.sing('awake',419.,531.,129.,N,'m900',1.16,2,how='rise',lead=(.15,.15,.15,.256),amplitude=.66)
def bedroom(v,u,p,j=0):
 wall(v,u,j)
 rest(v,u,p)
 line(v)
 hush(v,u,1)
