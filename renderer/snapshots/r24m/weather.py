"""The lamp becomes the sun. A single cloud visits the sun, kitten and hand.
The stage moves behind it on the rests at 32.4 and 35.5.
"""
from props import *
from curiosity import act, close, Acting
from acting_curves import Curve as Keys
from cottoncloud import CLOUD, outline, contourpath
from gesture import grip_pose
from dataclasses import replace
import thunderhead as th
import numpy as np

def solar(t):
 if t<27.199:
  from lantern import sun
  return sun(t)
 return th.solar(t)
def sunlight(v,t):
 if t>=29.382:return th.red(v,t)
 u=t-26.602
 x,y,r,deg=solar(t)
 reveal=S(t,26.608,26.878)
 if reveal<.0001:
  v.dot(x,y,r,R)
  return
 # A single painted disk. The rays change ink as the sea rises.
 light=S(t,29.267,29.681)
 with v.at(x,y,r/200):
  with v.at(0,0,1,deg):
   for i in range(12):
    ang=i*30.
    length=39+8*sin(t*6.+1.5*i)+6*event(t,27.113,.422)
    sweep=abs(sin(radians(ang+deg)))**3
    grow=S(t,26.792+.139*sweep,26.925+.196*sweep)
    start=200.+29.*grow
    v.line(*pt(0,0,start,ang),*pt(0,0,start+length*grow,ang),mix(R,P,light),12.*grow,reveal*grow)
  v.dot(0,0,200,R)
  with v.at(0.,0.,1,2*sin(u*3)):
   for j in (-1,1):
    a=close(t,27.099,.086,.096,.171) if j>0 else .06*event(t,27.121,.289)
    a+=close(t,28.441,.074,.091,.161) if j<0 else .14*event(t,28.424,.282)
    th.lid(v,j*74.,-16.+7.*a,a,41.,True,reveal)
    for h0 in (-1,0,1):
     b=j*116+h0*16.
     v.line(b+4,18-8*a,b-6,34-8*a,C,5,.91*reveal)
   v.curve([(-29,23),(-22,56,22,56,29,23)],N,9,reveal)
def sea_height(x,u,d):
 return 960+52*sin((x+163*u)*tau/1362-1.6)+11.96*sin((x-163*u)*tau/(1362*.58)+1.6)-d
def ferry(v,u):
 # Sloped deck, solid spar, a cloth triangle held on the leading edge.
 def cloth(x):
  return -116.+(x*.13+2.62*sin(.31*x-14.6*u)+1.46*sin(.13*x-8.3*u))*min(1.,x/13.)
 v.line(17,-67,17,-127,N,3.7)
 v.dot(17,-127,2.27,N)
 edge=np.linspace(0.,30.,18)
 v.poly([(16.-z,cloth(z)-7.8*(1.-z/30.)) for z in edge]+
        [(16.-z,cloth(z)+7.8*(1.-z/30.)) for z in edge[::-1]],R,close=True)
 v.box(-35.,-99.,19.,32.,R)
 v.box(-36.,-99.,21.,7.,N)
 v.box(-37.,-79.,75.,23.,N,2.)
 v.box(-54.,-60.,117.,30.,N,3.7)
 v.box(-57.,-62.,123.,4.,N,1.8)
 for j in range(6):v.sq(-40.2+j*17.8,-46.6,11.4,13.2,C,1.)
 # The keel extends below the moving intersection with the cornflower wave.
 hull=shape((-85,-33),(-54,12),(52,12),(97,-33),())
 v.path(hull,N)
 with v.at():
  v.clipshape(hull)
  v.box(-90.,-18.,190.,5.5,R)
def surf(v,x,m,u):
 # Two strands slip aft and roll down this specific wave, not the boat.
 for j in (0,1):
  s=151.-31.*j
  n=-66.+j*12.
  a=(.41+.19*cos(6.*u+j))
  q=np.linspace(0.,1.,14)
  xx=x+lerp(-s-18.*sin(5.*u-1.41*j),n,q)
  p=[(h,m(h)+7.+7.5*j+1.7*sin(6.*u+h*.098-j)) for h in xx]
  v.poly(p,C,2.94-.68*j,a)
