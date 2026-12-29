"""The red loop and the enamel pin share a circular row of stitches.
Tension starts at the knot and a narrow turn of satin moves round the hem.
No individual thread end is chased by a second new object on top."""
from dataclasses import dataclass
from math import sin,exp,radians,cos,asin
from functools import wraps
from paper import S,lerp,res,R,C,mix,sk,pm
from indicate import xy,turn
import haberdashery as h
PITCH=360./69.
@dataclass(frozen=True)
class Roll:
 start:float
 arrival:float
 depth:float
 bend:float
 width:float
 arch:float
 hot:float
 rim:float
 band:float
 pace:float=.21
 tint:float=.0
 size:float=223.
 shine:float=.0
BOBBIN=Roll(7311.56,7367.96,18.98,57.3,1.207,4.39,.787,.526,.41,.324,.519,251.,.693)
def state(f,p):
 begin,end=p.start,p.arrival
 front=138.46
 trail=-53.5
 c=res(f,begin,end)
 a=c+p.pace*(S(c)-c)
 phi=lerp(front,trail,a)
 amp=S(f,begin,begin+11.15)*S(f,end+8.73,end-3.15)
 return phi,amp
def stitch(theta,width,r,lift,dx=0.,dy=0.):
 # The pinholes stay sewn to the fabric. The middle of the thread
 # turns away in the light, describing the crease in the outer loop.
 a=r*sin(radians(.5*width))
 u=turn(theta)
 z=h.HOOP+u*r
 q=r*(cos(radians(width*.5))-1.)
 h1=u*((lift*4./3.+q))
 v=1j*u*a
 o=u*q
 c=z+complex(dx,dy)
 return (c+o-v,c+h1-v/3.,c+h1+v/3.,c+o+v)
def pos(a,t):
 k=1.-t
 return k**3*a[0]+3.*k*k*t*a[1]+3.*k*t*t*a[2]+t**3*a[3]
def vel(a,t):
 k=1.-t
 return 3.*(k*k*(a[1]-a[0])+2.*k*t*(a[2]-a[1])+t*t*(a[3]-a[2]))
def region(v,points,t0,t1,c,w,a=.0):
 z0=pos(points,t0);z1=pos(points,t1)
 q0=z0+vel(points,t0)*(t1-t0)/3.
 q1=z1-vel(points,t1)*(t1-t0)/3.
 v.curve([xy(z0),(*xy(q0),*xy(q1),*xy(z1))],c,w,a)
def rotate(q,w,p):
 # Identical thread arch rolls about its own chord. The true 3-D
 # length of the loop stays fixed as the highlight runs along it.
 z=exp(-.5*(q/.92)**2)
 u=exp(-.5*((q-1.50)/.72)**2)
 k=exp(-.5*((q-2.81)/.56)**2)
 roll=radians(p.bend)*w*(z-.474*u+.157*k)
 angle=asin(450.*(1.-cos(radians(1.28)))/p.arch)+roll
 return p.arch*sin(angle),p.arch*cos(angle),z*w,u*w
def sew(v,d,power,p):
 x,y=xy(h.HOOP)
 k=p.depth
 for j in range(69):
  theta=j*PITCH
  a=(theta+1.28-d+180.)%360.-180.
  q=a/k
  if q>5.1 or q<-4.6:
   v.arc(x,y,450.,theta,2.56,R,4.43)
   continue
  lift,height,hot,back=rotate(q,power,p)
  w=4.43+p.width*(hot-.21*back)
  r=450.
  length=2.56
  base=mix(R,0xffc3312b,.49*back)
  col=mix(base,0xffff8d39,hot*p.hot)
  P=stitch(theta+1.28,length,r,lift)
  if hot>.001:
   b=stitch(theta+1.28,length,r,lift*.51,.357*height,.69*height)
   region(v,b,.06,.94,0xffb84623,w+1.13,hot*.263)
  region(v,P,.0,1.,col,w,1.)
  if hot>.001:
   a0=.427+min(.241,max(-.173,q*.1))
   region(v,P,a0-.24,a0+.24,0xffffd384,w*.41,p.hot*hot)
   region(v,P,a0-.167,a0+.135,0xfffff0b3,w*.19,hot)
