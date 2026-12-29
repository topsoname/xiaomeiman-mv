"""Three flowers and three lights in a jar. A visitor arrives from the
moon and leads the little lights out through a real opening in the lip."""
from seaglass import *
from acting_curves import Curve as K
from dataclasses import dataclass

START=127.861
AT=131.074
# The camera begins to pick up the jar with the incoming note.
LIFT=130.781
CLEAR=131.294
CATCH=130.836
SEND=(131.35,131.57,131.80,132.,132.16,132.56)
ROLL=K(-.75,0.,-.223,0.,-.125,1.16,-.041,-1.55,.115,-2.41,.29,-9.6,.539,-6.56,
    .803,-20.21,.965,-24.44,1.18,-31.51,1.52,-44.26,1.81,-42.,2.11,-38.)
SLOSH=K(-.391,0.,-.222,0.,-.036,-1.,.215,1.51,.48,-2.38,.763,.97,
         1.023,3.116,1.171,-1.34,1.452,.9,1.613,3.465,1.93,-2.,2.18,.2)
RIBBON=K(-.67,-18.,-.32,-16.,-.16,-20.,.05,-30.,.36,-3.,.694,-13.,
          1.11,12.,1.41,3.3,1.61,-14.,1.91,5.,2.23,1.)
TREMOR=K(-.53,4.,-.21,4.,.017,18.,.318,-7.,.49,14.,.83,1.,.98,22.,1.262,-11.,1.6,6.,1.796,-7.,2.079,4.)
def base(u):
 z=.344+.012*ease(u/3.1)
 x=851-42*ease(u/3.1)
 y=921-z*324.
 return x,y,z

@dataclass
class Exposure:
 t:float
 push:object=None
 def __post_init__(self):
  t=self.t
  self.u=u=t-START
  self.delta=d=t-AT
  self.p=p=S(t,LIFT,CLEAR) if self.push is None else self.push(t)
  self.x0,self.y0,self.scale0=base(u)
  self.z=self.scale0*(1.052/self.scale0)**p
  self.x=lerp(self.x0,916+27*sin(d*3.62+.27)-17*S(d,.68,1.62),p)
  self.y=lerp(self.y0,498+54*ease(d/1.856)-10*cos(d*5.4),p)
  self.glow=event(t,CATCH-.096,.423) if self.push is None else S(t,CATCH-.009,CATCH+.106)*(1.-S(t,CATCH+.119,CATCH+.33))
  self.m=Jar(ROLL(d),FRACTION+.029*S(t,CATCH,CATCH+.183),SLOSH(d),
             lerp(9.1,7.7,p)+1.2*sin(3.2*d)*p)
  self.sway=RIBBON(d)-8.*sin(u*4.86)*(1.-p)
  self.twitch=TREMOR(d)-7.*cos(u*5.903)*(1.-p)

def at_water(q,i):
 # Vary the depth on separate orbits. The far stars initially move
 # with the liquid; the rising elements will follow a different path.
 m=q.m
 t=q.u
 x,d,r=LAYOUT[i]
 x+=6.8*cos(t*3.18+i*3.75)
 if i in (0,5):x+=16.
 y=lerp(m.h,268,d)+6*sin(t*3.1-i*7.43)
 # Transfer a petal to its new pool of buoyancy. Deeper objects
 # travel farther after the side of the jar dips under them.
 w=S(-m.roll,4.,42.4)
 qx,qy=((32,214),(119,235),(186,116),(-19,130),(35,51),(-112,48))[i]
 return (lerp(x,qx+7*cos(3.87*t+i*3.3),w),lerp(y,qy+6.3*sin(5.09*t+i),w),r)

LANDX,LANDY,LANDZ=base(CATCH-START)
LANDY+=LANDZ*Jar(0.,FRACTION).h
VISITX=K(.03,1502.,.543,1351.,1.104,1197.,1.716,1147.,1.98,1107.,2.161,1049.,
         2.457,930.,2.71,847.,2.884,812.,CATCH-START,LANDX,3.1,809.)
