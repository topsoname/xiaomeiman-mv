"""Thread, neck and head on the inhale. There are separate depth surfaces
for the head, moving yoke and two long pieces of cloth on the bow.
"""
from paper import *
from stagebody import vec,local,project,smooth,lerp3,Rxyz,Bone,Material
from indicate import xy,turn
from acting_curves import Curve as K
import hemline as hem
import softair as sa
B,SK,HAIR=hem.B,hem.PALE,0xff162546
V_NECK=594.+787.j
FLOWER=372.36+289.96j
MOUTH=608.+637.j
LONG=1./480.

@lru_cache(1)
def hairtrack():
 # Half-stiff curl, two flyaways and the long side locks. Translation
 # and rotation of the support are integrated before the next exposure.
 t=201.714+np.arange(2129)*LONG
 omega=np.array([24.44,19.88,14.87,12.24])
 loss=np.array([.596,.58,.512,.495])
 q=np.zeros(4)
 v=q.copy()
 last=0.
 rows=[]
 for u in t:
  f=u-202.37
  roll=sa.BANK(u)-.16*sa.YAW(u)
  gust=sin(tau*.563*f-.91)+.48*cos(tau*.849*f+.64)
  wind=gust+2.26*event(u,205.177,.673)-1.17*event(u,203.23,.729)
  goal=roll-.79*wind
  speed=(goal-last)*480.
  if not rows:
   q[:]=goal
  v+=(omega*omega*(goal-q)-2.*loss*omega*v)*LONG
  q+=v*LONG
  rows.append(q.copy()-roll)
  last=goal
 return t,np.asarray(rows)
def flight(t):
 a,x=hairtrack()
 k=(t-a[0])*480.
 i=max(0,min(len(x)-2,int(k)))
 return lerp(x[i],x[i+1],sat(k-i))
def veil(p,t):
 # The fringe nearest a closed eye does not cross its lash.
 w=.48+.7*sa.HEART(t)
 for x,y,c,h in [(608.,599.,SK,23.),(610.,639.,SK,21.)]:
  p.oval(x,y,96. if y>620. else 26.,h*2.36,c)
 with p.at(605.3,592.,1.,-5.3):
  p.curve([(1.17,-6.2),(-2.12,-.84,-2.54,3.38,2.1,4.7),
     (3.87,5.45,2.57,1.62,1.17,-6.2)],B)
 from acting_ink import gentle
 gentle(p.c,'still',t)
def visage(v,t):
 # The shadow follows her jaw. Keep a tapered ink edge between face
 # and nape, even when she leans forward to receive the kitten.
 v.curve([(519.,686.),(563.,696.,633.,689.,680.,682.),
    (652.,713.,628.,743.,606.,745.),
    (586.,746.,547.,710.,519.,686.)],0xfff7d8bd)
 with v.at():
  v.clipshape(shape((0.,0.),(1254.,0.),(1254.,761.),(751.,725.),(697.,707.),
   (683.,686.),(677.,687.),(658.,703.,635.,719.,618.,726.),
   (608.,730.,602.,729.,592.,726.),
   (568.,718.,542.,701.,517.,688.),(514.,711.),(485.,726.),
   (366.,722.),(0.,770.),()))
  v.c.drawImage(imagefile('still'),0.,0.,sampler('linear'))
  veil(v,t)
 v.curve([(510.,679.),(540.,697.,575.,714.,596.,720.),
    (605.,723.,611.,723.,619.,719.),(643.,707.,668.,690.,688.,674.),
    (670.,691.,641.,714.,621.,724.),(611.,729.,605.,729.,595.,726.),
    (568.,717.,533.,697.,510.,679.)],B)
