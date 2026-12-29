"""Local, sub-frame camera conics from the five-hinge Blender miniature.
Use the world transform and the moon vector from the same exposure."""
from pathlib import Path
from functools import lru_cache
import hashlib,json,numpy as np,math
import mistral30 as m
import sylph30 as hand
import gentian30 as f
HOME=Path(__file__).parent
RIG='SouthPetal01'
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
@lru_cache(None)
def read():
 d=HOME/'blender'
 path=d/(RIG+'-motion.json')
 assert digest(path)=='cd98b732caed49d16515fdf1466f8b5b8aa68a594d6a3fec50e055f96cb9c1e1'
 data=json.loads(path.read_text('utf-8'))
 assert data['id'] == 5
 assert data['source'] == digest(d / (RIG + '-keys.json'))
 cols=data['records'];mats=np.asarray([x['m']for x in cols])
 lights=np.asarray([x['light']for x in cols])
 assert mats.shape==(865,6,4,4)and lights.shape==(865,3)
 assert np.allclose(np.asarray([x['u']for x in cols]),np.arange(865)/240.)
 return mats,lights
def sample(col,t):
 x=max(0.,min(t*240.,864.));i=int(x)
 a=col[max(0,i-1)];b=col[i];c=col[min(864,i+1)];d=col[min(864,i+2)]
 f0=x-i
 return b+.5*f0*((c-a)+f0*((2.*a-5.*b+4.*c-d)+f0*(-a+3.*b-3.*c+d)))
@lru_cache(512)
def shape(t,h):
 a=sample(read()[0],t-f.start)
 # Hand both print sequences the exact old flat face at the joins.
 if t<f.start+.152 or t>f.finish-.107:
  w=f.ramp(t,f.start+.025,f.start+.152)*(1.-f.ramp(t,f.finish-.107,f.finish-.013))
  b=f.matrices(t,h,m.sink(t),f.variants[0])
  a=w*a+(1.-w)*b
 return a
def light(t,x,y):
 l=sample(read()[1],t-f.start)
 return l/np.linalg.norm(l)
def install():
 hand.test(91)
 m.test(5,shape,light)