def swell(v,u):
 t=u+26.602
 lift=1061*S(t,29.158,29.698)-332*(1-S(t,26.659,27.055))
 if lift<1047.:
  x=251+150*u+307*S(t,29.125,29.63)
  m=lambda h:sea_height(h,u,lift)
  y=m(x)
  g=degrees(atan((m(x+53)-m(x-53))/106.))
  tilt=.79*g+1.11*sin(u*6.73)
  with v.at(x,y+2.,.88,tilt):ferry(v,u)
 wave(v,u,960-lift,52,1362,U,-1.6,163)
 if lift<1047.:surf(v,x,m,u)
 wave(v,u,1044+108*S(t,29.07,29.23)+303*(1-S(t,26.746,27.126)),43,1280,N,4.1,262)
def blue(v,t):
 u=t-26.602
 enter=S(t,26.669,27.075)
 rising=S(t,29.1,29.65)
 v.all(C)
 # The prow rides the crest. Continue the field of blue beyond the gate
 # for the vertical camera move toward the kitten.
 if t>29.69:v.all(th.shade(t))
 elif t>29.12:swell(v,u)
 sunlight(v,t)
 if t<=29.12:swell(v,u)
 light=mix(L,C,rising)
 depth=S(t,29.198,29.811)
 xx=1620.-74.*u+468*rising+547*(1.-enter)+(8.+16.*u)*depth
 with v.at(xx,800.+233.*rising,1.,0.,lerp(628/505,1.,depth)):
  cloud(v,0.,0.,505.+53.*rising,light)
 cloud(v,2006-46*u+627*rising+278*(1.-enter),122,357,L)
 cloud(v,130-54*u-400*(1.-enter),88,493,L)
 if t>29.115:
  cloud(v,63+(u-2.74)*56,1380-256*rising,723,C)
  cloud(v,-718+128*(t-29.34),24,630,L)
  with v.at(662+57*(t-29.34),1396-457*rising,1.,0.,.758):
   cloud(v,0.,0.,311,mix(L,U,.27))
 life=(1.-S(t,29.184,29.374))
 if life>0:
  dy=-181.*(1.-life)
  v.sing('sun',450,394+dy,99,N,'m600',1.26,0,5,how='bloom',a=life)
  v.sing('sun',506,602+dy,206,mix(R,R_ON_SKY,.324),'m900',1.08,5,how='pop',a=life,lead=.166)
  v.star(807,385+dy,39*fly(u,1.67,.39),N,life,14*u)
 f=1-S(t,32.508,32.795)
 if t>=29.87 and f>.001:
  dx=-66*(1-f)
  v.sing('cloud',351+dx,291,182,C,'m900',1.068,0,2,how='hit',a=f,lead=.171,amplitude=.61)
  v.sing('cloud',405+dx,485,115,C,'m800',1.136,2,4,how='rise',a=f,lead=.16,amplitude=.48)
  v.sing('cloud',454+dx,678,194,mix(P,C,.055),'m900',1.072,4,how='hit',a=f,lead=.171,amplitude=.854)

# Coordinates in the same drawing plane as the two opposing fingers.
# Move across the frame on an arc, with stillness around the lyric changes.
XPATH=Keys(29.498,2490,29.84,1668,30.123,1242,30.461,1344,31.18,1311,
           31.325,1272,31.561,1313,31.773,1367,32.28,1312,32.585,1376,
           32.885,939,33.17,546,33.39,566,33.842,529,
           34.228,658,34.476,588,34.706,494,35.066,638,35.5,553,
           35.66,461,35.969,1133,36.118,1399,36.215,1376)
YPATH=Keys(29.47,511,29.877,456,30.147,413,30.378,463,31.12,372,31.34,461,
           31.561,418,31.756,467,32.28,411,32.556,472,
           32.938,304,33.21,384,33.394,329,33.724,357,34.074,318,34.32,354,
           34.78,335,35.24,353,35.486,336,35.563,349,35.813,253,35.943,304,36.18,496)
ANGLE=Keys(29.45,-8.,30.09,-11.,30.391,4.1,31.155,1.5,31.349,-7.42,31.77,8.43,
           32.12,2.,32.58,5.11,32.814,-9.1,33.098,-2.3,33.248,.24,33.973,1.69,
           34.203,8.6,34.492,-2.2,34.76,-4.9,35.04,5.5,35.519,-1.5,
           35.72,-9.6,35.997,7.95,36.217,6.1)
