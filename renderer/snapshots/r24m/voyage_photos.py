"""Eight memory cels and a perspective instant-print rig."""
from graphics import *
from voyage_whale import rotation

# The image in an exposed print holds still, including hair and eyelashes.
def locked_cel(v,name,x,y,h,ay=.5):
 img=imagefile(name)
 w=img.width()*h/img.height()
 v.c.drawImageRect(img,rect4(x-w/2,y-h*ay,w,h),sampler('best'))
 if name=='jump':
  from acting_cat import coat
  with v.at(x-w/2,y-h*ay,h/img.height()):coat(v.c)

def moonphoto(v,u=1.781):
 import wharf
 from wavelet import crossing
 from voyage import DEEP
 k=Paper(v.c,163.01+u,v.k)
 k.all(D)
 center=(-102,-117)
 for x,y in ((-169,-116),(170,-147),(105,-201),(-47,-227),(-195,-226)):k.star(x,y,6.2,C)
 k.dot(*center,80,C)
 k.arc(*center,86,82,221,L,1.2)
 k.arc(*center,90,-43,94,L,1.2)
 k.box(-218,7,437,189,DEEP)
 k.line(-216,7,54,7,J,2.)
 for i,(x,y,w) in enumerate(((-93,20,42),(-125,27,38),(-77,34,49),(-99,46,93),(-127,60,47),(-94,82,55),
        (-122,93,71),(-78,112,57),(-151,151,50),(-142,163,31),(9,133,33),(-17,119,17),(79,94,29))):
  k.bar(x,y,w,0,C if i in (3,4,7) else J,2.48+.66*sin(i*4.1),.93)
 with k.at(*center,.475):
  k.c.translate(-1044,-287)
  crossing(k,u,1044,287,168.421)
 with k.at(-960,0):
  wharf.sit(k,1046,49,349.,u,'dusk',7,705,(-201,1650))

def harbor(v):
 v.all(L)
 v.dot(75,-91,111,R)
 cloud(v,-130,-117,150,C)
 cloud(v,154,-13,132,C)
 with v.at(-260,0):sea(v,45,U,C,N,2,200,27,334)
 coast(v,-109,45,.68,N,C,R)
 boat(v,88,134,.68,C,N,R)
 for x,y,z in ((-10,-150,39),(43,-177,26),(-9,-196,21)):gull(v,x,y,z,1,N)

@lru_cache(maxsize=22)
def memory(n,width=576):
 # Cache the drawing only after integrating its lines into a footprint-
 # matched tile. Slanted and receding prints shimmer if sampled pointwise.
 # Draw at three samples per unit first, including the fixed camera frame.
 surface=sk.Surface(1440,1620);c=surface.getCanvas()
 c.clear(C);c.scale(3,3);c.translate(240,270)
 v=Paper(c,.6,3)
 v.sq(0,0,477,537,N,sw=3)
 v.clip(-216,-246,432,432)
 if n==0:harbor(v)
 elif n==1:
  v.all(U);v.dot(19,-10,168,P)
  locked_cel(v,'hug',12,-49,477)
 elif n==2:
  from petalcatch import impression
  with v.at(.0,-30.,.6):impression(v)
 elif n==3:
  # The first smile before lifting the camera, exactly as it was under
  # the title. The strap, thumbs, and lower knot all stay on model.
  from daylight import scene
  from sunhands import act
  shot=Paper(c,12.686,v.k)
  shot.all(P)
  with shot.at(-612.*.363,-30.-565.*.363,.363):
   act(shot,scene(shot.t))
 elif n==4:
  from finderpose import framegirl
  shot=Paper(c,54.535,v.k)
  shot.all(L)
  cloud(shot,-191.,-104.,157.,C)
  shot.dot(117.,-142.,79.,P)
  with shot.at(-966.*.392,-30.-571.*.392,.392):
   framegirl(shot,res(shot.t,52.314,55.034))
 elif n==5:moonphoto(v)
 elif n==6:
  v.all(J)
  cloud(v,-150,-176,186)
  cloud(v,156,-128,218)
  locked_cel(v,'iris',4,-42,464)
 else:
  v.all(N)
  v.dot(0,-32,170,C)
  v.flower(0,-32,145,R,C,24)
 plate=surface.makeImageSnapshot()
 if width>=1440:return plate
 return plate.withDefaultMipmaps().resize(width,width*9//8,sampler('high'))

class Print:
 """A rigid plane in camera coordinates. Projection retains the z component of
 both tangent vectors, rather than reducing the plane to an affine squash."""
 lens=1380
 def __init__(self,n,x,y,z,w=480,yaw=0,pitch=0,roll=0,a=1,origin=(960,540),footprint=1.22):
  # Centre projection measured once over the visible part of this trajectory.
  # A fixed level for each physical print avoids a texture pop during a turn.
  self.footprint=footprint
  self.n=n;self.xyz=x,y,z;self.z=z
  self.yaw=yaw;self.pitch=pitch;self.roll=roll
  self.a=a;self.origin=origin;self.rotation=M=rotation(yaw,pitch,roll)
  k=w/(480*z);f=self.lens
  u=M[:,0]*k;b=M[:,1]*k
  self.matrix=sk.Matrix.MakeAll(f*u[0],f*b[0],f*x/z,
                                f*u[1],f*b[1],f*y/z,
                                u[2],b[2],1)
 def point(self,x=0,y=0):
  u,w=self.matrix.mapXY(x,y)
  return self.origin[0]+u,self.origin[1]+w
 @contextlib.contextmanager
 def plane(self,v):
  with v.at(*self.origin):
   v.c.concat(self.matrix)
   yield v
 def draw(self,v):
  if self.a<=0:return
  with self.plane(v):
   pixel_width=max(144,min(1440,round(90*self.footprint*v.k)*8))
   img=memory(self.n,pixel_width)
   v.c.drawImageRect(img,xywh(0,0,480,540),sampler('linear'),pm(C,self.a))
