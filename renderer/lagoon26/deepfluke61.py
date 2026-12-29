"""From the evaluated 240 fps shot, return crop and material in the
frame of the final vertebra. The origin remains attached to the spine.
"""
import hashlib
from pathlib import Path
import numpy as np
from functools import lru_cache
from twolobes61 import bones,S
here=Path(__file__).resolve().parent
D=here/'blender/DawnFlukeA-flight.npz'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
@lru_cache(None)
def motion():
 assert sha(D)=='6fc9e12a720daa45f233021656fb20eb1a4723252bad80d2a7d302eca6fb8aad'
 pack=dict(np.load(D))
 Q=pack['V'].transpose(1,0,2,3,4)
 N=pack['N'].transpose(1,0,2,3,4)
 M=np.concatenate((Q,N),axis=3)
 M[:,:,:,:7,:]-=Q[-1,...][None,:,:,:,:]-np.stack([bones(1),bones(-1)])[None,None,:,:,:]
 return M,pack['T'][0]
def cardinal(A,x):
 i=int(x)
 u=x-i
 a,b,c,d=A[i-1:i+3]
 return b+.5*u*((c-a)+u*(2*a-5*b+4*c-d+u*(3*(b-c)+d-a)))
def patch(f,i,variant):
 A,t=motion()
 x=max(1.,min(len(A)-2.004,(f-t)*4.))
 q=cardinal(A[:,variant,0 if i==1 else 1],x)
 n=q[7:13];n/=np.linalg.norm(n,axis=1)[:,None]
 sky=np.array([-.274,-.682,.677])
 # The lower blade has the opposite tangent basis. Both normals were
 # baked in the one frame, before the character banks into the shot.
 light=float(np.clip((np.average(n@sky,weights=[.1,.2,.3,.3,.2,.1])-.452)*2.042,.0,1.))
 return q[:7],light
