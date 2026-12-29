"""Light on the sclera. Use the surface intersections from the Blender rig
in cel coordinates. Always run inside the upper/lower lid clip."""
from paper import *
from dataclasses import dataclass,replace
import hashlib

@dataclass(frozen=True)
class Print:
 body:float=.226
 base:float=.091
 spread:float=1.
 soften:float=3.5
 hair:float=.136
 depth:float=.83
 amber:float=.104
 guide:float=.78
 step:float=0.
 paper:float=.0
 ink:int=0xff386396
 cap:float=1.
 multiply:bool=False
 def copy(self,**k):return replace(self,**k)

MIST=Print()

@lru_cache(None)
def read(track,digest):
 path=Path(__file__).parent/'blender'/(track+'-project.npz')
 assert hashlib.sha256(path.read_bytes()).hexdigest()==digest
 with np.load(path) as fp:
  uv=fp['root'].astype(float)
  step=fp['du'].astype(float)
  valid=fp['valid']
  x=fp['frames']
  n=int(fp['stop'])
 assert valid[:,:n].all() and n==133 and (uv.shape[1]-n)==88 and (np.diff(x)==.125).all()
 # Round the penumbra to zero well before the last ray grazes the globe.
 # It must not double back onto the eye as a missed ray.
 anchors=uv[:,n:].reshape(-1,4,22,2)
 delta=step[:,n:].reshape(-1,4,22,2)
 hit=valid[:,n:].reshape(-1,4,22)
 dv=np.linalg.norm(delta,axis=-1)
 for i in range(1,22):
  hit[:,:,i]&=hit[:,:,i-1] & (dv[:,:,i]<205.)
 assert hit[:,:,0].all()
 return (x[0],n,uv,step,hit)

eye=('FirstLightEye01','b301877738cd42e80b054a9616a719e2cd5ee42d4005e20e33358b50c07c4d74')

def contour(t,track,spread):
 a,n,p,d,h=read(*track)
 f=np.clip((t*60-a)*8.,0.,len(p)-1.000001)
 i=int(f)
 edge=lerp(p[i],p[i+1],f-i)
 shift=lerp(d[i],d[i+1],f-i)
 lid=edge[:n]+shift[:n]*spread
 tuft=edge[n:].reshape(4,-1,2)
 off=shift[n:].reshape(4,-1,2)
 ok=h[i]&h[i+1]
 return lid,tuft,off,ok

def fog(v,path,color,a,blur,multiply=False):
 if a<=.00196:return
 p=sk.Paint(pm(color,a))
 if multiply:p.setBlendMode(sk.BlendMode.kMultiply)
 if blur>.016:p.setMaskFilter(sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle,blur))
 v.c.drawPath(path,p)

def rim(v,t,d,u,M=MIST,track=eye):
 if u<.001:return
 lid,base,shift,ok=contour(t,track,M.spread)
 pts=np.concatenate([lid,[[480.,-411.],[-490.,-411.]]])
 p=polygon(pts);p.close()
 fog(v,p,M.ink,u*M.body,M.soften,M.multiply)
 fog(v,p,0xff274f86,M.base*u,18.5,M.multiply)
 if M.hair*u<.006:return
 # The first part of the shadow has a narrow concentrated core. The
 # rest of each hair contributes to the broader blue wash only.
 for j in range(4):
  count=ok[j].sum()
  if count<3:continue
  pi=base[j,:count]+shift[j,:count]*M.depth
  dz=np.linalg.norm(shift[j,:count],axis=-1)
  ib=np.gradient(pi,axis=0)
  normal=ib[:,::-1]*[1.,-1.]
  normal/=np.maximum(1.e-6,np.linalg.norm(normal,axis=-1,keepdims=True))
  r=np.arange(count)/21.
  W=(15.5-1.43*j)*M.guide*(1.-r)**.88
  taper=np.clip((134.*M.cap-dz)/(82.*M.cap),.0,1.)
  rr=normal*(W*taper)[:,None]
  path=polygon(np.concatenate([pi+rr,(pi-rr)[::-1]]));path.close()
  fog(v,path,M.ink,M.hair*u*(.92+.08*(j==3)),7.+M.step,M.multiply)

def bounce(v,g,d,u,M=MIST):
 if u*M.amber<.003:return
 # Thin warm reflection from the bright line of water, below the eye.
 # Restrict the wash to the white of the eye. Never veil the ferry.
 z=np.linspace(.015,.981,99)
 P,_,n=g.points(z)
 env=np.sin(pi*z)**.88
 w=(12.+18.*env)[:,None]
 p=polygon(np.concatenate([P+n*w,(P-n*32.)[::-1]]));p.close()
 with v.at():
  v.disc(d.x,d.y,210.7,True)
  fog(v,p,0xffffbb63,M.amber*u,15.)
  if M.paper:
   v.poly(P+n*4.2,0xfffadfbd,4.8,u*M.paper)
