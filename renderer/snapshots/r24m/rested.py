"""From the enamel window to the wink. Two pulses of the same closed lid.
The tiny ferry in the reflected sky keeps its course when she looks right.
"""
from graphics import *
import dawneye as waking
import eyelid as eye
from afterglow import Bay
from typing import NamedTuple
from acting_curves import Curve as K

touch=K(.154,.07,.24,.106,.3,.16,.352,.416,.424,.968,.452,1.,.776,1.,
     .875,.713,.992,.446,1.113,.353,1.204,.342,1.295,.381,1.369,.278,
     1.537,.013,1.594,.0,1.747,.035,1.876,.019,2.035,.061,
     2.089,.278,2.206,.979,2.233,1.,2.38,1.)

force=K(.299,.0,.39,.146,.482,.873,.566,.081,.684,1.058,.729,.969,.873,.036,1.068,.0)
lean=K(.299,0.,.461,-12.,.559,4.,.691,14.,.921,-2.,1.06,0.)
height=K(.299,0.,.453,-2.,.539,-.5,.667,-4.,.787,.0,
        .956,10.,1.169,14.,1.297,9.,1.384,.0,1.477,-6.,1.61,-3.,1.955,.0)
brow=K(.298,.0,.46,-10.,.531,-5.,.686,-15.,.775,-8.,.963,5.,
      1.173,3.,1.296,.0,1.457,21.,1.55,27.,1.72,16.,2.013,6.,2.182,.0)
watch=K(.254,-42.8,.429,-42.,.519,-38.,.672,-34.,.94,-30.,
        1.257,-32.,1.294,-34.,1.382,55.,1.495,49.,1.839,55.,2.069,61.,2.366,61.)

class Aim(NamedTuple):
 x:float
 y:float
 c:float

class Daylight(Bay):
 def __init__(self,u,x,y,c):
  super().__init__(u,Aim(x,y,c),566.)
  # Shoreline, sun and vessel move together. The iris turns farther.
  self.x=-.843*(x+31.)
  self.y=-.843*(y+17.)
 def sun(self):
  return 62.,-39.,60.8
 def ship(self):
  return -42.+(self.t-.833)*31.,53.+2.41*sin(self.t*3.2+.639)
 def icon(self):
  return (*self.point(*self.ship()),self.azimuth(*self.ship()))
 def glints(self):
  t=self.t
  c=self.d.c
  u=1.-S(c,.082,.545)
  z=1.-S(c,.179,.432)
  w=1.-S(c,.265,.553)
  g=event(t,1.255,.591)
  x,y=self.point(-66.,-155.)
  xx,yy=self.point(143.,-123.5)
  bx,by=self.point(160.,-55.)
  y+=88.*(1.-u)+29.*event(c,.043,.459)
  x-=.294*self.x+9.*(1.-u)
  return [(x,y,49.*u),
          (x+70.516*u,y-50.813*u,15.25*u),
          (xx,yy+29.*(1.-z),z*(30.6+10.4*g)),
          (bx,by+13.*(1.-w),12.8*w)]
 def shines(self,v):
  A,B,C0,D0=self.glints()
  if A[2]>.15:v.dot(*A,C)
  if B[2]>.15:v.dot(*B,C)
  v.star(*C0,C,1.,self.t*8.-10.)
  if D0[2]>.15:v.dot(*D0,C)
 def stripes(self,v):
  t=self.t
  for j in range(28):
   amp=.445+.555*sin(t*2.67+j*3.39)**2
   a=j/28
   xx=182.*sin((j+.351)*2.39996+.116*t)+8.1*sin(2.56*t+.381*j)
   yy=10.+128.*a
   size=6.2+amp*(14.+14.*a)
   v.poly(self.contour(yy,xx-size,xx+size,9),L,2.4+1.73*a,.73+.19*amp)
  for i in range(11):
   x=62.+(19.+2.9*i)*sin(i*4.33+t*1.21)
   y=6.+9.29*i+1.66*cos(i*1.87+t*2.56)
   w=13.-.54*i+8.3*sin(5.45*t+.925*i)
   v.poly(self.contour(y,x-w,x+w,10),F if i%4==1 else C,2.95+1.22*i/10.)
  for j in range(2):
   h=event(t,1.311+j*.197,.532)
   v.star(*self.point(62.+39.-69.*j,27.+43.*j),13.4*h,C,1.,7.+14.*h)
 def shipmark(self,v):
  x,y,a=self.icon()
  with v.at(x,y,1.,a):eye.boatlight(v,self.t,0.,0.,.351,False)
 def face(self,v):
  with v.at(self.d.x,self.d.y):
   v.dot(0,0,207.5,N)
   with v.at():
    v.disc(0.,0.,205.)
    v.all(U)
    v.dot(-6,122,177,L)
    v.dot(0,-16,123.5,N)
    v.poly(self.disc(*self.sun()),R,close=True)
    top=self.contour(0.,-362.,362.,169)
    v.poly([*top,(283,253),(-283,253)],N,close=True)
    v.poly(top,L,2.4,.93)
    self.stripes(v)
    self.shipmark(v)
    self.shines(v)
   v.dot(0.,0.,207.5,N,1.,11.)

