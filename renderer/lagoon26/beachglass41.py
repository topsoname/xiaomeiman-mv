"""Ceramic comb projected through the matching parallel cel cameras."""
import hashlib,numpy as np
from functools import lru_cache
from pathlib import Path
home=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
checks=[('CuddleComb01',98,913,'99f2c9bd1ac5d8f56b05f288a2db8d4b2a5c8d2787883303448e998889b17921'),('LocketComb01',94.4,577,'beb35f623cfb211eee525c687da107b62a39afec650b3033b10d6843f233d849')]
@lru_cache(2)
def plates(i):
 key,start,expected,digest=checks[i]
 dest=home/'blender'/(key+'-motion.npz')
 assert sha(dest)==digest
 with np.load(dest,allow_pickle=False)as z:
  assert z['world'].shape==(expected,6,4,4)
  return [z[k].astype(float)for k in ('world','lamp','penumbra')]
def read(v,x):
 j=min(len(v)-1,max(0,int(x)));u=min(1.,max(.0,x-j))
 a,b,c,d=v[max(j-1,0)],v[j],v[min(j+1,len(v)-1)],v[min(j+2,len(v)-1)]
 return b+.5*u*((c-a)+u*((2.*a-5.*b+4.*c-d)+u*(-a+3.*b-3.*c+d)))
def paw(t,q):return [read(a,(t-checks[0][1])*240.)for a in plates(0)]
def turn(t,q):return [read(a,(t-checks[1][1])*240.)for a in plates(1)]
def install():
 import velvettouch41 as press,printhalo41 as lift
 press.wire(press.snap.looks[18],paw)
 lift.wire(lift.atlas.plans[5],turn)
