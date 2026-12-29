"""Five rotating enamel petals and a button. Continuously read the
Blender conic frames; resolve the print using surface depth and local
hemisphere colour in the two-dimensional MV camera."""
from pathlib import Path
from functools import lru_cache
import hashlib,numpy as np,json
import souvenir32 as staging
import pearlpetals32 as surface
from flowerturn32 import placement,gesture
root=Path(__file__).parent
name='EnamelTurn01'
def sig(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
@lru_cache(1)
def record():
 stem=lambda s:root/'blender'/(name+s)
 note=json.loads(stem('-book.json').read_text('utf8'))
 meta=json.loads(stem('-feed.json').read_text('utf8'))
 assert note['guide']==sig(stem('-feed.json'))=='a2a70e93aa28e7fb9d953fca21edfeb7ec10229d5475fcd214443257956f1a94'
 assert note['rig']==sig(stem('-rig.npz'))=='95adcca264dcc41122ced2d94bf565e64ed3019bc7cf8c7a3588af07d601676c'
 assert note['first']==6570 and note['last']==6619 and note['frequency']==4
 assert note['style']==5 and note['placement']<.0001 and note['camera']<.0001
 with np.load(stem('-rig.npz'))as src:mat=src['film'].astype(np.float64)
 assert mat.shape==(197,6,3,4)
 return mat
def body(f,k):
 assert k is staging.tests[5]
 loc=4.*(f-6570.)
 i=int(loc)
 assert 1<=i<=194,(i,f)
 a,b,c,d=record()[i-1:i+3];u=loc-i
 return b+.5*u*((c-a)+u*((2.*a-5.*b+4.*c-d)+u*(3.*(b-c)+d-a)))
def install():
 surface.build=body
 staging.install()