def glance(t):
 c=lerp(eye.rub(t),touch(t),S(t,.299,.361))
 p=force(t)*.984
 a=lean(t)*1.13
 f=brow(t-.00637)*1.08
 w=force(t-.02548)*.984
 g=lerp(eye.read(t),watch(t),S(t,.299,.521))
 return c,p,a,f,w,g

def edge(t,c,p,a,w):
 u,d=eye.eyelids(c,p)
 lift=height(t-.03276)*(.42*(1-c))
 for guide in (u,d):
  guide.k[1,1]+=lift-32.*p-a
  guide.k[2,1]+=lift-30.*p+a
  guide.k[0,0]+=1.08*p*3.9
  guide.k[3,0]-=1.08*p*7.4
  guide.k[3,1]-=1.08*w*7.6
  guide.k[1:3,0]+=1.08*a*.38
 return u,d

def expression(v,u,c,p,w,f):
 if u<=.299:return eye.expression(v,c,p,1.)
 a=lean(u-.023*.91)*.216
 k=1.3*w+.86*c-f*.065
 with v.at(-p*1.5,10*c+9*w-f,1.,k):
  v.curve([(-332.,-270+f*.187),(-81.,-401.-p*13.,166.,-371.+w*4.,316.,-314.-f*.119),
    (117.,-344.+w*2.,-130.,-357.-w*9.,-302.,-242.+f*.187),()],N)
 for j in range(5):
  h=force(u-.018*.91-j*.0032)*.984
  v.line(141+54*j+a*h,280.-h*(10.+j),141+54*j-43+a*h*1.42+2.8*h,350.-h*(7.+.83*j),R,11.)

def pick_up(v,g,c,u):
 # Carry the crease from the train window. Its two ends go under the lash.
 k=S(u,.299,.35)
 t=np.linspace(0.,1.,131)
 p,_,n=g.points(t)
 w=eye.width(t,c)[:,None]
 eye.tapered(v,p-n*(.55+.465*w*c+k*.61*(1.-c)),p+n*w*(1.-.465*c),N)
 older=1.-S(c,.24,.736)
 newer=1.-S(c,.206,.592)
 a=np.linspace(0.,1.,85)
 s=lerp(.402,.421,k)+lerp(.006+.302*older,.146+.16*newer,k)*(a-.5)*2
 f,_,normal=g.points(s)
 z=eye.width(s,c)*(1.-.465*c)
 mid=f+normal*(z+lerp(3.+23.6*older,-3.+29.6*newer,k))[:,None]
 delta=normal*lerp(.36+3.33*older*np.sin(a*pi)**.48,newer*(.21+3.12*np.sin(a*pi)**.62),k)[:,None]
 if k<1. or newer>.003:eye.tapered(v,mid-delta,mid+delta,N)
 for j in range(4):v.curve(waking.curve_fan(g,c,j),N)

def under(v,g,c,k):
 a=np.linspace(0.,1.,115)
 p,_,n=g.points(a)
 f=S(1.-c,.29,.491)
 r=(1.18+2.45*np.sin(a*pi)**.41)*(1.-S(c,.791,.975))
 x=np.clip((.727+.423*f-a)/.146,0.,1.)
 r*=lerp(1.,x*x*(3.-2.*x)*np.minimum(1.,a/.021)**.61,k)
 if r.max()>.02:eye.tapered(v,p+n*r[:,None],p-n*r[:,None],N)
 show=(1.-S(c,.441,.597))
 if show>.02:
  for j,t in enumerate((.795,.824,.855)):
   x,d,u=g.points(t)
   B=x-u*11
   H=B-u*(27.-j*2)*show+d*6.2
   mid=.5*(B+H)
   v.curve([tuple(B-3.12*d),(*(mid-3.6*d),*H),(*(mid+2*d),*(B+1.3*d)),()],N)

def gesture(v,u):
 c,p,a,f,w,g=glance(u)
 up,low=edge(u,c,p,a,w)
 if c<.99999:
  with v.at():
   v.clipshape(shape(tuple(up.k[0]),up.letter(),low.letter(False),()))
   v.all(0xfffffcf4)
   if u<.6:
    with v.at(.0,height(u)):
     eye.eye_ink(v,u,c,g,N,L,C,R,False,0)
   else:
    y=height(u)-23.-4.*event(u,1.3,.74)
    Daylight(u,g,y,c).face(v)
 under(v,low,c,S(u,.299,.35))
 pick_up(v,up,c,u)
 expression(v,u,c,p,w,f)

def shore(v,u,h):
 if u<=.299 or u>=2.233:
  return eye.lash(v,638,540,h,u,closed=1. if u>=2.233 else None)
 with v.at(638.,540.,h):gesture(v,u)