VISITY=K(.04,-188.,.551,8.,1.107,119.,1.713,252.,1.997,344.,2.15,398.,
         2.49,496.,2.717,621.,2.886,745.,CATCH-START,LANDY,3.1,845.)
def moonplace(u):
 pan=ease(u/3.213)
 return 981-9*pan,347.-119*arrive(u,.07,3.9),139+8*pan
orbit=K(.35,-93.,.913,-51.,1.57,-7.6,1.983,31.,2.287,63.,2.58,87.,3.1,118.)
def incoming(t):
 u=t-START
 x,y,z=base(u)
 p=np.array([(VISITX(u)-x)/z,(VISITY(u)-y)/z])
 a,b,r=moonplace(u)
 k=S(u,.83,1.41)*(1.-S(u,2.168,2.736))
 pos=np.array(pt(a,b,1.28*r,orbit(u)))
 return p*(1-k)+(pos-(x,y))*k/z
def visitor(v,q):
 u=q.u
 if u<.135 or q.t>CATCH+.29:return
 first=max(0.,q.t-.231)
 last=min(q.t,CATCH+.029 if q.push is None else CATCH)
 if first>last:return
 pts=np.array([incoming(t) for t in np.linspace(first,last,33)])
 x,y=pts[-1]
 lean=degrees(atan2(y-pts[-7,1],x-pts[-7,0]))
 br=1.-S(q.t,CATCH+.014,CATCH+.221)
 r=(50+41*event(u,1.57,.742)-14*S(u,2.32,2.846))*br
 with v.at():
  v.poly(pts,P,6.9,br*.9)
  v.poly(pts[19:],C,4.16,br)
  for i in range(0,28,4):
   xx,yy=pts[i]
   dx,dy=pt(0,0,39*(1-i/30)*sin(i*4.73),lean+90)
   v.dot(xx+dx,yy+dy,3.92+i*.158,P,(.46+i/60)*br)
  if q.push is not None and q.t>=CATCH:return
  v.star(x,y,r,P,br,-17.+u*51.,1.07)
  v.star(x,y,r*.49,C,br,-17.+u*51.,1.07)
  v.dot(x,y,r*.123,C,br)
# Each sung note lifts a gold point and two small, staggered echoes.
# (fraction across the mouth, lateral offset of the underwater guide)
ORBIT=((.8,0.),(-.7678,0.),(.6737,0.),(-.5254,0.),(.3347,0.),(-.1171,0.),
       (.625,-43.),(-.0625,-43.),(-1.,0.),(.25,0.),(-.5625,0.),(.6875,0.),
       (-.9375,0.),(-.1875,-43.),(-.625,0.),(.0625,0.),(-.6875,0.),(-.1028,0.))
def outpath(q,when,i,lag,seed,span=.29):
 age=q.t-when-lag
 m=q.m
 lane,sweep=ORBIT[seed]
 j=np.array(m.cam(lane*73.,LIP))
 c=np.array(m.cam(lane*74.,-158.))
 if age<=0:
  x0,y0,r0=at_water(q,i)
  f=res(age,-span,0.)
  a=np.array((x0,y0))
  b=np.array(m.cam(lane*72.+(1-f)*35+sweep,-87.))
  return a*(1-f)**3+3*b*f*(1-f)**2+3*c*f*f*(1-f)+j*f**3
 k=age
 bend=1-exp(-5.*k)
 fan=27.+103.*bend
 vx=-(221+93*sin(seed*2.8))
 vy=-(546.+57*cos(seed*2.11))
 # Inherit the tangent of the last cubic at the lip, then let the
 # acceleration of each different spark take over the skyward arc.
 leaving=3.*(j-c)/span
 delta=leaving-np.array([vx+135.*sin(seed*13.9),vy])
 x=j[0]+k*vx+fan*sin(k*10.3+seed*13.9)*bend
 y=j[1]+k*vy-165.*k*k
 return np.array((x,y))+delta*(k*exp(-k/.051))

