"""F · Sunlight through a few separated locks at the end of GlowPath01.

Append after shore22_scene. Keep the original scalp projection, texture alpha,
inked outline, facial performance and all other passes. A sparse material term
uses the same UV triangles as the bob. No extra geometry or timed light pulse.
"""
from functools import lru_cache
import cv2
import numpy as np
import homebay as bay
import endface as face
from paper import sk,S

START,END=205.8,214.2

def soft(v,a,b):
 x=np.clip((v-a)/(b-a),.0,1.)
 return x*x*(3.-2.*x)

def aperture(g):
 q=bay.Shore(g.t,bay.Light())
 return (q.sx+1j*q.sy-g.pos)/g.scale,q.r/g.scale

class UV:
 """Barycentric coordinates at the original cel's texel centres. Use the
 same alternating diagonals as stagebody.active_grid, including at grazing
 angles and on a moving fine lock near the boundary of the sun."""
 def __init__(self,head,x,y):
  c=head.coord
  dx,dy=[np.diff(np.unique(k)).min()for k in c.T]
  j,k=np.rint((c-[550.,.0])/[dx,dy]).astype(np.int32).T
  nodes=np.full((max(k)+1,max(j)+1),-1,np.int32)
  nodes[k,j]=np.arange(len(c))
  y=y/dy;x=x/dx
  i=np.floor(x).astype(np.int32);j=np.floor(y).astype(np.int32)
  a=(x-i).astype('f');b=(y-j).astype('f')
  turn=((i+j)&1)!=0
  b=np.where(turn,1.-b,b)
  far=a+b>1.
  a=np.where(far,1.-a,a);b=np.where(far,1.-b,b)
  down=far^turn
  self.base=nodes[j+down,i+far]
  self.e=nodes[j+down,i+(~far)]
  self.s=nodes[j+(~down),i+far]
  self.sx=(1.-2.*far).astype('f')/dx
  self.sy=(1.-2.*down).astype('f')/dy
  self.a,self.b=a,b
  assert min(self.base.min(),self.e.min(),self.s.min())>=0

 def sample(self,w):
  q=w[self.base]
  return q+self.a*(w[self.e]-q)+self.b*(w[self.s]-q)
 def project(self,xy):
  p=xy[self.base]
  ex=xy[self.e]-p;ey=xy[self.s]-p
  uv=p+self.a*ex+self.b*ey
  return uv,ex*self.sx,ey*self.sy

class Weave:
 def __init__(self,head,tex):
  self.src=src=np.asarray(tex)[:459,:1286]
  assert tex.alphaType()==sk.AlphaType.kPremul_AlphaType
  assert tex.colorType()==sk.ColorType.kBGRA_8888_ColorType
  self.ct=tex.colorType();self.at=tex.alphaType()
  base=src[:455,550:1281].astype('f')
  a=base[...,3]/255.
  def blur(r):
   return cv2.GaussianBlur(a,(0,0),r,borderType=cv2.BORDER_CONSTANT)
  # Three scales of hair volume. A fine wisp in a gap can transmit
  # colour, while a similarly shaped line over other hair cannot.
  cover=blur(3.5)
  pen=.46*blur(7.8)+.54*blur(16.4)
  gy,gx=np.gradient(cover)
  norm=np.sqrt(gx*gx+gy*gy+1.e-4)
  y,x=np.ogrid[:455,:731]
  fringe=np.maximum(soft(x,161.,63.),soft(x,453.,609.))
  crest=soft(y,86.,27.)*.66
  curl=soft(y,365.,426.)*np.maximum(soft(x,275.,189.),soft(x,404.,502.))
  outside=np.maximum(np.maximum(fringe,crest),curl).astype('f')
  dark=soft(base[...,2]/np.maximum(a,.01),120.,46.)
  weight=a*dark*outside
  yn,xn=pix=np.where((weight>.008)&(pen<.951))
  self.id=(yn,xn+550)
  self.uv=UV(head,xn+.5,yn+.5)
  self.base=self.src[self.id][:,:3].astype('f')
  self.tone=weight[pix]
  self.pen=pen[pix]
  self.cap=cover[pix]
  self.normal=-(gx[pix]+1j*gy[pix])/norm[pix]
  self.limit=base[pix][:,3:4]
  self.adj=head.faces.flatten()
  self.mass=np.bincount(self.adj,weights=np.repeat(head.refarea,3))
 def openness(self,head,points):
  # Projected area per fixed amount of hair. Distribute across shared
  # vertices before sampling, so the moving light has no triangle seams.
  a,b,c=points[head.faces.T]
  area=np.imag(np.conj(b-a)*(c-a))
  share=np.bincount(self.adj,weights=np.repeat(area,3))/self.mass
  return self.uv.sample(share.astype('f'))
 def bake(self,head,g):
  points=face.camera(head.place(g))
  center,r=aperture(g)
  p,u,v=self.uv.project(points.astype('complex64'))
  d=center-p
  # Transform the normal by the inverse transpose of the local scalp
  # deformation. Neither a screen-space key nor a travelling highlight.
  n=1j*(u*self.normal.imag-v*self.normal.real)
  side=np.real(d*np.conj(n))/(np.maximum(np.abs(d),1.)*np.hypot(.18,np.abs(n)))
  fill=soft(np.abs(d)/r,.993,.885)
  lift=S(g.t,START,207.412)
  # Limited change in projected volume as hair opens in the breeze.
  # Tone down transmission as the same gap closes under another lock.
  spread=self.openness(head,points)-1.
  opened=np.tanh(spread*6.8)
  pen=self.pen*(1.-.138*opened)
  cap=self.cap*(1.-.062*opened)
  tip=soft(pen,.679,.207)*(.512+.063*side)
  sunward=soft(cap,.746,.359)*soft(pen,.81,.356)*soft(side,-.438,.924)
  saturation=tip+.77*(1.-tip)*sunward
  beam=(33,84,164)  # Premultiplied BGRA, no alpha change.
  q=(self.tone*fill*saturation*lift).astype('f')
  halo=q[:,None]*np.array(beam,'f')[None,:]
  out=self.src.copy()
  out[self.id[0],self.id[1],:3]=np.minimum(self.base+halo+.5,self.limit)
  return sk.Image.fromarray(out,colorType=self.ct,alphaType=self.at,copy=True)

@lru_cache(2)
def material(head,tex):return Weave(head,tex)

def install():
 if getattr(face.Head,'_noon30F',False):return
 current=face.Head.draw
 def exposed(self,v,g,tex=None):
  if START<g.t<END:
   if tex is None:tex=face.source()
   tex=material(self,tex).bake(self,g)
  return current(self,v,g,tex)
 face.Head.draw=exposed
 face.Head._noon30F=True
