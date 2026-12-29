"""Two cut-out windows share an optical centre. The left card turns over.
All coordinates world and screen Y-down, positive Z away from the lens.
"""
from paper import *
from voyage_whale import rotation
from indicate import keys,xy
import afterglint as image
from dataclasses import dataclass
EYE=960.+540.j
F=2260.
SIZE=269.
SCALE=SIZE/469.
START=190.752
NORTH=191.606
SHOOT=191.018
@dataclass
class Window:
 x:float
 y:float
 size:float
 yaw:float
 tilt:float
 roll:float
 ink:float
 def __post_init__(self):
  R=self.R=rotation(self.yaw,self.tilt,self.roll)
  self.O=np.array([self.x-EYE.real,self.y-EYE.imag,F])/max(.0001,self.size)
  self.inside=np.dot(R[:,2],self.O)<0.
  self.faces=R.copy()
  if self.inside:self.faces[:,::2]*=-1.
  self.normal=self.faces[:,2]
  self.oblique=abs(np.dot(R[:,2],self.O))/np.linalg.norm(self.O)
 def to_screen(self,x,y,z=0.):
  x,y,z=self.O+self.faces@np.array([x,y,z])
  return EYE+F*complex(x,y)/z
 def corners(self,z=0.):
  return [self.to_screen(x,y,z)for x,y in ((-321.,-318.),(321.,-318.),(321.,353.),(-321.,353.))]
 def film(self,depth=0.):
  r=self.faces
  a=self.O+depth*r[:,2]
  return sk.Matrix.MakeAll(F*r[0,0]/a[2],F*r[0,1]/a[2],F*a[0]/a[2],
                           F*r[1,0]/a[2],F*r[1,1]/a[2],F*a[1]/a[2],
                           r[2,0]/a[2],r[2,1]/a[2],1.)
 @contextlib.contextmanager
 def plane(self,v,z=0.):
  with v.at(*xy(EYE)):
   v.c.concat(self.film(z))
   yield
 def rim(self,v,depth):
  return [self.to_screen(SIZE*cos(a),SIZE*sin(a),depth) for a in np.linspace(0,tau,121)]
 @contextlib.contextmanager
 def portal(self,v):
  with v.at():
   old=v.c.getTotalMatrix()
   v.c.translate(*xy(EYE))
   v.c.concat(self.film(-2.92))
   v.disc(0.,0.,SIZE)
   v.c.setMatrix(old)
   yield
 @contextlib.contextmanager
 def layer(self,v,depth,open):
  # The scene opens out of the printed plane in three parallel cut-outs.
  # They face the camera when the shutter is open. Follow the actual
  # centre ray to each depth to prevent an affine shear of the scenery.
  r=(1.-open)*self.faces+open*np.eye(3)
  a=self.O+(depth*open)*self.normal
  m=sk.Matrix.MakeAll(F*r[0,0]/a[2],F*r[0,1]/a[2],F*a[0]/a[2],
                      F*r[1,0]/a[2],F*r[1,1]/a[2],F*a[1]/a[2],
                      r[2,0]/a[2],r[2,1]/a[2],1.)
  with v.at(*xy(EYE)):
   v.c.concat(m)
   yield
 def edges(self,v):
  if self.ink<=0.:return
  # Centre of the card is the hinge. Same bevel on both faces.
  a,b=self.corners(2.92),self.corners(-2.92)
  for j in range(4):
   p=list(map(xy,(a[j-1],a[j],b[j],b[j-1])))
   v.poly(p,N,0,self.ink,True)
   v.poly(p,N,2.37,self.ink,True)
 def frame(self,v,t,j,stamp=True):
  if self.ink<.001:return
  self.edges(v)
  if self.oblique<.001:return
  with self.plane(v,-2.92*self.ink):
   v.sq(0.,17.5,642.,671.,C,0,self.ink)
   v.sq(0.,17.5,642.,671.,N,0,self.ink,4.8)
   if stamp:v.flower(0.,311.,20.*self.ink,R,C,31.*(t-191.)+35*j)

def left(t):
 u=S(t,START,191.341)
 scale=1./SCALE+(1.-1./SCALE)*S(t,START,191.234)-.066*event(t,191.001,.337)
 x=637.-170.*u
 y=536.+111.*u
 yaw=keys(t,((191.008,0.,0.),(191.093,17.,427.),(191.251,123.,764.),
             (191.359,178.,163.),(191.447,184.,0.),(191.731,176.,0.),(194.423,178.,0.)))
 roll=keys(t,((START,0.,0.),(191.425,-6.,0.),(192.25,-4.,3.3),(192.587,-3.05,1.1),(194.416,-1.32,0.)))
 h=S(t,190.931,191.089)
 return Window(x,y,scale,yaw,0.,roll,h)
def right(t):
 g=keys(t,((NORTH,0.,0.),(191.804,.265,2.67),(192.092,.942,1.21),
             (192.264,1.016,0.),(192.586,.995,0.),(193.09,1.,0.)))
 yaw=keys(t,((NORTH,-47.,0.),(192.126,-4.,79.),(192.317,6.,0.),(192.806,3.,0.),(194.416,1.25,0.)))
 a=keys(t,((NORTH,16.,0.),(192.219,4.,-10.),(192.705,3.,-1.1),(194.416,1.33,0.)))
 return Window(1453.,758.-111.*g,g,yaw,6.7*(1.-g),a,S(t,NORTH,191.72))
def face(v,t):
 h=S(t,START,191.025)
 q=S(t,190.781,191.032)
 r=SIZE+(544.-SIZE)*(1.-q)
 if t<191.076:
  u=res(t,image.AT,191.076)
  v.dot(12.*SCALE*(1.-ease(u)),0.,SCALE*(461.+8.*u),L)
 else:v.dot(0.,0.,SIZE,L)
 with v.at():
  v.disc(0.,0.,r)
  with v.at(25.*h,5.*h,SCALE):
   with v.at(-637.,-536.):
    timed=min(SHOOT,t)
    image.girl(Paper(v.c,timed,v.k),timed,1)
@lru_cache(1)
def negative():
 s=sk.Surface(2304,2304)
 c=s.getCanvas()
 c.clear(C);c.translate(1152.,1152.)
 a=1152./SIZE
 c.scale(a,a)
 face(Paper(c,191.036,a),191.036)
 return s.makeImageSnapshot().withDefaultMipmaps()
def portrait(v,t,ob):
 if ob.oblique<.0005:return
 with ob.plane(v,-2.92*ob.ink):
  # No change in pose or focus between painted ink and reduced print.
  q=S(t,191.034,191.11)
  if q<1.:face(v,t)
  if q>0.:
   v.disc(0.,0.,SIZE)
   v.c.drawImageRect(negative(),xywh(0.,0.,2.*SIZE,2.*SIZE),sampler('high'),pm(C,q))
