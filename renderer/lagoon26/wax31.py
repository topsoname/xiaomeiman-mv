"""Read the centres and conic bases from the approved Blender pass.
No raster animation. Each silhouette is re-inked at its intended time."""
from pathlib import Path
from functools import lru_cache
import keepsake31 as act
import rosedrift31 as rig
import json,hashlib,numpy as np
d=Path(__file__).parent
stem=d/'blender'
label='FlowerNote01'
sha=lambda q:hashlib.sha256(Path(q).read_bytes()).hexdigest()
@lru_cache(1)
def bank():
 q=json.loads((stem/(label+'-book.json')).read_text('utf8'))
 feed=stem/(label+'-feed.json')
 assert sha(feed)==q['guide']=='25f1de8296f4b78ad4771bf2a2813bbdf1c7893be4c4635c289fe3a593915141'
 cfg=json.loads(feed.read_text('utf8'))
 assert q['style']==cfg['index']==18
 p=stem/(label+'-rig.npz')
 assert sha(p)==q['rig']=='85ed131211b1b247e56e3be323eecb6394332ec705741d705054745f5a8d21db'
 with np.load(p)as z:data=z['film'].astype(np.float64)
 assert data.shape==(177,6,3,4)and q['camera']<.0006 and q['placement']<.00026
 return data
def fitted(f,k):
 assert k is rig.cases[18]
 value=(f-11808.)*4.
 i=int(value)
 assert 1<=i<175
 a,b,c,e=bank()[i-1:i+3]
 u=value-i
 return b+.5*u*((c-a)+u*((2.*a-5.*b+4.*c-e)+u*(3.*(b-c)+e-a)))
def install():
 act.model=fitted
 act.current[:]=[18]
 act.install()
