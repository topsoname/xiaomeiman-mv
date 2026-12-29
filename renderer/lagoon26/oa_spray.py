"""Wind and spray tied to the silhouette where the whale touches the water."""
from oa_breach import *
import fanwater as fx
G=fx.G
@lru_cache(50)
def probe(t):
 return voyage.swim_pose(None,t)
def wing(m,i):
 # Tip of the two articulated flippers in the original 3D pose.
 x,r,y,z=[np.interp(-121,m.stations,arr) for arr in (m.x,m.rad,m.y,m.z)]
 p,q,w=314.,260.,-42.
 a=.62+.38*sin(m.clock*2.13-.5-.27*q/270.)+i*.09-(m.scull if i<0 else 0.)
 X,Y=m.one(x+p,y+.347*r+.13*p+1.1*sin(a)*q+cos(a)*w,
           z+i*(.778*r+.02*p+cos(a)*q-sin(a)*w))
 return complex(X,Y)
def tail(m):
 x,y,z=m.x[-1],m.y[-1],m.z[-1]
 phase=m.clock*2.13
 slope=m.dy[-1]/(x-m.x[-2])+.06-.088*cos(phase+1.74)
 roll=1.0-.23*cos(phase*.8)
 vec=np.array([1.,slope,m.dz[-1]/(x-m.x[-2])])
 vec/=np.linalg.norm(vec)
 side=np.array([.0,-sin(roll),cos(roll)])
 axle=side-np.dot(vec,side)*vec
 axle/=np.linalg.norm(axle)
 norm=np.cross(axle,vec)
 p=np.array([x,y,z])+146.*vec-175.*axle+9.*norm
 return complex(*m.one(*p))
def throat(m,s):
 p=m.lower
 station=m.stations[m.start:]
 return complex(*(np.interp(s,station,x) for x in p.T))
def locations(m):
 return throat(m,-389.),throat(m,-219.),wing(m,-1),wing(m,1),tail(m)
def calibration(stamps):
 print('t  pan  level   [rostrum chin bluefin rearfin fluke]  x y distance to crest')
 for t in stamps:
  m=probe(t-soundings.CUT);h=fx.wave(t-soundings.CUT)
  print('%.3f'%t,round(h.ch.pan),round(h.level),*[(round(p.real),round(p.imag),round(h.level_at(p.real)-p.imag))for p in locations(m)])

class Film:
 """A small mass carried up with the shoulder; its high part tears free.
 Each tip leaves with the same tangent as the fluid curtain underneath it.
 """
 def __init__(self,at,x,s,d,h,w):
  self.at=at;self.x=x;self.s=s;self.d=d;self.h=h;self.w=w
  self.arm=[]
  for j,(q,r,y) in enumerate(((.23,.76,.42),(.521,1.,1.),(.73,.624,.674),(.82,.847,.242))):
   z=at+.079*q
   self.arm.append(fx.Bead(z,x+s*w*(q-.19),d*r*s,h*y**.493,2.7+4.1*y))
 def draw(self,v,a):
  t=a.t;dt=t-self.at
  if dt<.0 or dt>self.h+.33:return
  for bead in self.arm:
   bead.draw(v,a,.933)
  k=pump(dt,.0,.122,.321)
  if k<.001:return
  s=self.s
  # The neck is an asymmetric breaking arc. Place its round tip at the
  # ballistic bead until the surface film tears, then collapse to the crest.
  top=self.arm[1].locate(a)
  x=top.real
  thin=S(dt,.153,.334)
  H=max(.0,a.level_at(x)-top.imag)*(1.-thin)
  w=self.w*(.52+.48*k)
  if H<.9:return
  def z(dx,h):
   q=x+dx*s*w
   return complex(q,a.level_at(q)+1.-h*H)
  def bez(a1,b1,a2,b2,a3,b3):return (*xy(z(a1,b1)),*xy(z(a2,b2)),*xy(z(a3,b3)))
  A=[xy(z(-1.67,0.)),bez(-.96,.011,-.89,.183,-.721,.406),
     bez(-.728,.29,-.681,.256,-.606,.246),
     bez(-.355,.246,-.126,.477,-.018,.985),
     bez(-.007,1.024,.012,1.041,.021,.994),
     bez(.014,.762,-.102,.334,.142,.223),
     bez(.161,.219,.202,.27,.263,.411),
     bez(.268,.157,.494,.043,1.01,.0)]
  back=np.linspace(z(1.01,.0).real,z(-1.67,.0).real,34)
  body=shape(*A,*[(float(b),float(y)) for b,y in zip(back,np.interp(back,a.x,a.crest)+1.27)],())
  v.path(body,0xff87beee,a=min(1.,k*2.))
  with v.at():
   v.clipshape(body)
   v.curve([xy(z(-1.543,0.)),bez(-.961,.016,-.993,.071,-.728,.248),
           bez(-.768,.228,-.619,.11,-.486,.174),bez(-.159,.32,-.097,.486,-.032,.629),
           bez(-.211,.139,.179,.125,.202,.165),bez(.343,.024,.78,.026,1.121,-.024),
           xy(z(.0,-.532)),()],0xffd1ebff,a=.932*k)
  v.curve(A,C,3.19*k,k)
