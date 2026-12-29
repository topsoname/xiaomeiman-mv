"""Camera and material geometry for the two independent dressing-room cels.
Bones rotate in 3D. Cloth, the scarf and both banks of hair use different
depth surfaces. Only at the last step do we project into the cel camera.
"""
from paper import *
from math import asin
from dataclasses import dataclass
from motion_eyes import animate_face
import cv2

AX,AY,FOCAL=500.,698.,3540.
def vec(x,y,z=0.):return np.array((x,y,z),float)
def smooth(x,a,b):
 w=np.clip((x-a)/(b-a),0,1)
 return w*w*(3-2*w)
def lerp3(a,b,t):
 return a+(b-a)*np.asarray(t)[...,None]
def local(x,y,z=0.):
 # Inverse of project for the feature whose drawn distance to the camera
 # is FOCAL-z. All coordinates are in unscaled original cel units.
 scale=1.-z/FOCAL
 return np.stack(np.broadcast_arrays(AX+(x-AX)*scale,AY+(y-AY)*scale,z),axis=-1)
def project(P):
 cam=FOCAL/(FOCAL-P[...,2])
 return np.stack((AX+(P[...,0]-AX)*cam,AY+(P[...,1]-AY)*cam),axis=-1)
def Rxyz(x=0.,y=0.,z=0.):
 a,b,c=radians(x),radians(y),radians(z)
 ca,sa=cos(a),sin(a)
 cb,sb=cos(b),sin(b)
 cc,sc=cos(c),sin(c)
 return np.array([[cb*cc, sa*sb*cc-ca*sc, ca*sb*cc+sa*sc],
                  [cb*sc, sa*sb*sc+ca*cc, ca*sb*sc-sa*cc],
                  [-sb,sa*cb,ca*cb]])
def align(a,b):
 u=a/np.linalg.norm(a)
 v=b/np.linalg.norm(b)
 x,y,z=np.cross(u,v)
 A=np.array(((0,-z,y),(z,0,-x),(-y,x,0)))
 return np.eye(3)+A+A@A/max(.001,1.+np.dot(u,v))
class Bone:
 def __init__(self,p,r,o):
  self.p,self.r,self.o=p,r,o
  self.q=o-r@p
 def __call__(self,V):return V@self.r.T+self.q
 def joint(self,p,rot):return Bone(p,self.r@rot,self(p))
def bend(a,b,c,p,q,pole=None):
 """Two constant-length segments. The bent elbow chooses the pole side."""
 l0=np.linalg.norm(a-b);l1=np.linalg.norm(c-b)
 v=q-p;mag=np.linalg.norm(v)
 d=min(l0+l1-.001,max(mag,abs(l0-l1)+.001))
 v/=mag
 seek=q
 q=p+v*d
 forward=(l0*l0-l1*l1+d*d)/(2*d)
 h=sqrt(max(0.,l0*l0-forward*forward))
 if pole is None:
  guess=align(c-a,v)@(b-a)
 else:guess=pole
 w=guess-np.dot(guess,v)*v
 mid=p+v*forward+w/np.linalg.norm(w)*h
 return Bone(a,align(b-a,mid-p),p),Bone(b,align(c-b,q-mid),mid),mid,q,np.linalg.norm(q-seek)
def active_grid(bounds,step,alpha=None):
 x,y,r,b=bounds
 xs=np.linspace(x,r,round((r-x)/step)+1)
 ys=np.linspace(y,b,round((b-y)/step)+1)
 w,h=len(xs),len(ys)
 assert w*h<65535
 XX,YY=np.meshgrid(xs,ys)
 screen=np.column_stack((XX.ravel(),YY.ravel()))
 index=np.arange(w*h).reshape(h,w)
 i=index[:-1,:-1].reshape(-1)
 if alpha is not None:
  test=np.ascontiguousarray(alpha[y:b,x:r])
  tag=cv2.resize(np.uint8(test>1)*255,(w-1,h-1),interpolation=cv2.INTER_AREA)
  i=i[cv2.dilate(tag,np.ones((3,3),np.uint8)).ravel()>0]
 # Alternate diagonals, keeping one index shared on a fold.
 both=np.array([i,i+1,i+w,i+1,i+w+1,i+w]).T
 other=((i%w+i//w)%2)==1
 j=i[other]
 both[other]=np.array([j,j+1,j+w+1,j,j+w+1,j+w]).T
 used,idx=np.unique(both.ravel(),return_inverse=True)
 return screen[used],idx.reshape(-1,3)
class Material:
 def __init__(self,im,bounds,step=10,prepare=None):
  self.image=im
  alpha=np.asarray(im)[...,3]
  if prepare is not None:
   alpha=alpha.copy()
   prepare(alpha,None)
  self.coord,self.faces=active_grid(bounds,step,alpha)
  if prepare is not None:prepare(None,self.coord)
  self.x,self.y=self.coord.T
  self.uv=[sk.Point(float(a),float(b)) for a,b in self.coord]
  self.idx=self.faces.ravel().tolist()
  self.refarea=self.area(self.coord)
 def area(self,points):
  a,b,c=points[self.faces.T];b-=a;c-=a
  return b[:,0]*c[:,1]-b[:,1]*c[:,0]
 def draw(self,canvas,placed,material,painting,sampling):
  xy=project(placed)
  # At transparent border fragments the hardware must sample clear alpha.
  tex=material.makeShader(sk.TileMode.kDecal,sk.TileMode.kDecal,sampling)
  p=sk.Paint(painting);p.setShader(tex)
  pts=[sk.Point(x,y) for x,y in xy.tolist()]
  mesh=sk.Vertices.MakeCopy(sk.Vertices.kTriangles_VertexMode,pts,self.uv,None,self.idx)
  canvas.drawVertices(mesh,p,sk.BlendMode.kModulate)
def matte(image,method):
 surface=sk.Surface(image.width(),image.height())
 c=surface.getCanvas();c.clear(sk.ColorTRANSPARENT)
 method(Paper(c),image)
 return surface.makeImageSnapshot().makeRasterImage()
class Expression:
 """Face animation is painted once for the exposure, including two-pass outlines."""
 def __init__(self,name,img):
  self.name=name;self.time=None;self.ref=np.asarray(img)
  self.dst=np.empty_like(self.ref)
  self.frame=None
 def __call__(self,t):
  if self.time!=t:
   np.copyto(self.dst,self.ref)
   animate_face(self.name,t,self.dst,lambda *a:False)
   self.frame=sk.Image.fromarray(self.dst,sk.ColorType.kBGRA_8888_ColorType,sk.AlphaType.kPremul_AlphaType,copy=False)
   self.time=t
  return self.frame
