"""Read the registered water surface. X and Z are in the gravity frame.
Only the little pieces visible as ink are interpolated. The physically
distinct volumes behind them are still held in one Blender scene."""
from pathlib import Path
from functools import lru_cache
import hashlib,json
import numpy as np
plate=Path(__file__).parent/'blender'
def sig(p):
 h=hashlib.sha256()
 with p.open('rb')as stream:
  for chunk in iter(lambda:stream.read(2**20),b''):h.update(chunk)
 return h.hexdigest()
# Values and the first derivative meet at every half-frame or vertex.
def cubic(x,end):
 i=np.floor(x).astype(np.int32)
 u=x-i
 a=u*u*(3.-2.*u)
 b=.5*u*(1.-u)
 return np.clip(np.expand_dims(i,-1)+np.arange(-1,3),0,end),np.stack((-b*(1.-u),1.-a+b*u,a+b*(1.-u),-b*u),axis=-1)
@lru_cache(1)
def paper():
 path=lambda s:plate/('Lucent01'+s)
 checks=json.loads(path('-details.json').read_text('utf8'))
 assert checks['file']=='4aeab64c00687ddae90888ab0d16a8abb17a2be5a647176077d448d0aedbe0bc'
 assert checks['guide']=='1dc430e0c58d1fd0110234e449f1980a87704eab5bbefb98f3e129b153632d70'
 assert checks['guide']==sig(path('-guide.json'))
 assert checks['file']==sig(path('-projection.npz'))
 assert checks['source']==sig(path('-pose.npz'))
 guide=json.loads(path('-guide.json').read_text('utf8'))
 with np.load(path('-pose.npz'))as stage:keys=stage['control']
 with np.load(path('-projection.npz'))as proj:
  uv=proj['uv']
  normal=proj['normal']
  stars=proj['stars']
  frames=proj['frames']
 count,nx,nz,_=uv.shape
 assert np.all(keys[:,0]==frames) and (count,nx,nz)==(141,165,117)
 beta=np.radians(keys[:,1])[:,None]
 alpha=np.radians(keys[:,3])[:,None]
 # Inverse projection of two extremal meridians locates X and local depth.
 x,y,z=uv[:,:,nz//2].astype(float).transpose(2,0,1)
 X=x*np.cos(alpha)+(y*np.cos(beta)-z*np.sin(beta))*np.sin(alpha)
 raw=uv[:,:,-1,:].astype(float)-uv[:,:,0,:]
 depth=(raw[:,:,1]*np.sin(beta)+raw[:,:,2]*np.cos(beta))*.5
 assert np.all(depth>.0)
 step=(X[:,-1]-X[:,0])/(nx-1)
 assert np.max(abs(X-X[:,0,None]-step[:,None]*np.arange(nx)))<.001
 pack=np.empty((count,nx,nz,5),'f')
 pack[...,:2]=uv[...,:2];pack[...,2:]=normal
 assert np.mean(pack[:,8:-8,8:-8,3])>.91
 return pack,stars[:,:,:64:16,:2].copy(),X[:,0],step,depth,frames
class Surface:
 def __init__(self,t):
  tex,stars,x,d,r,f=paper()
  q=60.*t
  if not f[0]<=q<=f[-1]:raise ValueError(q)
  ids,u=cubic(2.*(q-f[0]),len(f)-1)
  self.tex,self.ids,self.w=tex,ids,u
  self.scale=1./(u@d[ids]);self.lo=u@x[ids]
  self.R=u@r[ids];self.tips=np.einsum('f,fjkd->jkd',u,stars[ids])
 def __call__(self,x,z):
  x,z=np.broadcast_arrays(x,z)
  s=(x.ravel()-self.lo)*self.scale
  i,w=cubic(s,self.tex.shape[1]-1)
  depth=np.einsum('ni,ni->n',self.R[i],w)
  r=(z.ravel()/depth+1.)*((self.tex.shape[2]-1)*.5)
  j,v=cubic(r,self.tex.shape[2]-1)
  chunk=self.tex[self.ids[:,None,None,None],i[None,:,:,None],j[None,:,None,:]]
  result=np.einsum('fi,fiabc->iabc',np.broadcast_to(self.w[:,None],(4,x.size)),chunk)
  out=np.einsum('ia,ib,iabc->ic',w,v,result)
  return out.reshape(x.shape+(5,))
@lru_cache(8)
def sea(t):return Surface(t)