@lru_cache(None)
def aprons():
 return (Film(.318,529.,-1.,341.,.757,82.),Film(.334,952.,1.,364.,.779,112.),
         Film(.484,1095.,1.,273.,.642,88.))
def crest_blow(v,h):
 # Foam pieces are born at, and remain on, the moving band, well below her eye.
 for j in range(31):
  i=j%2;sign=(1,-1)[i]
  p=5.3221*j
  birth=.264+.017*(j%11)+.103*(.5+.49*cos(p*2.52))
  duration=.444+.146*cos(p)
  age=h.t-birth
  if not .0<age<duration:continue
  k=age/duration
  a=sin(pi*k)**.902
  px=(807.+76.*sin(p) if sign>0 else 577.+68.*sin(p))+sign*(age*506.+29.*cos(13.1*j))
  y=h.level_at(px)+(.5+.5*sin(6.47*j))*22.14+7.
  w=(9.+6.*sin(2.51*j))*a
  z=(4.2+2.8*cos(4.12*j))*a
  with v.at(px,y,1.,degrees(atan2(h.level_at(px+12.)-h.level_at(px-12.),24.))):
   v.oval(0.,0.,w*1.7,z*1.59,C,a)
   if j%3==0:v.dot(.36*w*sign,z+6.32,1.93*a,C,.84*a)

def ref(t):
 c=fx.wave(t).ch
 return complex(c.pan,c.horizon)
class Release:
 """A drop inherits a fraction of the surface velocity on release. Integrate
 downward in water coordinates, moving the camera separately. The impact ring
 begins at the time its center crosses the plane rather than at a chosen frame.
 """
 def __init__(self,t,tip,size,bias,depth,slide):
  self.t=t;self.r=size;self.tip=tip;self.a=depth
  def position(u):
   m=probe(u)
   return (locations(m)[tip] if tip>=0 else throat(m,float(tip)))-ref(u)
  self.p=p=position(t)
  q=(p-position(t-.007))/.007
  self.w=w=complex(q.real*slide+bias,q.imag*(.417+.124*slide))
  self.life=max(.007,(sqrt(max(.0,w.imag**2+2.*G*(depth-p.imag)))-w.imag)/G)
 def at(self,t):
  return self.p+self.w*t+(.5j*G*t*t)
 def ink(self,v,u,c):
  age=u-self.t
  if age<=.0 or age>self.life+.27:return
  if age>self.life:
   p=self.at(self.life)+c
   q=(age-self.life)/.27
   a=(1.-q)**1.38
   i=27.8*q**.75+3.4
   with v.at(p.real,p.imag,1.,.0,.194):
    v.arc(.0,.0,i,3.,156.,C,3.41,.77*a)
    v.arc(.0,.0,i,181.,133.,L,2.43,.61*a)
   return
  p=self.at(age)+c
  z=age/self.life
  r=self.r*S(z,.0,.158)
  a=1.-S(z,.856,1.)
  w=self.w+G*age*1j
  # Surface tension makes the drop almost round at its apex.
  f=1.+min(.596,abs(w)*.00119)
  with v.at(p.real,p.imag,1.,degrees(atan2(w.imag,w.real))):
   v.oval(.0,.0,2*r*f,2*r/sqrt(f),0xffd6edff,.912*a)
   if r>3.221:v.oval(-r*.41,-r*.18,.769*r,.602*r,C,.916*a)