def path(t):
 h=event(t,31.196,.295)+.83*event(t,31.605,.315)
 hit=event(t,33.121,.243)
 wind=event(t,34.005,.411)+event(t,34.579,.336)
 a1=event(t,35.512,.271);a2=event(t,35.775,.32)
 k=1.486-.329*S(t,32.585,33.157)-.072*S(t,35.61,36.2)
 stretch=1.+.065*h+.057*hit-.061*a1+.105*a2+.046*wind
 x=XPATH(t);y=YPATH(t)
 m=S(t,36.012,36.199)
 y=touch_cap(t,x,y,ANGLE(t),k*stretch,k/stretch)
 origin=np.array([x,y,k*stretch,ANGLE(t),k/stretch])
 if m>0.:
  u=t-35.92
  w,r,cx,cy,s,a=grip_pose(u)
  return lerp(origin,np.array([cx,cy,s,a,s]),m)
 if 29.44<=t<33.048:return th.scene(t,origin)
 return origin
def silhouette(t):
 if t<33.04:return contourpath(th.body(t))
 if t<35.73:return contourpath(CLOUD)
 clock=grip_pose(t-35.92)[0]
 P=polygon(lerp(contour_cloud,outline(clock),S(t,35.73,35.997)));P.close()
 return P
from cottoncloud import sample
contour_cloud=sample(CLOUD,76)
def bolt(v,t):return th.spark(v,t)
def cloudface(v,t):return th.eyes(v,t)
def maincloud(v,t):
 if t<29.45:return
 x,y,k,a,m=path(t)
 with v.at(x,y,k,a,m):
  bolt(v,t)
  q=S(t,35.72,36.041)
  edge=silhouette(t)
  th.gilt(v,t,edge)
  v.path(edge,N)
  if q:v.path(edge,N,5.5,.42*q)
  cloudface(v,t)

# The top sheet of blue is carried out upwards. Motion of all the actors
# on the lower sheet shares the tilt of that camera, except the cloud.
def shift(t):
 return -1247*S(t,32.598,33.198)
def sweep(t):
 return -1315*S(t,35.645,36.094)
def catpose(t):
 u=t-32.938
 a=act('rain',u)
 tip=event(t,33.096,.384)
 go=S(t,35.586,35.772)
 f=event(t,33.913,.44)+.76*event(t,34.61,.54)
 a=replace(a,dx=a.dx+26*go+5*f,dy=a.dy-7*go,
           blink=close(t,33.118,.08,.082,.14)+close(t,34.861,.059,.087,.13),
           ear=a.ear+.77*f+1.00*tip,
           breath=a.breath+7*tip-9*go,
           angle=a.angle+f*1.4+12*go,
           air=a.air-18*f+9*event(t,34.334,.297))
 x=556+18*sin(u*4)+sweep(t)
 y=805.+1247+shift(t)
 tilt=3*sin(u*3)
 bob=5*cos(u*4)
 return x,y,tilt,bob,a
def ears(t):
 from drizzlemate import ears as ends
 return ends(t)
def touch_cap(t,x,y,a,k,m):
 if t<=33.057 or t>=33.405:return y
 # Touch one ear. Force is delivered to the head rather than allowing
 # the drawn crown of the ear to penetrate a rising shadow.
 q=ears(t)
 s=sin(radians(a))/cos(radians(a))
 gap=np.min(q[:,1]-(q[:,0]-x)*s)-m*97/cos(radians(a))-5.95
 lift=S(t,33.066,33.222)*(1.-S(t,33.268,33.40))
 return min(gap,lerp(y,gap,lift))
def tail_xy(t):
 # Centre line measured from the base of the tail. The tip has a longer
 # delay after the first rain drop, and a single flick as the cloud goes.
 s=np.linspace(.5/41,1-.5/41,41)
 w=t-.16*s
 bend=np.radians(32.-184*s+93*s*s+28*np.sin(5.17*s+1.86)+
                 21*s**1.6*np.sin(5.*w+2.39*s))
 flick=Keys(33.402,0.,33.655,3.,33.90,-9.,34.07,7.,34.287,-15.,34.81,0.,
            35.24,-4.,35.371,-18.,35.621,19.,35.93,-39.,36.16,3.)
 bend+=np.array([radians(flick(ti)) for ti in w])*s**1.2
 unit=np.stack((np.cos(bend),np.sin(bend)),axis=1)
 return np.vstack(((71.,173.),(71.,173.)+(295./len(s))*np.cumsum(unit,axis=0)))
