"""The air above the first line. A single rising disc seen through the camera,
at the water's edge, and under the hands of the clock."""
from paper import *
from dataclasses import dataclass
from indicate import keys
from dawnwater import linear,sea,chosen
import wings
from math import tan

def lift(v,x0,y0,n,b):
 with v.at(x0,y0,n,0.,b):
  v.curve([(-509.,7.),(-492.,-1.,-478.,-6.,-408.,-7.),
    (-381.,-7.,-332.,-11.,-280.,-13.),(-248.,-65.,-223.,-61.,-206.,-61.),
    (-193.,-107.,-119.,-107.,-98.,-83.),(-83.,-126.,-47.,-153.,-2.,-121.),
    (23.,-142.,71.,-104.,77.,-82.),(116.,-71.,130.,-62.,135.,-40.),
    (155.,-57.,179.,-54.,194.,-37.),(239.,-30.,266.,-34.,303.,-13.),
    (397.,-7.,437.,-7.,495.,-2.),(386.,4.,366.,6.,281.,6.),
    (260.,19.,142.,13.,67.,15.),(30.,27.,-127.,20.,-190.,20.),
    (-221.,15.,-246.,19.,-292.,9.),()],C)
  v.curve([(-186.,-41.),(-163.,-72.,-114.,-69.,-93.,-45.),
   (-35.,-92.,-7.,-70.,8.,-45.),(60.,-50.,110.,-47.,154.,-19.),
   (49.,-24.,13.,-13.,-72.,-14.),(-178.,-13.,-219.,-21.,-301.,-16.),()],0xffffe7bd,a=.65)
  v.bar(-301.,34.,174.,0.,C,9.)
  v.bar(-395.,-47.,101.,0.,C,11.)
  v.bar(120.,48.,292.,0.,C,5.)
@dataclass(frozen=True)
class Bay:
 # Analytic pinhole projection. The sky and distant headlands use angles,
 # the lower water courses are laid on a plane 4.5 units below the eye.
 t:float
 f:float=1456.
 eye:float=4.5
 def __post_init__(self):
  t=self.t
  roll=S(t,15.346,19.139)
  reserve=S(t,20.07,21.244)
  h=603.+95.*S(t,15.768,18.638)+24.*reserve
  pitch=atan((h-540.)/self.f)
  c=cos(pitch);s=sin(pitch)
  sun=1142.+337.*roll-59.*reserve
  u0=atan((sun-960.)*c/self.f)
  d=u0-atan(429./self.f)
  rise=keys(t,((14.51,-.913,.0),(15.259,-.677,.398),(16.249,-.301,.43),(17.483,.269,.511),
    (18.814,1.017,.527),(19.913,1.364,.0),(20.276,1.364,.0),(21.254,1.086,.0)))
  rad=218.+9.*roll+64.*reserve
  alt=lerp(h-rise*rad,399.,reserve)
  for k,r in (('h',h),('sx',sun),('sy',alt),('r',rad),('s',s),('c',c),('d',d),('a',u0),('q',roll),('hor',h),('sweep',reserve),('u',t-16.),('pitch',pitch)):
   object.__setattr__(self,k,r)
 def point(self,x,z,y=.0):
  z0=z*cos(self.d)-x*sin(self.d)
  x0=x*cos(self.d)+z*sin(self.d)
  h=self.eye+y
  d=self.f/(self.c*z0-self.s*h)
  return complex(960.+x0*d,540.+(self.c*h+self.s*z0)*d)
 def flare(self,drop):
  return self.sx+(self.sx-960.)*self.c*self.s*drop/self.f
 def shore(self,x,k=1.):
  return 960.+tan(atan((x-960.)/self.f)+self.d*k)*self.f/self.c

def air(v,q):
 # Keep the four primary inks of the film. Warmth collects just above
 # the water and behind the disc. The sky beyond remains quiet for type.
 f=S(q.t,14.962,17.51)
 d=S(q.t,19.682,22.412)
 colors=[mix(a,b,f)for a,b in zip(
   [0xff477ace,0xff91b9e9,0xffffdcca,0xffffad84,0xffff8966],
   [0xff6da7ec,L,0xfff3f1e3,0xffffe3ae,0xffffc988])]
 colors=[mix(c,w,d) for c,w in zip(colors,[0xff89b6eb,L,0xffe4eef1,0xffffefcc,0xffffdbac])]
 linear(v,-1324.,-137.,4520.,q.h+153.,colors,[.0,.398,.726,.907,1.])
 p=sk.Paint(pm(WH))
 p.setShader(sk.GradientShader.MakeRadial((q.sx,q.sy),q.r*2.64,[0x87ffcf73,0x5bffe394,0x1cfff1bb,0x00fff3d4],[0.,.39,.71,1.]))
 v.c.drawRect(sk.Rect.MakeXYWH(-1024.,-12.,4085.,q.h+92.),p)
 for k,a in ((1.234,.069),(1.115,.116),(1.058,.197)):
  v.dot(q.sx,q.sy,k*q.r,C,a*(1.-S(q.t,22.532,23.538)))
