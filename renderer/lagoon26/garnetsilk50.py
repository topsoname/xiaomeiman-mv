"""A single knot, two free ends. Place the actual cut on the animator's body
and transmit the light off the solved fabric into the shirt immediately below.
Everything is applied in the moving material's coordinates, before exposure."""
from functools import lru_cache
import hashlib,json
from pathlib import Path
import numpy as np,cv2
from scipy.interpolate import CubicSpline
from scipy.ndimage import gaussian_filter1d
import fitting as F
import stagebody as stage

here=Path(__file__).resolve().parent
def digest(p):
 return hashlib.sha256(p.read_bytes()).hexdigest()
def cubic(T,x):
 return CubicSpline(T,x.astype(float),axis=0)
@lru_cache(maxsize=1)
def stock():
 d=here/'blender'
 p=d/'SeaRibbon01-rig.npz';r=d/'Garnet01-beams.npz'
 h=digest(p)
 assert h=='7a471355f05bfa66c16e67b3f5edd472336dcdaf57355d30dae3d748cf70677e'
 assert digest(r)=='66b5c7ef92af71c202c1d41d45aaa78a94558428be5680d51a62ebcf60d46afb'
 with np.load(p,allow_pickle=False)as f,np.load(r,allow_pickle=False)as g:
  assert h==g['input'].item() and g['errors'][0]<.001
  for nm,val in json.loads(f['parents'].item()).items():assert digest(d/nm)==val
  T=f['frames']
  assert np.array_equal(T,g['frames']) and T[0]==7008 and T[-1]==7217
  assert f['choice'].item()==12 and f['steps'].max()<.001
  signals=np.concatenate([g['cast'],g['diffuse'][...,None],g['sheen'][...,None]],-1)
  return f['indices'],f['layout'],cubic(T,f['delta']),f['rest'],cubic(T,gaussian_filter1d(signals,2.31,axis=0))
x0,y0,x1,y1=469,386,818,622
W,H=x1-x0,y1-y0
def smooth(a,lo,hi):
 u=np.clip((a-lo)/(hi-lo),0.,1.)
 return u*u*(3.-u-u)
def shape(P,j,xx,yy,dist):
 # Both long edges have strictly increasing axial stations. Intersect
 # receiver scanlines analytically. A translated penumbra must not
 # snap as an edge crosses an integral image row.
 x,y=(xx,yy) if not j else (yy,xx)
 axis=x[0,:] if not j else x[:,0]
 def scan(side):
  at=P[:,side,j];s=P[:,side,1-j]
  assert np.min(np.diff(at))>2.
  edge=np.interp(axis,at,s)
  widen=np.sqrt(1.+np.gradient(edge)**2)
  if not j:return edge[None,:].astype('f'),widen[None,:].astype('f')
  return edge[:,None].astype('f'),widen[:,None].astype('f')
 lo,sp=scan(0)
 hi,sq=scan(-1)
 start=P[0,:,j].mean();end=P[-1,:,j].mean()
 soft=1.22+dist*1.72
 d=np.minimum(np.minimum((y-lo)/sp,(hi-y)/sq),np.minimum(x-start,end-x))
 return smooth(d,-soft,soft)
@lru_cache(1)
def geometry():
 rest=stock()[3]
 yy,xx=np.mgrid[y0:y1,x0:x1].astype('f')+.5
 def uv(j):
  # Map the existing vermilion of the painting onto just one of the panels.
  along,cross=(xx,yy) if not j else (yy,xx)
  key=rest[j,:,0,j]
  s=np.interp(along,key,np.arange(len(key)))
  near=np.interp(along,key,rest[j,:,0,1-j])
  far=np.interp(along,key,rest[j,:,-1,1-j])
  wind=(cross-near)/np.maximum(1.,far-near)
  m=smooth(s,.3,4.5)*smooth(s,25.7,23.1)
  m*=smooth(wind,-.03,.17)*smooth(wind,.93,.65)
  return s.astype('f'),(wind*5.).astype('f'),m.astype('f'),(far-near).astype('f')
 return (xx,yy,uv(0),uv(1))
def light(out,n):
 depth,opacity,rim=.743,.49,.18
 _,_,_,rest,get=stock()
 beam=get(n)
 spot=out[y0:y1,x0:x1]
 a=spot.astype('f')
 b,g,r,m=np.moveaxis(a,-1,0)
 paper=smooth(g,173.,223.)*smooth(b,139.,202.)*smooth(r,221.,248.)*smooth(m,217.,250.)
 pigment=smooth(r,165.,231.)*smooth(g,152.,103.)*smooth(b,139.,86.)*smooth(m,227.,253.)
 xx,yy,uv0,uv1=geometry()
 shade=np.zeros_like(paper)
 lustre=np.zeros_like(paper)
 for j,uv in enumerate([uv0,uv1]):
  s,w,inset,width=uv
  dist=(smooth(xx,544.,651.) if not j else smooth(yy,468.,600.))
  # Tight contact near the knot, air and fill light at the free edge.
  proj=rest[j]+beam[j,:,:,:2]*depth
  mask=shape(proj,j,xx,yy,dist)*(1.-.19*dist)
  if j:
   mask*=smooth(yy,607.,588.)
  shade=np.maximum(shade,mask)
  if rim:
   I=beam[j,:,:,2]*.48+beam[j,:,:,3]*.92
   beamspot=cv2.remap(I.astype('f'),w,s,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
   falloff=np.exp(-23.*(w*.2-.27)**2)
   flash=inset*falloff*np.minimum(1.,beamspot*1.67)*smooth(width,8.,19.)
   lustre+=flash
 outcolour=a[:,:,:3]
 outcolour+=(np.array([132.,161.,220.],'f')-outcolour)*(shade*opacity*paper)[...,None]
 outcolour+=(np.array([144.,190.,255.],'f')-outcolour)*(lustre*rim*pigment)[...,None]
 tinted=(shade*paper+lustre*pigment)>1.e-7
 screen=spot[:,:,:3]
 screen[tinted]=np.clip(outcolour[tinted]+.5,0.,m[tinted,None]).astype('uint8')
def install():
 before=F.Top.place
 if getattr(before,'_sea50',False):return
 prev=stage.animate_face
 def place(self,t):
  a=before(self,t)
  n=(t+116.917)*60.
  if 7009.54<n<7214.82:
   idx,expected,delta,_,_=stock()
   if not getattr(self,'_silk_valid',False):
    assert np.array_equal(self.coord[idx],expected)
    self._silk_valid=True
   a[idx]+=delta(n)
  return a
 def face(name,t,out,*args,**kw):
  prev(name,t,out,*args,**kw)
  if name=='fitting' and 7009.54<t*60.<7214.82:
   light(out,t*60.)
 place._sea50=True
 F.Top.place=place
 stage.animate_face=face
 F.materials.cache_clear()
