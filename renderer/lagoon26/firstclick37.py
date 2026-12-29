"""Registered shutter motion. A new forearm projection aligns with the original release."""
from pathlib import Path
from functools import lru_cache
from math import floor
import hashlib,json
import snaparc37 as paw,arc37 as rig
import shutterpost as r
@lru_cache(None)
def sheet():
 p=Path(__file__).parent/'blender'/'Chime01-projected.json'
 data=p.read_bytes()
 assert hashlib.sha256(data).hexdigest()=='fc7e6de5ce1780e29b67a87168fdfb883f52d789fe01f109b1b8b5a9ca825619'
 a=json.loads(data)
 assert len(a)==285 and all(x['f']==175.+j*.25 for j,x in enumerate(a))
 return a
def lifted(m,t,d):
 if d!=rig.chosen:return paw.predict(m,t,d)
 data=sheet()
 f=4.*(60.*t-175.)
 n=floor(f);u=f-n
 a,b=data[n:n+2]
 # Optical registration is taken from the active shot, so the projector
 # remains subpixel-continuous with the untouched approach and return.
 projected=r.exp2(a['pad'],b['pad'],u)
 def base(row):
  clock=row['f']/60.
  return rig.projection(clock)(*rig.blocked(clock)[:3])
 x=base(a);y=base(b)
 projected+=m.pad-(x+(y-x)*u)
 arm=[r.exp2(aa,bb,u)for aa,bb in zip(a['arm'],b['arm'])]
 return projected,arm
def install():
 assert paw.variants['c']==rig.chosen
 paw.select('c')
 paw.actual=lifted
 paw.install()
