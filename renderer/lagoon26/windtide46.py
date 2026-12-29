"""Two red tails are projected behind the bare right sleeve, before the
single pass that inks all silhouettes against moonlight."""
import backpleat,wharf,wakeglint
from pathlib import Path
from functools import lru_cache,wraps
import numpy as np,hashlib
from scipy.interpolate import CubicSpline
from paper import Paper,sk,mix
here=Path(__file__).resolve().parent
choice='NightHem01'
fold=.357
@lru_cache(3)
def data(name):
 path=here/'blender'/(name+'-ray.npz')
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='c2bf7858326ca132b37bab797b807d8761e099204d53825b82022f64853ef115'
 with np.load(path,allow_pickle=False)as s:
  assert s['error'][0]<.003 and s['frames'][0]<=9778 and s['frames'][-1]>=9966
  assert np.isfinite(s['xyz']).all()
  return CubicSpline(s['frames'],s['xyz'].astype('d'),axis=0,bc_type='natural'), CubicSpline(s['frames'],s['shadow'].astype('d'),axis=0,bc_type='natural')
def occlusion(v,p,l,amount):
 def cut(power):
  # A ray bundle meets the cuff across each of the five width samples.
  # Interpolate the fold in material coordinates before flattening.
  edge=[]
  for col in range(5):
   h=l[:,col]
   k=int(np.where(h>=power)[0][-1])
   u=np.clip((power-h[k])/(h[k+1]-h[k]),0.,1.)
   edge.append(tuple(p[k,col]*(1.-u)+p[k+1,col]*u))
  return edge
 for h,a in [(.21,.136),(.438,.57),(.619,.186),(.785,.108)]:
  edge=cut(h)
  # Continue well across the outline. The clipping path owns the ink edge.
  far=np.asarray(edge[0]);near=np.asarray(edge[-1])
  d=.95*(far-near)
  v.curve([(477.,330.),tuple(far+d),*edge,tuple(near-d),(447.,719.),()],0xff9f2b3a,0.,a*amount)
def plane(t,name):
 a=data(name)[0](t)
 k=3420./(3420.+a[...,2])
 p=np.stack((512.+(a[...,0]-512.)*k,768.+(a[...,1]-768.)*k),-1)
 return p,a
def hem(points):
 path=sk.Path()
 path.moveTo(*points[0])
 for a,b in zip(points[1:-2],points[2:-1]):path.quadTo(*a,*((a+b)*.5))
 path.quadTo(*points[-2],*points[-1])
 return path
def contour(c,p,color):
 path=hem(p[:,0])
 point=p[-1]
 end=point[2]+.643*(point[2]-p[-2,2])
 path.lineTo(*end)
 q=p[::-1,-1]
 path.lineTo(*q[0])
 for a,b in zip(q[1:-2],q[2:-1]):path.quadTo(*a,*((a+b)*.5))
 path.quadTo(*q[-2],*q[-1])
 path.close()
 c.path(path,color)
 return path
def ink(surface,t,name,amount):
 p,a=plane(t,name)
 l=data(name)[1](t)
 v=Paper(surface.getCanvas(),t/60.)
 c=v.c
 c.saveLayer(None,sk.Paint(BlendMode=sk.BlendMode.kDstOver))
 try:
  for j in range(2):
   path=contour(v,p[j],mix(backpleat.RIBBON,0xffce3031,.198*(1.-j)))
   if amount>0.:
    with v.at():
     c.clipPath(path,sk.ClipOp.kIntersect,True)
     occlusion(v,p[j],l[j],amount)
     # A restrained, pointed return of colour where the free edge rolls.
     r=a[j,:,4,2]-a[j,:,0,2]
     t0=np.linspace(0.,1.,len(r))
     w=np.clip((.075+.12*np.tanh(r/16.)+.021)*np.sin(np.pi*t0)*1.55,0.,.42)
     inner=p[j,:,4]*(1.-w[:,None])+p[j,:,0]*w[:,None]
     line=np.vstack((inner,p[j,::-1,4]))
     v.curve([*map(tuple,line),()],0xffb82b30,0,.22)
   v.path(path,backpleat.INK,3.6)
 finally:c.restore()
@lru_cache(maxsize=1)
def underarm():
 # Use the night pin and hair. The 0 correspondence only refers to
 # the streamer, never to the light in the barrette.
 from anemone26 import old,seated
 from stagebody import matte
 return matte(old(0),lambda v,img:seated(v,img,True))
def install():
 before=wharf.pair
 if getattr(before,'_kerchief46',False):return
 @wraps(before)
 def show(v,rim=True,scene='day',u=None):
  f=v.t*60.
  if scene!='dusk' or not rim or not wharf.SIDELIGHT or choice=='original' or not 9779.48<f<9959.49:
   return before(v,rim,scene,u)
  cloth=backpleat.sea_collars
  finish=wakeglint.details
  def register(p,s,pix,night,mode):
   if night:ink(s,f,choice,fold)
   return finish(p,s,pix,night,mode)
  try:
   backpleat.sea_collars=lambda i=0:underarm() if i==3 else cloth(i)
   wakeglint.details=register
   return before(v,rim,scene,u)
  finally:backpleat.sea_collars=cloth;wakeglint.details=finish
 show._kerchief46=True
 wharf.pair=show
