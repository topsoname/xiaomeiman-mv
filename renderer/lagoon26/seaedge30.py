"""Local, sub-frame camera conics from the five-hinge Blender miniature.
Use the world transform and the sun vector from the same exposure."""
from pathlib import Path
from functools import lru_cache
import hashlib,json,numpy as np,math
import tenderfoil30 as p
import nectar30 as f
HOME=Path(__file__).parent
RIG='SeaPetal01'
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
@lru_cache(None)
def read():
 d=HOME/'blender'
 path=d/(RIG+'-motion.json')
 assert digest(path)=='94a3e819b96ce785973f070c45b71c48e49a2de256c57bc6fe6373da1cb9fe52'
 data=json.loads(path.read_text('utf-8'))
 assert data['id'] == 8
 assert data['source'] == digest(d / (RIG + '-keys.json'))
 cols=data['records'];mats=np.asarray([x['m']for x in cols])
 lights=np.asarray([x['light']for x in cols])
 assert mats.shape==(433,6,4,4)and lights.shape==(433,3)
 assert np.allclose(np.asarray([x['u']for x in cols]),np.arange(433)/240.)
 return mats,lights
def sample(col,t):
 x=max(0.,min(t*240.,432.));i=int(x)
 a=col[max(0,i-1)];b=col[i];c=col[min(432,i+1)];d=col[min(432,i+2)]
 f0=x-i
 return b+.5*f0*((c-a)+f0*((2.*a-5.*b+4.*c-d)+f0*(-a+3.*b-3.*c+d)))
@lru_cache(512)
def frame(u,h,c):
 t=u+.12
 mats,lights=read()
 L=sample(lights,t)
 return sample(mats,t),L/np.linalg.norm(L)
def install():
 p.plan(8,frame)
