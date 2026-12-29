"""Cut the enamel silhouettes with the motion evaluated by the lens camera."""
import hashlib,numpy as np
from functools import lru_cache
from pathlib import Path
import citrine41 as art
home=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
@lru_cache(1)
def plates():
 dest=home/'blender'/'CitrineComb01-motion.npz'
 assert sha(dest)=='2f8e693f7487574d22a29b7157f997046fb85eb4a18cf5d6ddc51820109b7077'
 assert sha(home/'blender'/'CitrineRoot41.npy')=='92545a06e5ec6c1b910dd9174cfb6934e9a5b9706a5f1a3994feb6170c49b770'
 with np.load(dest,allow_pickle=False)as z:return [z[k].astype(float)for k in ('world','lamp','penumbra')]
def read(v,x):
 j=min(len(v)-1,max(0,int(x)));u=min(1.,max(.0,x-j))
 a,b,c,d=v[max(j-1,0)],v[j],v[min(j+1,len(v)-1)],v[min(j+2,len(v)-1)]
 return b+.5*u*((c-a)+u*((2.*a-5.*b+4.*c-d)+u*(-a+3.*b-3.*c+d)))
def frame(t,q):return [read(arr,(t-7.)*240.)for arr in plates()]
def install():art.apply(art.rig.forms[22],frame)