def light(v,theta,amp,p):
 x,y=xy(h.HOOP)
 r=h.RADIUS
 if p.rim>.0:
  z=h.HOOP+turn(theta)*(r+5.6)
  q=sk.Paint(pm(C,1.,6.5))
  q.setShader(sk.GradientShader.MakeRadial(xy(z),p.depth*16.,
     [0xffffc173,0xfff6a44d,0x8fe27433,0x14e57434,0x00eb8c44],
     [.0,.16,.507,.811,1.]))
  q.setAlphaf(p.rim*amp)
  v.c.drawCircle(x,y,r+4.1,q)
  q.setShader(sk.GradientShader.MakeRadial(xy(z),p.depth*6.,
     [0xffffdac0,0xefffc161,0x00f89b36],[.0,.317,1.]))
  q.setStrokeWidth(2.21)
  v.c.drawCircle(x,y,r+2.4,q)
 if p.band>.0:
  z=turn(theta)
  with v.at(x,y):
   v.disc(.0,.0,r)
   q=sk.Paint(pm(C))
   q.setShader(sk.GradientShader.MakeRadial(xy(z*448.),p.depth*15.,
        [0xfffff3dd,0xa5ffe9b2,0x10ffde91,0x00ffde91],[.0,.314,.846,1.]))
   q.setAlphaf(amp*p.band)
   v.c.drawPaint(q)
class Lacquer:
 def __init__(self,v,centre,d,amp):
  self.v=v;self.k=d;self.z=centre;self.w=amp
 def __getattr__(self,k):
  return getattr(self.v,k)
 def path(self,path,c,sw=0.,a=1.):
  v=self.v
  v.path(path,c,sw,a)
  if sw or c!=R:return
  k=self.k
  dims=k.size/(h.SIZE*.744)
  color=[0xffffe694,0xffffae53,0xcaffa454,0x00ff8032]
  p=sk.Paint(pm(C))
  p.setShader(sk.GradientShader.MakeRadial(xy(self.z),dims,color,[.0,.274,.503,1.]))
  p.setAlphaf(self.w*k.tint)
  with v.at():
   v.clipshape(path)
   v.c.drawPaint(p)
   # Specular roll on the side of the silk which actually sees the light.
   center=complex(139.,21.)
   vec=(self.z-center)/max(abs(self.z-center),1.)
   shade=sk.Path(path)
   shade.offset(*xy(-vec*8.08))
   lit=sk.Op(path,shade,sk.PathOp.kDifference_PathOp)
   p.setAlphaf(self.w*k.shine)
   q=[0xfffff8c8,0xffffd471,0xdcffbe62,0x00ff8725]
   p.setShader(sk.GradientShader.MakeRadial(xy(self.z),dims,q,[.0,.367,.598,1.]))
   v.c.drawPath(lit,p)
def tailcall(old):
 @wraps(old)
 def copper(v,c):
  d=BOBBIN
  if not 7319.<v.t*60.<7369.21:return old(v,c)
  theta,amp=state(v.t*60.,d)
  u=v.t-h.ZERO
  face=complex(h.X(u),h.Y(u))
  z=h.HOOP+449.6*turn(theta)
  loc=((z-face)/h.SIZE-c.root)*turn(-c.angle)
  lamp=complex(loc.real/c.length,loc.imag/c.width)
  if abs(lamp-complex(142.,11.))>d.size/.71+207.:
   return old(v,c)
  return old(Lacquer(v,lamp,d,amp),c)
 return copper
class Rim:
 # Run the existing roundel first. Its original 69 dashes are the
 # only lines that need re-inking. Keep the fill and reflections intact.
 def __init__(self,v,theta,amp,p):
  self.v=v;self.args=(theta,amp,p);self.done=False
 def __getattr__(self,k):
  return getattr(self.v,k)
 def arc(self,x,y,r,b,span,tone,w,a=1.):
  if r!=h.RADIUS+24. or span!=2.56 or tone!=R:
   return self.v.arc(x,y,r,b,span,tone,w,a)
  if not self.done:
   light(self.v,*self.args)
   sew(self.v,*self.args)
   self.done=True
def install():
 old=h.hoop
 if getattr(old,'_spindle374',False):return
 @wraps(old)
 def embroidery(v,u):
  p=BOBBIN
  f=v.t*60.
  if not p.start<f<p.arrival+8.73:return old(v,u)
  theta,amp=state(f,p)
  if amp<1.e-5:return old(v,u)
  return old(Rim(v,theta,amp,p),u)
 embroidery._spindle374=True
 h.hoop=embroidery
 h.tails=tailcall(h.tails)
