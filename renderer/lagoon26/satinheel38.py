"""Day poses of the same rig used for the night move. Play chromatic bounce
against the original shadow under the board. The white welt stays readable."""
from paper import *
from shoelast38 import mixpen,normalize,normals,S0
from celstage import rgb
import aftersun38 as glass,wharf
from dataclasses import dataclass,replace
@dataclass(frozen=True)
class Day:
 skin:float=.377
 blue:float=.529
 sky:float=.33
 lining:float=.684
 sun:float=.615
 def set(self,**kw):return replace(self,**kw)
paint=Day()
class Daylight(wharf.World):
 def __init__(self,u,g):
  super().__init__(None)
  self.grade=g
  self.t=u+55.034
  d=glass.stored()[0]
  f=(self.t*60.-3311.75)*4.
  i=int(f)
  pose=d[i]+(d[i+1]-d[i])*(f-i)
  self.eye=pose[1:4];self.sun=pose[4:7]
  self.glow=S(-self.sun[1],.0,.052)
 def fabric(self,vertices,col,group=0,pen=3.,uv=None,style=0):
  size=vertices.shape[:2]
  d=self.grade
  if col==wharf.MILK and size==(25,9) and group in (4,8):
   # The vertical back seam is topstitched blue, not cream piping.
   g=np.linspace(.0,1.,size[0],dtype='f')[:,None]
   a=np.broadcast_to(rgb(col),(*size,3))
   dye=mixpen(a,0xff6380a9,d.lining*(1.-.253*np.sin(pi*g)))
  elif size[0]>17 and size[1]>34 and pen>=2.754:
   p=vertices.astype('f')
   n=normals(p)
   x,y,z=p[...,0],p[...,1],p[...,2]
   view=normalize(self.eye-p)
   facing=((view*n).sum(-1))
   air=S0((-n[...,1]+.11)*1.45)
   if col in (wharf.BONE,wharf.MILK):
    # Reflected sky on the inside fold; leave the top occlusion to noon20.
    light=S0((n@self.sun+.254)*1.37)
    inner=n[...,0]*(1. if group in (2,3) else -1.)
    shade=S0((inner+.239)*1.25)
    bend=S0((n[...,1]+.31)*1.63)
    dye=np.broadcast_to(rgb(col),(*size,3))
    if col==wharf.BONE:
     dye=mixpen(dye,0xfff3b395,d.skin*shade*.411)
     dye=mixpen(dye,0xffc2b2bd,d.sky*S0((n[...,0]+.0)*1.75)*.191)
    else:
     dye=mixpen(dye,0xff96b4d9,d.blue*(.132*shade+.241*bend))
     dye=mixpen(dye,0xff92b8ef,d.sky*.127*air)
    dye=mixpen(dye,0xffffe5ae,light*d.sun*(.353+.224*self.glow))
   else:
    a=np.broadcast_to(rgb(col),(*size,3))
    # A very broad cool sky and a warm, thin sliver from the far edge.
    half=normalize(view+np.float32([-.468,-.83,.338]))
    shine=(n*half).sum(-1)
    airshine=S0((shine-.746)*4.83)
    rim=(1.-S0((facing+.16)*2.14))
    light=S0((n@self.sun+.28)*1.681)
    tide=S0((n[...,1]+.22)*1.71)
    dye=mixpen(a,0xff4172ac,d.blue*(.246*tide+.286*air))
    dye=mixpen(dye,0xff7ca2d5,d.sky*(.43*airshine+.163*rim))
    dye=mixpen(dye,0xfff8c48e,light*d.sun*(.14+.196*self.glow))
  else:
   return super().fabric(vertices,col,group,pen,uv,style)
  return super().fabric(vertices,dye,group,pen,uv,style)
def install():
 base=wharf.model
 if getattr(base,'russet',False):return
 def make(scene,t):
  if scene!='day' or not 55.284<t+55.034<59.315 or not paint:return base(scene,t)
  w=Daylight(t,paint)
  for side in (-1,1):wharf.shin(w,wharf.knee(scene,t,side),4+2*side)
  return w
 make.russet=True
 wharf.model=make
