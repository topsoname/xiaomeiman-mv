"""A warm red carriage for the quay and the fourth photograph.
The sunlit column travels in world space, never on the paint."""
from paper import *
import rail,trolley
from relay import pool,ray,tint
from softstop26 import e
marks=[]
for i in range(-3,4):marks.append((i,49.*i,-104.,34.,48.,4.))
for s in (-1,1):
 marks.extend([(4*s,201.*s,-103.,30.,47.,4.),(5*s,253.*s,-104.,35.,52.,6.)])
def at_pane(v,j,x,y,w,h,r,t,take):
 # Open water is seen below the reflection, low-contrast against
 # occupants. Let their shapes carry right through the blue.
 driver=abs(j)==5
 subject=j in (-2,-3,1,2) and not take or driver
 hot=S(t,45.719,46.167)*S(j,1.,3.)*(1.-S(j,3.,5.))
 wave=42.*sin(.84*t+2.2)
 phase=14.6-.024*x-.368*wave
 height= -.8+.266*phase
 speed=181.-(t-43.)*172. +12.*sin(t*1.2)
 width=(17.4,58.,7.5)
 stage=(.306,.148,.207)
 strength=1.-.58*subject
 with v.at(x,y):
  v.clip(-.5*w,-.5*h,w,h,r)
  if not take and not subject:
   v.box(-19.,-24.,38.,26.+height,C,0.,.097+.235*hot)
   v.box(-19.,2.+height,38.,27.,0xff3566bc,0.,.498-.211*hot)
   xx=11.*sin(3.1*t+.023*x)
   v.line(xx-6.,7.+height,xx+14.,7.+height,C,1.9,.679)
   v.line(-xx-4.,12.+height,-xx+5.,12.+height,C,1.73,.575)
  v.box(-19.,-27.,39.,8.,0xff1c4b8d,0.,.225)
  if not take:
   for i,d in enumerate((.0,36.,214.)):
    c=speed-x+d
    if abs(c)>80.:continue
    b=width[i]
    v.poly([(c-13.,25.),(c+10.,-26.),(c+10.+b,-26.),(c-13.+b,25.)],C,0.,stage[i]*strength)
  v.line(-.5*w+1.2,-.5*h+2.1,-.5*w+1.2,7.,C,1.69,(.304+.349*hot)*strength)
  if hot>.0:
   v.all(P,.286*hot)
   pool(v,6.,-9.,27.,24.,C,.447*hot)
def brass(v,t,take,tilt,ink,light):
 # Top lip, underframe, two sliding doors, narrow catches; all lie
 # inside the existing shapes and do not engulf the enamel logo.
 v.line(-274.,-166.,274.,-166.,0xff71829f,3.33,.793)
 v.line(-270.,-157.,269.,-157.,0xff283a62,3.77,.942)
 v.line(-282.,-148.3,283.,-148.3,P,2.67,.68)
 for center in (-173.,144.):
  v.line(center-20.,-180.,center+17.,-180.,L,2.4,.54)
 for j in (-1.,1.):
  a=201.*j
  v.box(a+12.9,-68.,4.27,35.,0xffac3028,1.87,.623)
  v.line(a-13.,-64.,a-13.,-48.,light,3.23,.962)
  v.line(a-13.,-64.,a-9.,-64.,light,2.97,.855)
  v.line(35.*j,-29.,170.*j,-29.,0xffc02d2b,4.3,.682)
  v.line(233.*j,-29.,269.*j,-29.,0xffc02d2b,4.3,.682)
  v.line(54.*j,-61.7,167.*j,-61.7,0xffff9366,2.74,.823)
  v.line(233.*j,-61.7,266.*j,-61.7,0xffff9366,2.74,.823)
  for i in (44.,159.,260.):v.dot(i*j,-21.,1.68,L,.756)
  v.sq(99.*j,-11.5,69.,5.39,ink,1.58)
 for data in marks:at_pane(v,*data,t,take)
 # A small wreath of light just as the car catches the sun. It leads
 # the eye to the moving patch, well before the camera accelerates.
 if not take:
  z=S(t,45.691,46.126)*(1.-S(t,46.196,46.437))
  h=e(t,45.828,46.135,46.349)
  x=191.-41.*S(t,45.6,46.148)
  if z>.0001:
   pool(v,x,-108.,59.,65.,P,.642*z)
   v.line(132.,-132.,161.,-132.,P,2.77,.926*z)
   ray(v,137.,-126.,h*14.,h*.913,11.)
def enamel():
 body=trolley.body
 def apply(v,main,ink,light,glow,still,tilt):
  body(v,main,ink,light,glow,still,tilt)
  if not(still or 42.68<v.t<46.951):return
  brass(v,44.617 if still else v.t,still,tilt,ink,light)
 trolley.body=apply
def seat(v,f):
 # Soft contact on the sleeper side. Every little leaf spring follows
 # its own bogie's chord. Light is concentrated on the upper wheel rim.
 for d in f[3:]:
  x,y,a=d[:3]
  with v.at(x,y,rail.SIZE,degrees(a)):
   v.line(-12.,-7.,13.,-7.,0xff95b7e4,3.3,.905)
   v.line(-8.,.0,8.,.0,0xff5075a5,2.8,.775)
  for xx,yy,r,s in d[3:]:
   with v.at(xx,yy,rail.SIZE,degrees(r)):
    v.arc(0.,.0,19.6,186.,139.,J,2.64,.794)
    v.arc(0.,.0,19.6,39.,87.,0xff6a789c,2.28,.634)
def install():
 if getattr(trolley,'_brass26',False):return
 trolley._brass26=True
 enamel()
 old=rail.draw_car
 def car(v,f,off,outline=True):
  if v.t<42.68 or v.t>46.951:return old(v,f,off,outline)
  for dolly in f[3:]:
   x,y,a=dolly[:3]
   with v.at(x,y,1.,degrees(a)):
    v.oval(5.,25.,110.,8.63,N,.197)
    v.oval(5.,22.,95.,11.3,N,.209)
  old(v,f,off,outline)
  seat(v,f)
 rail.draw_car=car
