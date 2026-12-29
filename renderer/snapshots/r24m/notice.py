"""One thought, three beats. The print's kitten sees the shutter,
checks it, and decides to press it. Local units are camera-body units.
"""
from pounce import *
import kitlook as kit
from curiosity import reach,act,close
from kerchief import tangent,quad
from kitlook import INK,FUR,ACC,GLOW,ink,hair
def pin(q):
 from sorrel import station
 return station(q)[0]
def clip(v,q):
 from sorrel import wear
 wear(v,q)
def lids(t,style):
 return (1.-close(t,1.172,.088,.039,.153))*(.928+.065*event(t,.691,.328)+(.072*event(t,1.32,.28) if style==2 else 0.)-.07*event(t,2.257,.413))
class Take:
 def __init__(self,t,style=2):
  self.t=t
  self.age=.871*t+.157
  self.s=1.85
  a=act('decide',t)
  self.dart=S(t,.854,.94)
  yaw=S(t,.993,1.434)
  grip=S(t,1.914,2.521)
  duck=event(t,.979,.542) if style else 0.
  accent=event(t,1.258,.456) if style==2 else 0.
  # Both shoulders lead the short wrist forward, this is not a reach
  # achieved by scaling the arm.
  x=94.-104.*arrive(t,.78,1.38)-21.*S(t,1.805,2.526)+5.1*duck-5.*accent
  y=-298.+5.*grip+444.*(1.-arrive(t,.183,1.248))+11.14*duck-13.*accent
  y+=a.breath+1.4*sin(4.94*t-.87)
  self.head=complex(x,y)
  self.body=complex(x+18.+16.*yaw,y+141.)
  self.tilt=-2.-4.6*S(t,1.39,2.37)+a.angle-2.53*accent+2.34*duck
  self.yaw=3.-22.3*yaw+3.6*grip-3.5*accent
  self.pitch=-2.7+18.*yaw+1.48*grip-5.33*accent+3.*duck
  self.eye=complex(.146-1.11*self.dart+.214*yaw-.164*grip,-.07+1.025*self.dart-.237*yaw+.136*grip)
  self.lids=(lids(t+.007,style),lids(t-.004,style))
  self.jaw=.47*S(t,.312,.739)*(1.-S(t,.834,.973))+.347*accent
  self.blush=.67+.21*accent-.27*duck
  self.neck=.52*self.tilt+6.24
  self.tie=self.head+complex(44.,37.5)*self.s*turn(self.neck)
def silk(q,j):
 t=q.t
 n=26
 c=[q.tie]
 w=[q.s*6.4]
 for i in range(n):
  u=(i+.5)/n
  delay=t-.226*u-.044*j
  lift=event(delay,.839,.662)
  up=event(delay,1.443,.574)
  a=18.*j-3.1-6.*lift+9.*up + (8.41+9.*u)*sin(6.771*u-6.021*t+j*.66)
  a+=8.6*sin(4.932*t-3.913*u)-11.47*event(delay,2.21,.45)
  c.append(c[-1]+turn(a)*(61.4-14.*j)*q.s/n)
  r=(i+1.)/n
  w.append(q.s*(6.17+3.61*sin(5.7*r-1.07)**2)*(1.-r**4.3)**.738)
 return c,w
def neck(v,q):
 with v.at(*xy(q.head),q.s):
  ink(v,[(-36.,20.),(-51.,59.,-36.,105.,-13.,128.),(77.,128.),(73.,82.,64.,41.,48.,23.),()],FUR,2.26)
 band(v,q)
def band(v,q):
 for j in (1,0):
  c,w=silk(q,j)
  d=tangent(c)
  top=[x+1j*r*u for x,u,r in zip(c,d,w)]
  bottom=[x-1j*r*u for x,u,r in zip(c,d,w)]
  ink(v,[*quad(top),*quad(bottom[::-1]),()],ACC,1.73*q.s)
 with v.at(*xy(q.head),q.s,q.neck):
  ink(v,[(-47.,23.),(-41.,39.,-11.,44.,46.,26.),(55.,39.,52.,42.,35.,48.),
        (-18.,64.,-54.,40.,-47.,23.),()],ACC,2.)
  ink(v,[(36.,26.),(50.,18.,62.,34.,57.,46.),(54.,50.,40.,46.,36.,40.),(32.,37.,31.,30.,36.,26.),()],ACC,1.76)
  hair(v,42.+32.j,47.+35.j,52.+42.j,1.35)
def fan(q):
 # The cheek pads lead as the kitten fixes on an object. Lift of the fan is
 # separate from the roll of the skull to leave air above the rewind knob.
 proj=kit.aim(q.yaw,q.pitch)
 for s in (-1.,1.):
  for j in range(3):
   t=q.t-j*.011
   point=S(t,.863,1.21)
   rise=event(t,1.31,.42)
   recoil=event(t,2.233,.394)
   a=proj(s*(40.+.93*j),5.55+4.32*j,1.)
   span=34.25+1.34*rise-.69*recoil
   if s>0.:span+=6.37*point
   else:span+=1.03*point-S(t,2.109,2.365)*(5.62+2.22*j)
   top=(-14.3*point if s<0. else -5.97-1.78*point)
   y=top-5.32+j*7.62+.8*sin(6.85*t-.6*j+s)-rise-recoil
   hold=0.
   if s<0:
    y-=S(t,2.186,2.386)*1.8+getattr(q,'bristle',0.)*(.418+.31*j)
    # The fan gathers against the cheek before the half-stop. Once the
    # eyes lift the whiskers flick clear of the raised wrist together.
    hold=S(t,2.981,3.17)*(1.-S(t,3.451,3.601))
    y+=hold*(8.87-3.47*j)
   tip=a+complex(span*s,y)
   m=lerp(a,tip,.49)-1j*(4.76+.23*j+.46*point-hold*(1.98-.71*j))
   yield a,m,tip,1.49-.14*j
def head(v,q):
 with v.at(*xy(q.head),q.s,q.tilt):
  kit.face(v,q.age,q.yaw,q.pitch,q.jaw,q.lids,q.eye,q.blush,fan(q),soft=True)
  clip(v,q)
def see(v,t,style=2):
 if t<.25:return
 q=Take(t,style)
 with v.at():
  v.clip(-396,-616,793,441)
  if t<1.875:neck(v,q)
  else:
   from shorepaw import enter
   enter(q).draw(v)
  head(v,q)
