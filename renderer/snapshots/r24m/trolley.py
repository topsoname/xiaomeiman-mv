"""A red streetcar. These marks are shared with the fourth photograph."""
from paper import *
POLE=16.
WIRE=-230.1
SEA=147.
PITCH=49.
def operator(v,tone=N):
 # A hat brim points along the rail.
 v.curve([(-14.,28.),(-14.,15.,-12.,9.,-5.8,7.),(-5.,4.),
  (-11.,-1.,-10.,-9.,-5.,-13.),(1.,-16.,6.,-14.,6.7,-9.),
  (7.1,-6.6),(9.93,-2.3),(7.1,-1.6),(6.4,2.),
  (6.,4.,4.4,4.1,.8,4.1),(.9,7.3),
  (6.,9.,6.,15.,7.4,16.),(11.,17.),(17.,14.),(18.,27.),()],tone)
 v.curve([(-8.5,-7.),(-13.2,-14.5),(-12.4,-17.3,1.,-19.8,8.,-18.1),
          (8.,-10.),(14.,-7.6),(13.7,-6.),(-8.5,-6.),()],tone)
 v.line(-9.,-10.,7.2,-12.,P,1.873)
def bun(v,tone=N):
 v.curve([(-17.,29.),(-14.,16.,-8.,15.,-6.,11.),
 (-10.,6.,-9.,-3.,-4.,-8.),(-.4,-11.,8.,-10.,9.2,-2.),
 (11.,2.),(9.,3.),(8.,7.,6.,8.,3.,8.),(3.,11.),
 (10.,16.,13.,18.,13.,30.),()],tone)
 v.dot(-7.3,-9.,4.94,tone)
def boy(v,tone=N):
 v.curve([(-12.,31.),(-12.,22.,-10.,18.,-4.,16.5),(-4.,14.),
  (-10.,10.,-8.6,.1,-.4,.9),(-1.,-1.,-2.1,-1.8,-3.,-2.2),
  (-.8,-2.6,2.3,-1.8,2.9,1.4),(6.5,2.,7.2,4.9,7.,7.),
  (9.2,9.),(7.3,9.5),(7.,13.,5.,14.2,2.2,14.3),(2.2,16.5),
  (9.,20.,10.,24.,8.7,29.),()],tone)
def seatalong(v,tone=N):
 v.curve([(-15.,31.),(-15.,19.,-12.,16.,-4.,12.),(-4.,7.),(2.,6.),(2.,12.),
  (9.,14.,12.,19.,14.,32.),()],tone)
 v.curve([(-8.,10.),(-14.,12.,-15.,8.,-13.,3.),(-17.,7.),(-16.,3.,-12.,2.,-12.,-4.),
  (-12.,-15.,2.,-18.,8.,-9.),(10.,-6.,9.,-3.,11.,-1.),
  (8.,-1.7),(11.1,1.8),(9.,2.8),(8.,6.,7.,9.,3.,9.),(-5.,10.),
  (-8.,14.,-12.,12.,-13.,11.),()],tone)
 v.flower(3.,-7.9,4.65,R,C,-21.)
def little(v,tone=N):
 v.curve([(-11.,32.),(-9.,22.,-5.,21.,-5.,16.),
 (-11.,12.,-9.,7.,-9.,5.),(-11.6,-4.,-11.,-4.,-2.6,2.),
 (1.,1.5,3.,1.,5.,2.),(10.,-3.,11.,-2.8,10.,3.),
 (11.,5.,10.,7.,14.,9.),(14.,11.,11.,15.,5.,16.),(5.,21.,7.,21.,8.,32.),()],C)
 v.dot(7.3,7.4,1.94,tone)
 v.dot(13.6,9.6,1.34,tone)
 v.curve([(-8.,.7),(-5.,3.2),(-7.,5.),()],tone)
 v.curve([(-7.,15.),(-4.,16.3,1.,16.5,6.,13.7),(6.,17.8),(2.,20.,-6.,20.,-7.,19.),()],R)

