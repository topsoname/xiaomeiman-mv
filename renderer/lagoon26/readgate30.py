"""Vector emulsion on the animated Blender sheet.
Length, normals, views and lamp positions are in the local camera system."""
from pathlib import Path
import math,json,hashlib
from functools import lru_cache
from dataclasses import dataclass
from paper import *
import reelfield30 as g
HOME=Path(__file__).parent
D=HOME/'blender'
RIG='CloudGate01'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
@lru_cache(None)
def read():
 note=json.loads((D/(RIG+'-verified.json')).read_text('utf8'))
 p=D/(RIG+'-surface.npz')
 feed=D/(RIG+'-feed.json')
 src=json.loads(feed.read_text('utf8'))
 assert note['exposures']==sha(p)=='1618ac5a23f9e1fa771acc9e40d5f68e2650fb74b6509445ac3822180c59dae3'
 assert note['source'] == sha(feed)
 assert src['stock'] == sha(D / (RIG + '-stock.png'))
 assert note['id']==25 and note['first']==5286
 with np.load(p) as d:
  tex=d['u'];x=d['view'];y=d['surface'].astype(float)
 assert y.shape==(757,821,2) and tex.shape==(821,)and x.shape==(757,5)
 # The fiducial plane is fixed even at fractional exposures.
 assert np.max(abs(y[:,abs(tex)<=396.,1]))<.0003
 return tex,x,y
def tween(q,w):
 i=int(w);h=w-i
 a,b,c,d=q[i-1:i+3]
 return b+h*.5*((c-a)+h*((2.*a-5.*b+4.*c-d)+h*(-a+3.*b-3.*c+d)))
@dataclass(frozen=True)
class Lamp:
 gloss:float=.37
 spill:float=.137
 warm:float=.19
 cool:float=.12
 width:float=1.
 wash:float=.0
PRESETS={
 0:Lamp(1.,.156,0.,0.),
 1:Lamp(),
 2:Lamp(.0,.132,.267,.201,.891,.008),
 3:Lamp(.32,.082,.176,.161,1.072,.01),
 4:Lamp(.239,.198,.235,.181,1.128,.057),
 5:Lamp(.451,.171,.132,.089,1.04,.0),
 6:Lamp(.30,.149,.197,.116,.816,.0),
 7:Lamp(.15,.22,.249,.205,1.126,.027),
 8:Lamp(.20,.143,.15,.13,1.2,.056)
}
shade=PRESETS[3]
def ramp(x):
 y=np.clip(x,.0,1.);return y*y*(3.-2.*y)
class Sweep(g.Sheet):
 def __init__(self,t):
  super().__init__(t)
  self.spill=shade.spill
  self.glass=shade.gloss
  self.card=card=g.card
  time=(t*60.-5286.)*4.
  v,q,p=read()
  # Blend against the exact registration of the incoming lens while
  # the first two tangent handles of the virtual camera settle.
  match=S(t,88.126,88.173)*(1.-S(t,91.161,91.207))
  self.lens=lerp(np.asarray(g.s.film(t)),tween(q,time)[:4],match)
  self.u=v
  self.x,self.z=tween(p,time).T
  self.n=np.gradient(self.z,self.u)
  self.c=np.sqrt(np.maximum(1.-self.n*self.n,0.))
  self.m=card.focal/(card.focal-self.z)
  self.X,self.Y=self.x*self.m,(1.-self.m)*card.window
  # Restore exact support in the throat and place the side film
  # on the model's evaluated envelope.
  flat=abs(self.u)<=card.rail+.01
  self.X[flat]=self.u[flat]
 def grid(self,x):
  return np.interp(x,self.u,self.X),np.interp(x,self.u,self.Y),np.interp(x,self.u,self.m)
 def profile(self,x):
  return tuple(np.interp(x,self.u,q)for q in (self.x,self.z,self.n,self.c))
 def xy(self,x,y):
  p,q,m=self.grid(x)
  return p,q+y*m
 def shimmer(self,v):
  if self.b<.001 or (not shade.warm and not shade.cool):return
  # Reflected size of the two rectangular emitter panels. The glancing
  # field widens along the film grain towards the neighbouring exposures.
  card=self.card
  for k,(gain,location,tint)in enumerate(((shade.warm,(-4.5,.77,3.4),0xfffee3bd),(shade.cool,(4.4,.01,3.25),0xffb3d2ff))):
   if gain<.001:continue
   side=-1 if k==0 else 1
   u=np.arange(382.,2113.,31.)*side
   samplex,Y,m=self.grid(u)
   X,Z,n,c=self.profile(u)
   eye=np.arctan2(-X,card.focal-Z)
   lx,ly,lz=np.array(location)/.00216
   theta=np.arctan2(lx-X,lz-Z)
   h=2.*np.arctan2(-n,c)-eye-theta
   size=shade.width*(.176+.044*np.cos(eye))
   # A flat-topped source with a broad, weaker shoulder.
   value=h/size
   fall=np.exp(-.5*value**2)
   fall*=ramp((abs(X)-388.)/168.)
   y0=(-ly*(card.focal-Z)+card.window*(lz-Z))/(card.focal+lz-2.*Z)
   span=882.*shade.width
   vlines=np.linspace(-473.2,473.2,15)
   ydiff=(vlines[:,None]-y0)/span
   f=np.exp(-.83*ydiff**2)
   g=gain*self.b
   raw=g*f*fall[None,:] + shade.wash*self.b*.45*f*np.exp(-.19*value[None,:]**2)*ramp((abs(X)-406.)/154.)
   alpha=np.rint(np.minimum(.4,raw)*255.).astype(np.uint32)
   if alpha.max()<=0:continue
   colors=((alpha<<24)|(tint&0xffffff)).reshape(-1).tolist()
   xy=np.empty((*alpha.shape,2));xy[:,:,0]=samplex[None,:]
   xy[:,:,1]=Y[None,:]+vlines[:,None]*m[None,:]
   sel=indices(len(u),len(vlines))
   verts=sk.Vertices.MakeCopy(sk.Vertices.kTriangles_VertexMode,list(map(tuple,xy.reshape(-1,2).tolist())),None,colors,sel)
   v.c.drawVertices(verts,pm(WH))
@lru_cache(8)
def indices(nx,ny):
 rows=[]
 for j in range(ny-1):
  for k in range(nx-1):
   a=j*nx+k
   rows.extend((a,a+1,a+1+nx,a+nx,a,a+1+nx))
 return rows
def plan(k):
 global shade
 shade=PRESETS[k]
 g.test(25,Sweep)
def install():plan(5)
