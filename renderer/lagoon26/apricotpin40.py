"""Five petal bones on the riding drawing. The face supplies the cheek and
brow. The local rig supplies the petal contours and the cool contact shadow."""
import numpy as np,hashlib,json
from functools import lru_cache
from pathlib import Path
import baytress40 as stem
from baypin40 import hair,brush,motion,motion_eyes,Paper
base=Path(__file__).resolve().parent
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
@lru_cache(None)
def plates():
 p=base/'blender'/'AprilComb01-motion.npz'
 assert sha(p)=='acd76abccb30251f029da99b1998b3e318e859aee5fd78f7febeed6f183cb1d5'
 with np.load(p,allow_pickle=False)as f:
  return [f[k].astype(float)for k in ('world','lamp','penumbra')]
def frame(u,q):
 x=np.clip((u+hair.zero-173.38)*240.,0.,736.)
 k=int(x);s=x-k
 def pose(raw):
  ar,b,c,d=raw[max(k-1,0)],raw[k],raw[min(k+1,736)],raw[min(k+2,736)]
  return b+.5*s*((c-ar)+s*((2.*ar-5.*b+4.*c-d)+s*(-ar+3.*b-3.*c+d)))
 return [pose(r)for r in plates()]
def apply(curl=3):
 prior=motion.animate_face
 if getattr(prior,'_temple40',False):return
 def act(name,t,out,outside,mirrored=False):
  prior(name,t,out,outside,mirrored)
  if name=='aeronaut' and 173.388<t<176.408 and not outside(609.,89.,747.,232.):
   surf=motion_eyes._surface(out)
   v=Paper(surf.getCanvas(),t)
   brush(v,t,hair.forms[8],frame)
   if curl:stem.wisp(v,curl,t-hair.zero)
   surf.flushAndSubmit()
 act._temple40=True
 motion.animate_face=act
def install():apply(3)
