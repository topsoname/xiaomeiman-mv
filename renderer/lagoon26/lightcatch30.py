"""Local, sub-frame camera conics from the five-hinge Blender miniature.
Use the world transform and the moon vector from the same exposure."""
from pathlib import Path
from functools import lru_cache
import hashlib,json,numpy as np,math
import touchspring30 as s
import floret30 as f
import offering
HOME=Path(__file__).parent
RIG='PetalFlight01'
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
@lru_cache(None)
def read():
 d=HOME/'blender'
 path=d/(RIG+'-motion.json')
 assert digest(path)=='a089667f68c669dfded529d17f54576b82b001718ec75d5f131f72621bb3e118'
 data=json.loads(path.read_text('utf-8'))
 assert data['id'] == 7
 assert data['source'] == digest(d / (RIG + '-keys.json'))
 cols=data['records'];mats=np.asarray([x['m']for x in cols])
 lights=np.asarray([x['light']for x in cols])
 assert mats.shape==(577,6,4,4)and lights.shape==(577,3)
 assert np.allclose(np.asarray([x['u']for x in cols]),np.arange(577)/240.)
 return mats,lights
def sample(col,t):
 x=max(0.,min(t*240.,576.));i=int(x)
 a=col[max(0,i-1)];b=col[i];c=col[min(576,i+1)];d=col[min(576,i+2)]
 f0=x-i
 return b+.5*f0*((c-a)+f0*((2.*a-5.*b+4.*c-d)+f0*(-a+3.*b-3.*c+d)))
@lru_cache(512)
def shape(u,h):
 a=sample(read()[0],u)
 # Hand the outgoing print the exact, flat geometry of the old path.
 if u<.102 or u>2.321:
  w=f.ramp(u,.039,.102)*(1.-f.ramp(u,2.321,2.391))
  b=f.matrices(u,h,offering.SINK(u),f.tests[0])
  a=w*a+(1.-w)*b
 return a
def light(u,x,y):
 l=sample(read()[1],u)
 return l/np.linalg.norm(l)
def install():
 s.light=light
 s.plan(f.tests[7],shape)