def exhale(v,q):
 for i,(when,light) in enumerate(zip(SEND,(3,5,1,3,1,5))):
  for j,(lag,weight) in enumerate([(0.,1.),(.054,.56),(.107,.33)]):
   age=q.t-lag-when
   span=.284+.04*j
   if age < -span or age>.798:continue
   x,y=outpath(q,when,light,lag,i*3+j,span)
   if q.push is not None and i==5 and j==0 and age>.0:
    from windowkey import handover,FREE
    if q.t>=FREE:continue
    x,y=handover(q,x,y)
   launch=S(age,-span,-.063)
   a=(1.-S(age,.53,.77))*launch
   if a<=0.:continue
   z=(21.4+9.3*event(age,-.128,.31))*weight*a
   col=P if j!=1 else C
   theta=92*q.delta-40*i
   if -.115<age<.169 and z>.2:
    # A sliver of night ink keeps the white echo legible across the rear
    # rim. The front of the rim still passes in front of every spark.
    k=S(age,-.115,-.013)*(1.-S(age,.068,.169))
    with v.at(x,y,z/100.,theta,z*1.16/100.):
     mark=[(0,-100),(12,-24,24,-12,100,0),(24,12,12,24,0,100),
           (-12,24,-24,12,-100,0),(-24,-12,-12,-24,0,-100),()]
     v.curve(mark,D,390./z,a*k)
   v.star(x,y,z,col,a,theta,1.16)
   v.dot(x,y,z*.193,C,a)
   if j==0 and age>.047:
    v.dot(x-5.,y+19.,3.3*a*S(age,.047,.101),C,a*.87)

def beaker(v,q):
 m=q.m;d=q.delta
 with v.at(q.x,q.y,q.z):
  jarwall(v,m,True)
  fluid(v,m,q.u,q.glow+.4*event(d,.15,.55),True)
  for i in range(6):
   x,y,r=at_water(q,i)
   shrink=1.
   if i in (1,3,5):
    end={3:SEND[3],1:SEND[4],5:SEND[5]}[i]
    shrink=1.-S(q.t,end-.312,end-.063)
   drift(v,m,q.u*1.1,i,x,y,r,shrink)
  bubbles(v,q)
  visitor(v,q)
  if q.push is not None and CATCH-.002<=q.t<CATCH+.426:
   from jarcamera import rings
   rings(v,q)
  elif q.glow:
   v.oval(0,m.h+4,67+312*(1.-q.glow),31-6*q.glow,C,q.glow,4.)
   v.star(0,m.h,81*q.glow,C,.95,-9+53*q.glow)
   for s in (-1,1):
    a=S(q.t,CATCH-.04,CATCH+.19)
    v.star(s*(28+(97 if s<0 else 51)*a),m.h-(99 if s<0 else 118)*a,
           22*event(q.t,CATCH-.029,.354),P,1,45-61*a)
  if q.t>131.:exhale(v,q)
  shine(v,m,q.u,True,q.sway,q.twitch)

def bubbles(v,q):
 # Small bubbles leave the flowers and vanish at the free surface.
 m=q.m
 with v.at():
  v.clipshape(polygon(m.silhouette(INNER+6)))
  for i in range(8):
   j=i%3
   x,y,r=at_water(q,j*2)
   s=(q.u*(.84+.19*sin(i*2.69))+i*.431)%1
   f=sin(pi*s)
   a=f*min(1.,max(0.,(y-m.h-59.)/86.))
   if a<=.04:continue
   px=x+(r+12.+9.*sin(5*s+i))*(1 if i%2 else -1)
   h=m.h+12+sin(radians(m.lean))*px
   py=lerp(y-14.,h,s)
   v.dot(px,py,(4.5+2*sin(i*11.4))*f,C,a*.84,1.8 if i%4 else 0)
