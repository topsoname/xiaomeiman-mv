"""Local, sub-frame camera conics from the five-hinge Blender miniature.
Use the world transform and the sun vector from the same exposure."""
from pathlib import Path
from functools import lru_cache
import hashlib,json,numpy as np,math
import poppy30 as p
import calyx30 as f
HOME=Path(__file__).parent
RIG='FirstPetal01'
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
@lru_cache(None)
def read():
 d=HOME/'blender'
 path=d/(RIG+'-motion.json')
 assert digest(path)=='d16e37aca1d86659e8a2cdf6d5d08b6b5109d015823d54fd5a7e44172e7689ad'
 data=json.loads(path.read_text('utf-8'))
 assert data['id'] == 6
 assert data['source'] == digest(d / (RIG + '-keys.json'))
 cols=data['records'];mats=np.asarray([x['m']for x in cols])
 lights=np.asarray([x['light']for x in cols])
 assert mats.shape==(505,6,4,4)and lights.shape==(505,3)
 assert np.allclose(np.asarray([x['u']for x in cols]),np.arange(505)/240.)
 return mats,lights
def sample(col,t):
 x=max(0.,min(t*240.,504.));i=int(x)
 a=col[max(0,i-1)];b=col[i];c=col[min(504,i+1)];d=col[min(504,i+2)]
 f0=x-i
 return b+.5*f0*((c-a)+f0*((2.*a-5.*b+4.*c-d)+f0*(-a+3.*b-3.*c+d)))
@lru_cache(512)
def frame(t):
 mats,lights=read()
 L=sample(lights,t)
 return sample(mats,t),L/np.linalg.norm(L)
def install():
 p.plan(6,6,frame)