class Skin:
 def __init__(self,x,y):
  self.x,self.y=x,y
  # The forehead and the tips of the hair are NOT in the same plane.
  # Account for cheek fullness independently of the chin and the neck.
  self.rho=(((x-592.)/259.)**2+((y-412.)/366.)**2)
  self.round=np.maximum(.0,1.-self.rho)
  self.side=smooth(x,806.,1157.)+smooth(x,343.,101.)
  self.top=smooth(y,258.,19.)
  self.fringe=smooth(y,272.,455.)*smooth(y,551.,454.)*smooth(x,393.,519.)*smooth(x,779.,681.)
  self.ends=smooth(abs(x-601.),67.,240.)*smooth(y,467.,668.)*smooth(y,750.,712.)
  self.brow=smooth(y,446.,390.)*smooth(y,320.,390.)*smooth(x,354.,425.)*smooth(x,793.,729.)
  side=self.side*(1.-smooth(y,589.,738.))
  clip=smooth(np.hypot(x-FLOWER.real,y-FLOWER.imag),85.,143.)
  self.free=side*clip
  self.wisp=clip*self.ends
  self.lash=smooth(y,445.,490.)*smooth(y,562.,518.)*smooth(x,364.,441.)*smooth(x,839.,751.)
  self.cheek=smooth(y,459.,543.)*smooth(y,704.,557.)*smooth(abs(x-597.),55.,124.)*smooth(abs(x-597.),278.,181.)
  self.z=1.+145.*self.round**.8+62.*np.exp(-.5*(((x-609.)/55.)**2+((y-575.)/132.)**2))
  self.z+=-121.*self.free-42.*self.top+30.*self.fringe+8.*self.wisp
  self.neck=1.-smooth(y,683.+25.*smooth(abs(x-605.),84.,0.),828.)
  self.neck=np.maximum(self.neck,self.ends*smooth(y,735.,698.))
 def head(self,g):
  t=g.t
  x,y=self.x,self.y
  p=local(x,y,self.z)
  bang,curl,long,wind=flight(t)
  air=6.47*(t-202.1)-x*.0092+y*.0079
  l=self.free
  d=self.wisp
  u=self.fringe
  r=sa.HEART(t)
  k=sa.pressure(t)
  p[...,0]+=l*(11.*np.sin(air)+2.73*wind)+d*(5.7*curl+1.96*np.sin(air*.69))
  p[...,1]+=l*(3.66*np.cos(air*.927)+6.26*long)+d*(4.2*long+1.12*curl)
  p[...,2]+=l*(17.*np.sin(air*.923)+4.2*wind)+d*(7.3*curl)
  p[...,0]+=u*bang*1.48+self.top*(1.52*curl+3.73*np.sin(air))
  p[...,1]+=self.top*(2.39*curl-2.72*np.cos(air))
  p[...,1]-=(1.19*k+4.84*r+1.42*g.yielding)*self.cheek
  p[...,1]-=(1.84*k+1.53*g.yielding)*self.lash
  p[...,1]+=self.brow*(1.262-6.26*r+6.74*k)
  return g.head(p)
 def surface(self,g):
  x,y=self.x,self.y
  front=smooth(y,723.,922.)
  r=smooth(abs(x-600.),65.,343.)
  arm=smooth(abs(x-600.),171.,397.)*smooth(y,837.,1192.)
  z=-14.+front*(83.*(1.-r)-43.*r)+arm*108.
  z+=21.*front*g.chest
  q=g.torso(x,y,z)
  q[...,0]+=.024*(x-605.)*g.chest*front
  q[...,1]+=(2.58*g.arms-8.43*g.shoulders)*arm
  q[...,2]+=arm*16.*g.arms
  p=lerp3(q,self.head(g),self.neck)
  if g.t>204.935:
   # Pin the piping on the collar to the shoulder. The cuff follows
   # the rotation of the humerus as the back hand scoops the kitten up.
   from handfold import clasp
   h=clasp(g.t)[0]
   rest=local(x,y,-32.+21.*smooth(y,870.,1210.))
   disp=h.upper(rest)-g.shoulder(-1)(rest)
   skirt=smooth(y,794.,1015.)*smooth(x,542.,281.)
   p=p+disp*np.asarray(skirt)[...,None]*S(g.t,204.935,205.049)
   tuck=smooth(x,196.,91.)*smooth(y,1011.,1211.)
   p[...,0]+=32.9*tuck*S(g.t,205.108,205.308)
  return p

def pin(t):
 return sa.point(feature(FLOWER).head(sa.pose(t)))
@lru_cache(24)
def feature(z):return Skin(z.real,z.imag)
def point(t,z):
 return sa.point(feature(z).surface(sa.pose(t)))
@lru_cache(1)
def shirt():
 s=sk.Surface(1254,1320)
 v=Paper(s.getCanvas())
 s.getCanvas().clear(sk.ColorTRANSPARENT)
 hem.top(v)
 return s.makeImageSnapshot().makeRasterImage()
def matte(t):
 s=sk.Surface(1254,1320)
 c=s.getCanvas()
 c.clear(sk.ColorTRANSPARENT)
 c.drawImage(shirt(),0.,0.)
 visage(Paper(c,t,1.),t)
 return s.makeImageSnapshot().makeRasterImage()
class Body(Material,Skin):
 def __init__(self,step=8.):
  Material.__init__(self,matte(202.92),(0,0,1254,1320),step)
  Skin.__init__(self,self.x,self.y)
 def act(self,v,g):
  self.draw(v.c,self.surface(g),matte(g.t),pm(C),sampler('linear'))
@lru_cache(3)
def body(step=8.):return Body(step)

def front(v,t,level=0):
 g=sa.pose(t)
 body(8.051).act(v,g)
 if level==0:
  import seaedge
  seaedge.draw(v,g)

def actor(v,t):
 import claspink,stir
 if t>=stir.RISE:return stir.perform(v,stir.Cue(t))
 front(v,t)
 claspink.paint(v,t)