def face(v,i,t,ink):
 if i==-3:bun(v,ink)
 if i==-2:
  with v.at(1.,1.,-1.04,7.,1.04):boy(v,ink)
 if i==1:
  # When the first gull lifts off a small white nose rises to follow it.
  up=S(t,44.114,44.635)
  look=S(t,44.523,44.981)
  with v.at(-1.39,9.6-10.1*up,1.,-10.*look):little(v,ink)
 if i==2:
  follow=S(t,44.438,45.083)
  with v.at(.41+follow*.465,1.,.954,-8.*follow):
   seatalong(v,ink)
 if i==5:operator(v,ink)

def reflected(v,i,ink):
 # Only sea and light occupy the two seats from which she and the
 # kitten watched the birds. She stays behind the camera on the roll.
 if i in (-2,-3,5):return face(v,i,.0,ink)
 if i not in (0,1,2,3):return
 h=7.-2.*i
 v.box(-19.,-26.,39.,h+24.,L)
 v.box(-19.,h,39.,30.,U)
 v.line(-14.+9.*(i%2),h+8.,8.+7.*(i%2),h+8.,C,1.94)
 dx=(.0,2.4,12.,-7.)[i]
 v.poly([(-3.+dx,-25.),(11.+dx,-25.),(-11.+dx,24.),(-25.+dx,24.)],C,0,.511)

def body(v,main,ink,light,glow,still,tilt):
 C,N,R=light,ink,main
 t=v.t
 with v.at(POLE,-201.):
  v.poly([(-36.,.0),(.0,-24.),(36.,.0),(.0,24.),(-36.,.0)],N,5.66)
  v.sq(.0,24.,104.,9.,N,4.)
  with v.at(.0,WIRE+201.,1.,tilt):v.sq(0.,3.1,52.,6.2,N,2.)
 for cx in [-173.,144.]:
  v.sq(cx,-176.,56.,15.,N,6.5)
 v.sq(0.,-95.,563.,169.,N,33.)
 v.sq(0.,-92.,573.,160.,R,23.)
 v.sq(0.,-163.,566.,19.,N,8.)
 v.box(-286.,-143.,572.,78.,C)
 v.sq(.0,-21.,564.,10.,N,5.)
 v.flower(.0,-43.,14.15,C,R,12.)
 def pane(i,x,y,w=34.,h=48.,r=4.):
  with v.at(x,y):
   v.sq(.0,.0,w+7.,h+6.,N,r+1.9)
   sky=glow if abs(i)!=5 else L
   v.sq(.0,.0,w,h,sky,r)
   with v.at():
    v.clip(-w*.5,-h*.5,w,h,r)
    if still:reflected(v,i,N)
    else:face(v,i,t,N)
 for j in range(-3,4):
  pane(j,j*PITCH,-104.)
 for d in (-1.,1.):
  v.sq(154.*d,-43.,249.,5.,C,2.5)
  with v.at(201.*d,-82.):
   v.sq(.0,.0,53.,135.,N,4.)
   v.sq(.0,.0,47.,130.,R,3.)
   v.sq(.0,54.,43.,7.,N,1.)
   pane(4*d,.0,-21.,30.,47.)
  pane(5*d,d*253.,-104.,35.,52.,6.)
  v.sq(279.*d,-46.,16.,24.,N,7.)
  v.sq(282.*d,-46.,13.,14.,P if d>0 else C,5.)
def car(v,x,y,z=1.,angle=0.,main=R,ink=N,light=C,glow=J,lit=False,body_only=False,tilt=.0):
 with v.at(x,y,z,angle):
  if not body_only:
   for xx in (-181.,181.):
    v.sq(xx,1.,161.,34.,ink,7.)
    for dx in (-50.,50.):
     xx0=xx+dx
     v.dot(xx0,11.,24.,ink)
     v.dot(xx0,11.,11.76,light)
     r=xx0/24.-.17
     v.dot(xx0+5.59*cos(r),11.+5.59*sin(r),3.86,ink)
  body(v,main,ink,light,P if lit else glow,not body_only,tilt)
