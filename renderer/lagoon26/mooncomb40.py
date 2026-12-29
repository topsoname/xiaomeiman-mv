"""Carry the temple comb through the star and the bloom. Each exposure
shares the existing face and brow deformation. Do not move the sky or arm."""
import numpy as np,hashlib
from functools import lru_cache
from pathlib import Path
import hangingcomb40 as pin
from hangingcomb40 import preset,motion
here=Path(__file__).resolve().parent
rigs={"swim":[5,"SkyComb01","ac268d3b4ceea28ce8b81de24a655f345948d9ac07606fa73b8c811d33952b72"],"sail":[6,"DawnComb01","f2f44ff41e7c1bdc827ab30b5683d77b12dff8d7c0f2d6c806af3b6213893bb5"]}
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
@lru_cache(None)
def table(q):
 mode,tag,sha=rigs[q.role]
 p=here/'blender'/(tag+'-motion.npz')
 assert digest(p)==sha and q==preset(q.role,mode)
 with np.load(p,allow_pickle=False) as f:
  data=[f[k].astype(float)for k in ('world','lamp','penumbra')]
 assert all(len(r)==(q.count-1)*4+1 for r in data)
 return data
def frame(u,q):
 end=(q.count-1)*4
 x=max(.0,min(end,240.*u))
 k=int(x);s=x-k
 def pose(raw):
  a,b,c,d=raw[max(0,k-1)],raw[k],raw[min(k+1,end)],raw[min(k+2,end)]
  return b+.5*s*((c-a)+s*((2.*a-5.*b+4.*c-d)+s*(-a+3.*b-3.*c+d)))
 return [pose(r)for r in table(q)]
def install():
 if getattr(motion.animate_face,'_oring40',False):return
 pin.act({r:preset(r,z[0])for r,z in rigs.items()},frame,.784)
