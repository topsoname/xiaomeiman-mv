"""Soft occlusion cast by the sailor knot on the blouse as her hands leave.
The receiver is the exact ink path drawn by the original shirt. The ribbon's
upper and lower edges always stay on its own three-dimensional centreline."""
from copy import copy
import numpy as np
import nautical as suit
import longing
from paper import S,sk,shape,polygon,pm,op
from indicate import xy
START=204.823
STOP=214.2

class Redirection:
 def __init__(self,v):self.v=v
 def __getattr__(self,key):return getattr(self.v,key)

class Receiver(Redirection):
 def __init__(self,v,f):
  super().__init__(v)
  self.f=f
 def path(self,p,c,sw=0,a=1):
  if c==suit.CLOTH and sw==0:self.f._shore10_cloth=p
  return self.v.path(p,c,sw,a)
def hemshade(v,path,axis,displacement,gain,tint,levels):
 if gain<=.002:return
 brush=sk.Paint(AntiAlias=True)
 brush.setBlendMode(sk.BlendMode.kMultiply)
 brush.setShader(sk.GradientShader.MakeLinear(
  [sk.Point(*xy(z))for z in axis],[op(tint,value)for value in levels],[0.,.344,.683,1.]))
 with v.at():
  prev=0.
  for d,w in ((.29,.228),(.447,.285),(.648,.296),(.84,.15),(1.,.11)):
   v.c.translate(*xy((d-prev)*displacement))
   brush.setAlphaf(gain*w)
   v.c.drawPath(path,brush)
   prev=d

class Contact(Redirection):
 def __init__(self,v,F,mode):
  super().__init__(v)
  self.f=F
  self.mode=mode if mode<5 else 3
  self.facet=1 if mode in(4,8)else 2 if mode in(5,6,7,9)else 0
  self.cut=F._shore10_cloth
  self.start=v.c.getTotalMatrix()
  self.loops=0
  self.k=S(F.g.t,START,205.733)
 def panel(self):
  # The free ribbon uses the torso's local space. The knot itself uses
  # the seam frame, with an extra tilt from the breath.
  q=sk.Matrix()
  if not self.c.getTotalMatrix().invert(q):raise ArithmeticError('Plate transform')
  m=sk.Matrix.Concat(q,self.start)
  edge=sk.Path(self.cut);edge.transform(m)
  return edge
 def sweep(self,path):
  f=self.f
  c=f._shore10_shape[2]
  p=f.anchor(0.,624.)
  # A variable separation along the raised free end. The very tip
  # passes the outline and cannot cast a second mark onto the sky.
  high=np.clip((c[33,2]-37.)/62.,.38,1.25)
  direction=(4.61+11.73j)*high
  axis=(p,p+211.+109.j)
  strength=(.0,.229,.367,.481,.697)[self.mode]
  with self.v.at():
   self.v.clipshape(self.cut)
   hemshade(self.v,path,axis,direction,self.k*strength,0xffeeab82,(.839,.938,.766,.02))
 def crest(self):
  # Turn a sliver of the lower edge with the cloth. Its width follows the
  # twist already computed for the free end, disappearing before the tip.
  f=self.f
  a,b,c=f._shore10_shape
  s=np.linspace(0.,1.,len(a))
  tangent=np.gradient(c,axis=0)
  tangent/=np.maximum(1.e-7,np.linalg.norm(tangent,axis=1)[:,None])
  u=(1.-np.abs(tangent[:,2]))*(.638+.36*tangent[:,1])
  reach=np.sin(np.pi*s)**.549
  thick=reach*(.093+.093*u)
  q=b+(a-b)*thick
  # The outside outline will be inked after the wash, in the old order.
  v=polygon([xy(z)for z in np.r_[b,q[-2::-1]]])
  v.close()
  ink=sk.Paint(pm(0xffc12a26,(.356 if self.mode==3 else .508)*self.k))
  ink.setBlendMode(sk.BlendMode.kSrcATop)
  self.v.c.drawPath(v,ink)
 def path(self,p,c,sw=0,a=1):
  if c==suit.CORAL and sw==0:
   self.sweep(p)
   self.v.path(p,c,sw,a)
   if self.mode>=3:self.crest()
   return
  self.v.path(p,c,sw,a)
 def curve(self,ops,c,sw=0,a=1):
  if c==suit.CORAL and sw==0:
   p=shape(*ops)
   with self.v.at():
    self.v.clipshape(self.panel())
    strength=(.0,.277,.451,.535,.666)[self.mode]
    if self.loops==0:
     hemshade(self.v,p,(.0+22.j,.0+220.j),4.1+8.26j,self.k*strength,0xffeba37f,(.98,1.,.916,.11))
    elif self.mode>=2:
     hemshade(self.v,p,(.0+4.j,0.+35.j),.9+8.53j,self.k*min(1.,1.467*strength),0xffb95342,(.91,.778,.623,.04))
   self.loops+=1
   self.v.curve(ops,c,sw,a)
   if self.facet:
    # A narrow turn on the hanging pleat. Both knots of the construction
    # follow the reverse Bezier at the lit seam, so there is no new edge.
    if self.loops==1:
     edge=ops[2]
     x,y=ops[1][-2:]
     a1,a2,b1,b2=edge[:4]
     curve=[(x,y),edge,(b1-8.9,b2-2.2,a1-8.16,a2-3.7,x,y),()]
    else:
     curve=[(21.,25.),(33.,-4.,23.,-16.,-.4,-16.),
            (19.,-12.1,22.9,2.9,13.,16.2),(17.,18.),(21.,25.),()]
    with self.v.at():
     self.v.clipshape(p)
     ink=sk.Paint(pm(0xffc32b20,self.k*(.46 if self.facet==1 else .328)))
     ink.setBlendMode(sk.BlendMode.kSrcATop)
     self.v.c.drawPath(shape(*curve),ink)
   return
  self.v.curve(ops,c,sw,a)

def retime(now,version):
 if version==5:
  u=max(.0,min(1.,(now-212.92)/1.28))
  return now+.72*1.28*u**3*(1.-u)
 if version==6:
  v=max(.0,now-213.277)
  return now-.212*(v/.923)**3
 if version==7:
  v=max(.0,now-212.989)
  return now-.226*(v/1.211)**4
 return now

def wire(config):
 paint=suit.shirt
 tie=suit.tie
 flow=longing.flowing
 def blouse(v,f):
  if config[1]==0 or not START<f.g.t<STOP:return paint(v,f)
  return paint(Receiver(v,f),f)
 def loose(f):
  t=f.g.t
  mode=config[1]
  if mode==0 or not START<t<STOP:return flow(f)
  new=retime(t,mode)
  q=f
  if new!=t:
   q=copy(f);q.g=copy(f.g)
   q.g.t=new
  p=flow(q)
  if hasattr(f,'_shore10_cloth'):f._shore10_shape=p
  return p
 def overlap(v,f):
  mode=config[1]
  if mode and START<f.g.t<STOP and hasattr(f,'_shore10_cloth'):
   return tie(Contact(v,f,mode),f)
  return tie(v,f)
 suit.shirt=blouse
 longing.flowing=loose
 suit.tie=overlap
