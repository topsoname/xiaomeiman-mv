"""Suspended rain is carried by the same three gusts as the cloud.
All but one of the drops pass behind the kitten. Her blink belongs to
the single drop that travels from the dark lower rim to her forehead.
"""
from paper import *
from indicate import xy,turn
import weather as w,drizzlemate as cat
from harbour import PINNA,FOLD,DARK,FUR,INK,stroke
from peepstage import kerchief,tails,collar,knot
from nightquay import wall
from relay import pool,tint,ray
from wx_signal import trail,MILK
SKY=0xffdfeffd
DROP=0xff457bdc
DROPSHADE=0xff2f57b4
GAUZE=0xff8dbde8
LACE=0xffccdff4
FROTH=0xfffafcff
SEA=0xff325a9c
def shift(t):return -1247.*S(t,32.486,33.178)
def sweep(t):return -291.*S(t,35.459,36.089)
def drop(t):return 691.*S(t,35.458,36.089)
def cloudpath(t):
 pose=previous_path(t)
 if 33.089<t<33.394:
  # Ink thickness matters: let the ear just meet the hat, then spring free.
  pose=pose.copy()
  pose[1]+=2.85*S(t,33.09,33.19)*(1.-S(t,33.263,33.372))
 if not 35.471<t<36.087:return pose
 # The last gust supports the cloud for a breath before whisking it
 # towards the hand. Keep the centre between the lyrics and the ear.
 x,y,k,a,m=pose
 d=event(t,35.471,.553)
 return np.array((x+92.*d,y+23.*d,k,a+2.73*d,m))
def catpose(t):
 x,y,a,b,c=previous_catpose(t)
 return x,y+drop(t),a,b,c
def down(v,t):
 # A short downward pan begins just after the glint on the bolt.
 # The warmed lower edge of the sky rolls into the new page.
 dy=shift(t)
 if dy>-1246.999:
  with v.at(.0,dy):w.blue(v,t)
 with v.at(.0,1247.+dy):
  p=shape((-132,-73),(79,-101,285,-74,482,-86),
          (916,-77,1171,45,1553,-91),(1720,-154,1828,-162,2127,-132),
          (2115,1510),(-142,1481),())
  v.clipshape(p)
  wall(v,-9.,-174.,1933.,1096.,[SKY,C,C,0xffffedd6],[.0,.396,.715,1.])
def sky(v,t):
 if t<32.486:return w.blue(v,t)
 down(v,t)
 if t>35.575:
  q=S(t,35.575,36.047)
  x=522.;y=291.+210.*S(t,35.617,35.918)
  r=1648.*q
  from wx_candy import window
  window(v,t,x,y,r)
  if q<1.:
   v.dot(x,y,max(.0,r-13.),C,.835*(1.-S(q,.36,.984)),3.41)
# A single air current. Quiescent rain arcs slightly to the left.
GUSTS=((33.84,.566,478.),(34.555,.548,436.),(35.343,.461,536.))
def airpath(t):
 drift=-73.*(t-33.)
 for a,d,u in GUSTS:
  q=res(t,a+.046,a+d+.046)
  drift+=.5*u*d*(q-sin(tau*q)/tau)
 return drift
def breeze(t):
 return -73.+sum(u*event(t,a+.046,d)for a,d,u in GUSTS)
def lines(v,t):
 for j,(tr,d,speed) in enumerate(GUSTS):
  f=res(t,tr,tr+d)
  if not 0.<f<1.:continue
  with v.at(-64.+f*75.,9.+21.*j):
   p=shape((-237.,247.),(-32.,322.,132.,182.,205.,232.),
    (249.,266.,209.,311.,172.,277.),(151.,253.,170.,212.,223.,210.),
    (309.,203.,395.,293.,512.,276.))
   q=shape((-183.,172.),(85.,245.,128.,81.,388.,179.))
   r=shape((-104.,321.),(95.,359.,141.,282.,272.,301.),
     (377.,319.,406.,340.,530.,293.))
   a=sin(f*pi)**.72*(1. if j!=1 else .623)
   if j>0:
    p=shape((-205.,269.),(-51.,324.,66.,157.,252.,237.),
       (339.,273.,378.,207.,501.,196.))
   v.trace(q,S(f,.038,.734),J,4.71,a*.74,S(f,.21,.914))
   v.trace(r,S(f,.15,.941),SEA,4.57,a*.805,S(f,.372,1.))
   v.trace(p,S(f,.0,.777),SEA,6.19,a*.97,S(f,.259,.988))
