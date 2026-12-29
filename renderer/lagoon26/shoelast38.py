"""On the far side of the apron, the wet trim and the two swinging shoes.
All colour is applied to the original 3-D vertices before ink and visibility.
Retain the existing draw calls, mesh, depth and each glove-white silhouette.
"""
from paper import *
from dataclasses import dataclass,replace
from celstage import rgb
import wharf,mooring38
@dataclass(frozen=True)
class Glaze:
 deep:float=.734
 ambient:float=.61
 moon:float=.735
 star:float=.819
 returnlight:float=.613
 def set(self,**changes):return replace(self,**changes)
finish=Glaze()
def S0(x):
 a=np.clip(x,.0,1.)
 return a*a*(3.-2.*a)
def normalize(v):
 return v/np.sqrt(np.maximum(1e-9,(v*v).sum(-1,keepdims=True)))
def normals(v):
 # Mesh seam is at the side of the ankle; take the tangent across it
 # rather than across a shrinking heel or the rim of the sock.
 d=np.roll(v,-1,axis=1)-np.roll(v,1,axis=1)
 t=v[:,1]-v[:,-2]
 d[:,0]=t;d[:,-1]=t
 g=np.gradient(v,axis=0)
 z=np.cross(g,d)
 r=v-np.mean(v[:,:-1],axis=1,keepdims=True)
 if (r*z).sum()<0:z=-z
 return normalize(z)
def mixpen(dst,col,q):
 t=np.asarray(q)[...,None]
 return dst*(1.-t)+rgb(col)*t
class Reflected(wharf.World):
 def __init__(self,u,grade):
  super().__init__(None)
  self.tick=(u+163.01)*60.
  self.row,self.bands=mooring38.sample(u+163.01)
  self.light=S(self.tick,9768.,9788.)*(1.-S(self.tick,9959.,9970.))
  self.spark=S(self.tick,9867.,9903.)*(1.-S(self.tick,9934.,9945.))
  self.glaze=grade
 def fabric(self,vertices,col,group=0,pen=3.,uv=None,style=0):
  size=vertices.shape[:2]
  upper=size[0]>17 and size[1]>34 and pen>=2.754
  if self.light<1.e-5 or not upper:
   return super().fabric(vertices,col,group,pen,uv,style)
  p=vertices.astype('f')
  x,y,z=p[...,0],p[...,1],p[...,2]
  n=normals(p)
  camera=self.row[1:4]
  moon=self.row[4:7]
  star=self.row[7:10]
  view=normalize(camera-p)
  half=normalize(moon+view)
  glint=normalize(star+view)
  edge=1.-S0((n*view).sum(-1))
  light=S0((n@moon+.22)*1.39)
  bright=S0((n@star+.18)*1.22)
  ret=np.interp(y, np.linspace(1106.,1702.,89),self.bands[2])
  sea=S0((n[...,1]*.62+.25-.51*n[...,0]))
  g=self.glaze
  dye=np.broadcast_to(rgb(col),(*size,3)).astype('f')
  if col in (wharf.BONE,wharf.MILK):
   # Occlusion is strongest just below the front stringer. Its
   # projection rather than a simple Y limit decides where that is.
   under=(y-camera[1])/(1.-z/camera[2])+camera[1]
   lip=camera[1]+(1054.-camera[1])/(1.-84./camera[2])
   shadow=1.-S0((under-lip+16.)/117.)
   dye=mixpen(dye,0xff5871a2,.353*shadow*g.deep)
   shade=S0((n[...,0]+.175)*1.63)
   dye=mixpen(dye,0xff89a8dd,(.209*shade+.069)*g.ambient)
   dye=mixpen(dye,0xffdaefff,.568*g.moon*light)
   dye=mixpen(dye,0xff8acbff,.231*g.returnlight*ret*sea)
   dye=mixpen(dye,0xffffd8a4,.433*g.star*self.spark*bright)
  else:
   sheen=S0(((half*n).sum(-1)-.67)/.243)
   flash=S0(((glint*n).sum(-1)-.753)/.173)
   stain=.211*light+.314*sheen+.102*edge
   dye=mixpen(dye,0xff6895e6,stain*g.moon)
   dye=mixpen(dye,0xff82b1fc,(.126*sea+.281*ret*sea)*g.returnlight)
   dye=mixpen(dye,0xffffc38b,(.17*bright+.357*flash)*self.spark*g.star)
  value=rgb(col)+(dye-rgb(col))*self.light
  super().fabric(vertices,value,group,pen,uv,style)
def install():
 if getattr(wharf.model,'tinted',False):return
 old=wharf.model
 def make(scene,t):
  if scene!='dusk' or t<-.233 or t>3.209 or not finish:return old(scene,t)
  w=Reflected(t,finish)
  for sign in (-1,1):wharf.shin(w,wharf.knee(scene,t,sign),4+2*sign)
  return w
 make.tinted=True
 wharf.model=make