@lru_cache(None)
def beads():
 return tuple(Release(*z) for z in (
   (.498,-408,5.94,-31.,89.,.461),(.541,-354,3.93,-11.,94.,.473),
   (.615,-352,4.13,7.,96.,.481),(.694,-196,6.16,36.,101.,.482),
   (.758,-173,3.79,52.,82.,.397),(.978,2,5.71,31.,104.,.594),
   (1.086,2,3.99,52.,92.,.389),(1.234,3,5.46,-7.,127.,.531),
   (1.337,3,4.04,-12.,127.,.552),(.976,4,6.93,28.,73.,.491),
   (1.019,4,4.72,51.,69.,.591),(1.136,4,5.37,59.,76.,.492),
   (1.162,4,3.89,32.,79.,.311),(1.284,4,5.03,72.,72.,.521)))
def wash(v,h):
 # At the back of the wave the departing fluke pulls a broad, low fan.
 # The brightest and widest motion follows the taped wash at 167.6466.
 u=h.t;born=.9267;dt=u-born
 if not .0<dt<1.459:return
 c=h.ch
 pivot=tail(probe(born))-ref(born)
 x=pivot.real+c.pan
 y=c.horizon+pivot.imag
 q=pump(dt,.0,.5799,1.426)
 a=pump(dt,.0,.326,1.315)
 # The two transverse arms have different radii, slopes and rates of spread.
 for j in range(2):
  w=42.+(516.-88.*j)*dt**.861
  v0=x-(85.+69.*j)*dt
  yi=y+7.*j-16.*q
  z=np.linspace(-1.,1.,136)
  X=v0+w*z
  r=20.+j*6.
  edge=(1.-z**2)**1.85
  curl=np.exp(-((z-.357+.119*j)/.302)**2)
  left=np.exp(-((z+.453)/.213)**2)
  l=.343+.29*left+.75*curl+.08*np.cos(14.2*z-.935*dt)
  Y=yi-r*q*edge*(.311+l)+.113*r*np.sin(z*4.+j)
  ribbon(v,X,Y,q*edge*((34.+21.*j)*l),COLD if j else COBALT,.711*a)
  ribbon(v,X,Y+3.3,q*edge*(6.5+9.7*l),L,.697*a)
  ribbon(v,X,Y,q*edge*(2.8+5.2*l),C,.919*a)
  for k in range(5):
   qk=sin((j+1)*47.64+k*2.17)
   a1=.972*abs(qk)*(.474+.51*sin(.83*k+4.1*dt))
   central=v0+w*qk*.74
   position=np.interp(central,X,Y)
   wavelet(v,central,position+14.+12.*cos(4.72*k),18.+26.*a1,4.12+3.*q,C,.641*a*a1)
 # The droplets carried off by the upstroke here are fine, with a long oblique fall.
 for j in range(18):
  f=2.943*j;start=.038+.021*j
  lifetime=.281+.346*(.52+.46*sin(f*1.37))
  z=(dt-start)/lifetime
  if not .0<z<1.:continue
  dx=(1. if j%3 else -1.)*(38.+j*3.51+z*(148.+74.*cos(f)))-83.*dt
  dy=-4.*z*(1.-z)*(32.+27.*cos(f*1.504))-23.*q
  r=(3.92+1.71*sin(f*19.395))*sin(pi*z)**.74
  v.dot(x+dx,y+dy,r,C,.874*a)
def after(v,h):
 if not 166.619<v.t<168.53:return
 if h.t>=.926: wash(v,h)
 c=complex(h.ch.pan,h.ch.horizon)
 for bead in beads():bead.ink(v,h.t,c)

def install():
 if getattr(fx,'_oa_spray',False):return
 fx._oa_spray=True
 swap=fx.cast
 def spray(v,s,index=None):
  if not 166.365<v.t<168.175 or not s.live or index is not None:return swap(v,s,index)
  if s.t>1.95:return swap(v,s)
  with v.at():
   # The fingers on the far side always pass behind the rising head.
   v.clipshape(probe(s.t).outline,True)
   swap(v,s,(1,2,4,5,6))
   air=S(s.t,.477,.622)
   if air>.001:
    if air<1.:v.c.saveLayerAlpha(sk.Rect.MakeLTRB(85.,468.,1671.,1052.),round(255.*air))
    swap(v,s,(0,3))
    if air<1.:v.end()
  for f in aprons():f.draw(v,s)
  crest_blow(v,s)
 fx.cast=spray
 bare=soundings.Channel.shore
 def wake(ch,v):
  bare(ch,v)
  if 166.619<v.t<168.53:after(v,fx.wave(ch.b))
 soundings.Channel.shore=wake
