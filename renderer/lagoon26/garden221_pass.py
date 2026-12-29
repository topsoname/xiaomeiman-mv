"""Shade the little relief from the Blender sockets. Each one turns on
its own stem, then leaves the centre clear for the flower lettering."""
from pathlib import Path
from functools import lru_cache
import hashlib,json,numpy as np
import bloomlight221 as glass
home=Path(__file__).resolve().parent
stage=home/'blender'/'Midsummer221'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
@lru_cache(1)
def plates():
 note=json.loads(stage.with_suffix('.book.json').read_text('ascii'))
 guide=stage.with_suffix('.guide.json');film=stage.with_suffix('.motion.npz')
 assert note['guide']==sha(guide)=='c16a9600e8733afb1a9f41600b708003e2747be2f4a257bc80e1b1645f104d4e'
 assert sha(film)==note['motion']=='668ce6608146e056776a6fff7f52c5acfe4654cbe68c2eab59473818165d5fd1'
 assert note['style']=='H'and note['max_world']<.0001
 with np.load(film,allow_pickle=False)as src:p=src['local'].astype('d')
 assert p.shape==(465,9,6,3,4)
 return p
def samples(f,i,k):
 assert k=='H'and 6480.<=f<=6593.
 n=(f-6479.)*4.;j=int(n);a=n-j
 x,y,z,w=plates()[j-1:j+3,i//2]
 return y+.5*a*((z-x)+a*((2.*x-5.*y+4.*z-w)+a*(3.*(y-z)+w-x)))
def install():
 glass.matrix=samples;glass.choice='H'
 glass.install()