def shoals(v,q):
 y=q.h
 with v.at(q.shore(620.),y,1.,.0,.774):
  v.curve([(-1666.,38.),(-1666.,-141.),(-663.,-148.),(-548.,-177.,-487.,-96.,-382.,-94.),
     (-274.,-97.,-232.,-49.,-172.,-57.),(-76.,-69.,-9.,-117.,104.,-69.),
     (141.,-53.,196.,-49.,268.,-23.),(315.,-19.,345.,.0,451.,6.),
     (435.,49.),()],0xffafc8dd)
  v.curve([(-1571.,46.),(-1542.,-77.),(-902.,-133.),(-722.,-101.,-606.,-36.,-421.,-75.),
   (-312.,-94.,-241.,-16.,-158.,-28.),(-74.,-41.,-53.,-33.,-23.,-46.),
   (34.,-76.,122.,-13.,166.,-17.),(244.,-19.,263.,-4.,316.,1.),(317.,51.),()],0xff86addb)
  v.curve([(-1900.,4.),(-1900.,-109.),(-562.,-91.),
    (-461.,-67.,-419.,-30.,-301.,-38.),(-211.,-47.,-196.,-31.,-112.,-21.),
    (-55.,-23.,-33.,-13.,-17.,-14.),(91.,-15.,130.,-4.,198.,6.),(203.,51.),()],0xff638dd5)
 with v.at(q.shore(1693.),y,1.,0.,.916):
  v.curve([(-44.,8.),(52.,-7.,57.,-31.,137.,-32.),(220.,-31.,286.,-93.,339.,-87.),
    (411.,-76.,452.,-158.,624.,-133.),(1204.,-130.),(1208.,44.),()],0xff9cbedc)
  v.curve([(63.,7.),(142.,-12.,147.,-14.,201.,-23.),(282.,-26.,313.,-49.,386.,-40.),
    (494.,-44.,528.,-98.,717.,-77.),(967.,-66.),(976.,42.),()],0xff719bd9)
def cirrus(v,q):
 # Do not let the horizon line and the underside of the cloud meet.
 x=q.shore(315.,.669)+19.*q.u-167.*S(q.t,16.431,20.826)
 y=q.h
 lift(v,x,y-232.+9.*sin(q.u*.69),1.074,.984)
 x=q.shore(2092.,.67)+7.*q.u
 lift(v,x,y-155.+6.*cos(q.u*.659),.764,.736)
 with v.at(q.shore(126.,.391)+q.u*12.,y-357.,1.):
  v.curve([(-502.,.0),(-403.,-19.,-273.,3.,-191.,-11.),
    (-91.,-23.,-73.,-4.,29.,-4.),(77.,-3.,140.,-7.,267.,-1.),
    (39.,8.,-77.,11.,-195.,5.),(-307.,1.,-342.,13.,-502.,.0),()],C,a=.73)
  v.bar(358.,-3.,94.,.0,C,5.,.8)
  v.bar(183.,29.,165.,.0,C,4.,.8)
 with v.at(q.shore(1736.,.584)+q.u*4.,y-117.):
  v.curve([(-120.,-2.),(-21.,-17.,23.,-6.,84.,-12.),
   (149.,-17.,239.,-12.,292.,-16.),(431.,-25.,569.,-54.,663.,-21.),
   (537.,-14.,170.,-7.,121.,-4.),(-17.,2.,-39.,2.,-120.,-2.),()],C,.0,.87)
  v.bar(171.,12.,184.,.0,C,4.,.73)
def flight(v,q):
 u=q.u
 p=S(q.t,15.835,18.663)
 for j,(x,y,w,delta,r)in enumerate(((0.,.0,121.,.2,1.393),(-142.,37.,76.,.62,1.674),(-209.,-51.,79.,.576,1.71),(-347.,16.,53.,-.313,1.919),(-76.,-78.,44.,.247,1.596))):
  t=u+delta
  s=r*t
  a=1.-.861*S(s,.39,.947)*(1.-S(s,2.14,3.124))
  a*=.3+.7*S(sin(2.878*t-1.14*j+.38),-.69,.44)
  rx=735.+196.*u+17.*sin(.961*t)+x*(1.+.057*u)
  ry=218.+y*(1.-.466*p)-111.*p-44.*S(q.t,18.31,20.75)+8.*sin(1.08*t+.314*j)+5.*cos(.453*t)
  bank=-6.5*sin(1.81*t)
  wings.soar(v,rx,ry,w*(1.-.317*p),s,a,N,bank,w>=66.)
def scenery(v,q,sun=None):
 v.all(L)
 air(v,q)
 if sun is None:v.dot(q.sx,q.sy,q.r,R)
 else:sun(v,q)
 cirrus(v,q)
 shoals(v,q)
 sea(v,q,chosen)
 flight(v,q)