def ornamental(v,t,a):
 # Keep the silhouette of the lyric block clear, even on a large pan.
 if a<.001:return
 u=t-32.938
 z=airpath(t)
 x=77.*u+.68*z
 with v.at(x,.0):
  for j in range(2):
   u0=(u*.436+.247+.63*j)%1.68
   p=shape((-718.,170.+37.*j),(38.,82.+54.*j,743.,455.,1166.,161.+20.*j),
           (1451.,-42.+44.*j,1846.,172.+44.*j,2113.,188.+44.*j))
   v.trace(p,u0,J,2.72-j*.51,.52*a,u0-.443+j*.077)
   p=shape((-742.,856.+50.*j),(154.,964.,596.,1058.,1038.,841.+33.*j),
        (1514.,641.+28.*j,1754.,1014.,2210.,756.+22.*j))
   v.trace(p,u0+.17,J,3.2-j*.76,.55*a,u0-.168+j*.064)
def bead(v,z,r,angle,a=1.,h=1.):
 if r<.17 or a<.001:return
 with v.at(*xy(z),r,angle,r*h):
  v.curve([(-.033,-1.56),(-.42,-.93,-.999,-.48,-.999,.246),
    (-.999,1.52,1.,1.56,1.,.216),(1.,-.5,.245,-1.217,-.033,-1.56),()],DROP,.0,a)
  v.curve([(-.791,.654),(-.334,1.012,.369,1.114,.965,.142),
      (.94,1.24,-.307,1.59,-.791,.654),()],DROPSHADE,.0,a*.917)
  v.oval(-.389,.066,.334,.653,FROTH,a*.98)
  if r>10.4:v.dot(-.259,.57,.091,FROTH,a)
@lru_cache(None)
def source(t,dx):
 # World location of the cloud's underside at the birth of the drop.
 x,y,k,a,m=w.path(t)
 return complex(x,y)+turn(a)*complex(dx*k,m*94.5)
@lru_cache(None)
def drops():
 rows=[]
 rng=rseed(2294)
 # Non-periodic intervals divide the small rain and the near beads.
 spots=(-171.,52.,176.,-64.,-210.,223.,-94.,-222.,83.,186.,-52.,144.)
 for j in range(43):
  born=33.243+.0531*j+rng.uniform(-.012,.012)
  dx=spots[j%len(spots)]+rng.uniform(-36.,28.)
  if 34.33<born<35.139 and abs(dx)<139.:continue
  rows.append((born,dx,rng.uniform(.64,1.28),rng.uniform(-28.,27.),.0))
 # Two beads reach the rail in the field of focus. The others disappear
 # behind an ear or drift back into the pale layer of rain.
 for j,(t,x,r) in enumerate(((33.281,-250.,8.17),(33.467,244.,7.9),
       (33.633,-227.,8.6),(33.878,194.,8.1),(34.184,-243.,8.44),
       (34.35,245.,8.62),(34.703,-241.,6.7),(35.157,216.,8.52),
       (35.347,-239.,8.24))):
  rows.append((t,x,1.08,5.*sin(j*4.36),r))
 return rows
def strike(v,t,x,r):
 if not .0<t<.186:return
 q=t/.186
 a=(1.-S(q,.16,1.))
 v.oval(x,1049.,16.+66.*q,3.+4.1*a,J,.788*a)
 for j in (-1.,1.):
  z=complex(x+26.*j*q,1046.-29.*sin(q*pi)*(1.-.26*j))
  bead(v,z,.427*r*a,-58.*j,a)