def tail(v,t,x,y):
 p=tail_xy(t)
 with v.at(x,y,1.62):
  for col,sw in ((N,69),(C,52)):
   v.poly(p,col,sw)
  v.poly(p[-10:],N,68.9)
def wind(v,t):
 # All three strokes run through the same gust. Their tips accelerate
 # along the bend instead of growing sideways with the whole drawing.
 for j,tr in enumerate([33.84,34.555,35.343]):
  for i in (-1,0,1):
   tm=res(t,tr+.057*abs(i),tr+.426+.09*(i==1))
   if not 0<tm<1:continue
   a=sin(tm*pi)**.7
   y=242+69*i+13*j
   p=shape((-107,y+35),(67,y+57,135,y-39,290,y+6),(376,y+47,392,y+2,476,y+12))
   v.trace(p,S(tm,0,.794),N,6.5+1.1*i,.97*a,S(tm,.32,1.))
def raindrops(v,t):
 if not 33.03<t<35.988:return
 for j in range(54):
  born=33.037+j*.0442
  dt=t-born
  if not 0<dt<.584:continue
  cx,cy,k,a,m=path(born)
  seed=rseed(1415+41*j)
  u=k*seed.uniform(-233,203)
  d=m*87.
  # Start inside the shadow. The gust only affects suspended droplets.
  ang=radians(a)
  x=cx+u*cos(ang)-d*sin(ang)
  y=cy+u*sin(ang)+d*cos(ang)
  vx=seed.uniform(-211,-71)+412*event(born,33.888,.381)+271*event(born,34.646,.345)
  x+=vx*dt+sweep(t)-sweep(born)
  z=seed.uniform(.47,1.03)
  y+=z*(246*dt+1600*dt*dt)
  vy=z*(246+3200*dt)
  f=S(dt,0,.063)*(1-S(dt,.407,.583))
  # Leave the centre clear for the one drop that reaches the brow.
  if 34.456<t<35.342:
   f*=1.-.984*S(t,34.46,34.71)*S(t,35.34,35.116)*S(abs(x-549.),203.,94.)
  l=.0196+.027*z
  v.line(x,y,x-l*vx,y-l*vy,U,(3.1+3.8*z)*f,min(1.,1.7*f))
def kitten(v,t):
 from drizzlemate import display
 display(v,t)
def closeup(v,t):
 v.all(C)
 shift_y=shift(t)
 if shift_y>-1246.989:
  with v.at(0,shift_y):
   blue(v,t)
 if t>=32.6:
  with v.at(0,shift_y+1247):
   p=shape((-132,-73),(79,-101,285,-74,482,-86),
           (916,-77,1171,45,1553,-91),(1720,-154,1828,-162,2127,-132),
           (2115,1510),(-142,1481),())
   v.path(p,C)
def story(v,t):
 if t<32.594:blue(v,t)
 elif t<33.202:closeup(v,t)
 else:v.all(C)
 if t>=32.652:
  leave=S(t,35.537,35.796)
  if t>35.575:
   r=1648*S(t,35.575,36.047)
   v.dot(522,291+210*S(t,35.617,35.918),r,L)
  with v.at(sweep(t),shift(t)+1247.):
   with v.at():
    v.clip(0,0,W+261,H)
    breeze_lines(v,t-32.938,J,560,.46*(1-leave),12,4)
   wind(v,t)
  raindrops(v,t)
  if t<36.07:kitten(v,t)
  if t<=35.97:
   dx=2013*sweep(t)/1315.
   v.box(-17+dx,1050+shift(t)+1247.,W+50,58,N,14)
  if t<35.798:
   with v.at(165*leave,shift(t)+1247.-92*leave):
    v.sing('hat',1340,409,112,N,'m700',1.08,0,4,how='bloom',a=1-leave)
    v.sing('hat',1401,608,168,[U,N,N],'m900',1.08,4,how='drift',a=1-leave)
 if t<35.92:maincloud(v,t)
 else:
  from gesture import cotton
  cotton(v,t-35.92)
  words(v,t-35.92)
def words(v,u):
 drift=119*S(u,1.367,1.815)
 v.sing('candy',464-drift,419,112,N,'m800',1.075,0,5,how='rise')
 v.sing('candy',621-drift,636,187,R_ON_SKY,'m900',1.12,5,7,how='hit')