def rain(v,t):
 if not 33.21<t<35.961:return
 fade=1.-S(t,35.478,35.894)
 if fade<.001:return
 pan=sweep(t)
 b=breeze(t)
 d=airpath(t)
 for s,dx,z,u,r in drops():
  h=t-s
  if not .0<h<.85:continue
  p=source(s,dx)
  y=p.imag+z*(218.*h+1494.*h*h)+drop(t)-drop(s)
  x=p.real+pan-sweep(s)+u*h+z*(d-airpath(s))
  if r:
   dur=(sqrt(218.**2+4.*1494.*(1048.-p.imag)/z)-218.)/(2.*1494.)
   if h>dur:
    if h<dur+.186 and t<35.645:
     tx=p.real+pan-sweep(s)+u*dur+z*(airpath(s+dur)-airpath(s))
     with v.at(.0,drop(t)):strike(v,h-dur,tx,r*fade)
    continue
   f=S(h,.0,.068)*fade
  else:f=S(h,.0,.069)*(1.-S(h,.357,.573))*fade
  if 34.352<t<35.264:
   f*=1.-S(t,34.351,34.607)*(1.-S(t,35.11,35.251))*S(abs(x-599.),211.,131.)
  if x>971.:f*=1.-S(x,971.,1092.)
  if f<.002:continue
  vx=u+b*z
  vy=z*(218.+2988.*h)
  if r:
   bead(v,complex(x,y),r*f,degrees(atan2(-vx,vy)),min(1.,f*1.7),.975+.278*S(h,.09,.365))
  else:
   length=.025+.023*z
   c=mix(J,U,S(z,.6,1.25))
   v.line(x,y,x-vx*length,y-vy*length,c,(2.26+4.4*z)*f,min(.942,1.57*f))
def crown(v,t):
 # Cool bounced light from the underside follows the exact projected
 # ear and forehead contours, rather than a second drawing of the cat.
 p,b=cat.at(t)
 with v.at(*xy(p),cat.ZOOM):
  cat.plume(v,t)
  b.back(v)
  with v.at(*xy(b.center),b.size):
   cloth=kerchief(b.pose,b.breeze,b.slip,b.angle,b.short)
   tails(v,cloth)
   collar(v,cloth,.0j,1.019)
   knot(v,cloth)
   actor=p+cat.ZOOM*b.center
   x,y,k,a,m=w.path(t)
   touch=event(t,33.09,.38)
   da=cat.ZOOM*b.size
   dt=turn(-a)*(actor-complex(x,y))
   cx=-dt.real/da;cy=(97.*m-dt.imag)/da
   strength=S(t,32.988,33.219)*(1.-S(t,35.505,35.887))
   if strength>.001:
    def wash():
     with v.at(.0,.0,1.,a):
      pool(v,cx,cy,382.,293.,J,(.422+.095*touch)*strength)
      # The shadow's floating edge passes the ear before the brow.
      # Its depth varies with the distance between the hat and the fur.
      with v.at(cx,cy):
       p=shape((-324.,-297.),(-324.,22.),(-298.,101.,-246.,147.,-139.,146.),
        (-37.,130.,39.,160.,152.,133.),(267.,124.,338.,77.,335.,24.),
        (335.,-297.),())
       v.clipshape(p)
       pool(v,0.,65.,419.,168.,0xff7e91c8,(.248+.037*touch)*strength)
   # Cast onto fur only. Re-ink the contour once to keep the nominal
   # stroke width, especially on the ear crossing the underside.
   for s in (-1,1):
    ear=b.head.ears(s);pinna=ear.path(PINNA)
    v.path(pinna,FUR)
    with v.at():
     v.clipshape(pinna)
     if strength>.001:wash()
     ear.mark(v,DARK if s<0 else FOLD)
    v.path(pinna,INK,b.pen)
   v.path(b.head.contour,FUR)
   if strength>.001:
    with v.at():
     v.clipshape(b.head.contour)
     wash()
   v.path(b.head.contour,INK,b.pen)
   b.head.features(v)
   for root,mid,tip,r in b.head.whiskers():stroke(v,root,mid,tip,r)
def ear_tap(v,t):
 if not 33.164<t<33.469:return
 q=res(t,33.164,33.469)
 a=sin(pi*q)**1.43
 z=complex(*cat.ears(t)[0])
 for i in range(2):
  x=z.real-69.-34.*q+i*16.
  y=z.imag+14.+i*24.-17.*q
  v.bar(x,y,(25.+4.*i)*a,8.-25.*i,R,(6.23+.47*i)*a,a)
def swell(t):
 origin,roll=cat.crown(cat.TOUCH)
 start=cat.TOUCH-.347
 def bulb(s):
  x,y,k,a,m=w.path(s)
  rad=18.34*S(s,34.361,start)
  mark=551.+.326*(x-543.)
  h=y+97.*m/cos(radians(a))+(mark-x)*sin(radians(a))/cos(radians(a))
  return complex(mark,h+rad*.813)
 if t<start:
  q=S(t,34.361,start)
  return bulb(t),17.4*q,1.-.14*q,-5.,q
 u=res(t,start,cat.TOUCH)
 a=turn(roll)
 landing=origin-1j*a*(3.68+1.124*18.4)
 z=bulb(start)
 # The wind first gathers the suspended drop, then carries it right.
 drift=landing-z
 pt=z+complex(drift.real*(-.622*u+1.622*u*u),drift.imag*(.31*u+.69*u*u))
 deg=degrees(atan2(-drift.real*(-.622+3.244*u),drift.imag*(.31+1.38*u)))
 h=.86+.14*S(u,.23,.81)+.128*event(u,.046,.691)
 return pt,17.4+S(u,.02,.62),h,lerp(-5.,deg,S(u,.03,.43)),1.
def impact(v,t):
 dt=t-cat.TOUCH
 if not -.52<dt<.418:return
 if dt<.0:
  p,r,h,a,show=swell(t)
  bead(v,p,r,a,show,h)
  return
 o,roll=cat.crown(cat.TOUCH)
 p,slant=cat.crown(t)
 u=S(dt,.0,.074)
 q=1.-S(dt,.047,.172)
 if q>.001:
  with v.at(*xy(p),1.,slant):
   # The foot of the splat lies on the brow arc. It does not float.
   span=16.9+26.7*u
   h=(32.8-25.1*u)*q+2.93
   z=span**2/470.-2.42
   v.curve([(-span,z),(-span-2.,-h*.65,-span*.61,-h,-1.,-h),
     (span*.69,-h,span+1.4,-h*.47,span,z),
     (span*.43,-3.6,-span*.44,-3.6,-span,z),()],DROP,.0,q)
   v.oval(-4.,-.65*h-1.2,11.+10.*u,(8.-4.38*u)*q,C,q)
 for sign,vx,vy,r,d in ((-1,261.,683.,9.73,.333),(1,381.,749.,11.,.372),
              (-1,454.,437.,7.63,.253),(1,182.,506.,6.47,.279)):
  h=dt-(.027 if r<8. else .0)
  f=S(h,.0,.068)*(1.-S(h,d-.132,d))
  if f<.002:continue
  z=o+turn(roll)*complex(sign*(10.+vx*h),-8.-.861*vy*h+1384.*h**2)
  angle=degrees(atan2(-sign*vx,-.861*vy+2768.*h))
  bead(v,z,r*f,angle+roll,min(1.,f*2.))
def words(v,t,y,leave):
 with v.at(43.*leave,y-17.*leave):
  v.sing('hat',1340,409,112,N,'m700',1.08,0,4,how='bloom',a=1.-leave)
  v.sing('hat',1401,608,168,[U,N,N],'m900',1.08,4,how='drift',a=1.-leave)
def pickup(v,t):
 # Use the same type and baseline as the succeeding hand scene.
 v.sing('candy',464.,419.,112.,N,'m700',1.08,0,5,how='rise')
def story(v,t):
 sky(v,t)
 if 32.59<t<36.151:
  y=shift(t)+1247.
  leave=S(t,35.537,35.796)
  with v.at(sweep(t),y+drop(t)):
   ornamental(v,t,1.-leave)
  with v.at(.24*sweep(t),y+.136*drop(t)):
   lines(v,t)
  rain(v,t)
  if t<36.061:
   crown(v,t)
   ear_tap(v,t)
   impact(v,t)
  if t<36.064:
   dx=sweep(t)
   v.box(-17.+dx,1050.+y+drop(t),W+340.,58.,N,14.)
   v.bar(960.+dx,1056.+y+drop(t),2458.,.0,J,2.72,.429)
  if t<35.798:words(v,t,y,leave)
 if t<35.92:w.maincloud(v,t)
 else:
  from gesture import cotton
  cotton(v,t-35.92)
  pickup(v,t)
def install():
 if getattr(w,'_shower',False):return
 global previous_catpose,previous_path
 previous_catpose=w.catpose
 previous_path=w.path
 w.catpose=catpose
 w.path=cloudpath
 cat.ears.cache_clear()
 w._shower=True
 w.shift=shift
 w.sweep=sweep
 w.story=story
