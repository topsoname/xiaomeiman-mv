"""Evaluate the motion of a real pair of cardstock edges from the
production rig. The images still play inside their own flat circles.
No information from a following exposure is smeared across the page."""
import numpy as np,hashlib,json
from functools import lru_cache
from pathlib import Path
import washline31 as rig, rill31 as curl
from paper import *
from relay import tint
root=Path(__file__).resolve().parent
home=root/'blender'
name='Stowaway01'
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
@lru_cache(None)
def data():
 q=json.loads((home/(name+'-proof.json')).read_text('utf8'))
 assert q['motion']=='93bfb73291d7d7b4b6e0604488fd8e28a5323458745d930a49d84b010fc390f3'
 assert q['rig']=='f861f7c284d16c8b9179208aedaa8b310eff5450c1939c9e886ff0f2d113f734'
 assert q['mode']==13
 motion=home/(name+'-decks.npz')
 assert q['motion']==sha(motion)
 with np.load(motion)as src:part=src['film'].astype(np.float64)
 assert part.shape==(329,2,164,3)and np.isfinite(part).all()
 assert np.max(abs(np.linalg.norm(part[:,:,82:]-part[:,:,:82],axis=3)-5.84))<.00024
 return q['first'],part
def read(t,j):
 start,p=data()
 f=(t*60-start)*4.
 i=max(1,min(int(f),len(p)-3))
 u=max(0.,min(1.,f-i))
 a,b,c,d=p[i-1:i+3,j]
 return b+.5*u*((c-a)+u*((2.*a-5.*b+4.*c-d)+u*(-a+3.*b-3.*c+d)))
def meshed(j,r,t):
 if not(191.780<t<193.111):return None
 a=rig.force(t,j,r)
 if a<1.e-6:return
 tab=read(t,j)
 xy,axis,s=curl.data(j,r)
 f,b=np.split(tab,2)
 actual=.5*(f+b)
 n=b-f
 n/=np.linalg.norm(n,axis=1,keepdims=True)
 travel=(actual[:,:2]-xy)@axis
 offset=actual[:,2]
 sin=n[:,:2]@axis;cos=n[:,2]
 # The uncut, planar surfaces are exact. The floating point
 # tolerance of the 3D scene never propagates into the flat ink.
 plane=s<1.e-6
 travel[plane]=0.;offset[plane]=0.;sin[plane]=0.;cos[plane]=1.
 return xy,axis,a,np.column_stack((travel,offset,sin,cos))
def ink(v,t,j,o,r,shape,f,b):
 # Ray through the lifted corner back to the original exposure plate.
 # The projected width at the ends remains continuous with the still paper.
 xy=shape[0];p,z,k=curl.altitude(shape)
 depth=-2.92
 source=np.c_[p,z]-2.92*k
 eye=-o.faces.T@o.O
 ray=source-eye
 face=(eye+ray*((depth-eye[2])/ray[:,2:]))[:,:2]
 with o.plane(v,depth):
  v.poly(face.tolist(),C,0.,1.,True)
 curl.skin(v,o,shape,r,t,j,f,b)
 with o.plane(v,depth):v.poly(face.tolist(),N,4.8,1.,True)
def cut(v,t,j,o,r,shape,f,b):
 v.poly(b.tolist(),N,2.37,1.,True)
 v.poly(b.tolist(),N,0.,1.,True)
 ink(v,t,j,o,r,shape,f,b)
def draw(prior,o,v,t,j,stamp=True):
 r=rig.options[13]
 a=rig.force(t,j,r)
 if a<=.00004:return prior(o,v,t,j,stamp)
 if a<.038:
  # Resolve the small difference between Skia's native rectangle and
  # its path renderer while their outer edges are within one pixel.
  tweight=round(S(a,0.,.038)*255.)
  if tweight==0:return prior(o,v,t,j,stamp)
  z=v.c.getSaveCount()
  try:
   v.c.saveLayer(None,None)
   v.c.saveLayerAlpha(None,255-tweight)
   prior(o,v,t,j,stamp)
   v.end()
   blend=sk.Paint(BlendMode=sk.BlendMode.kPlus)
   blend.setAlpha(tweight)
   v.c.saveLayer(None,blend)
   curl.render(prior,v,t,j,o,stamp,r,meshed,cut)
   v.end()
  finally:v.c.restoreToCount(z)
  return
 curl.render(prior,v,t,j,o,stamp,r,meshed,cut)
def install():
 c=curl.g.Window
 prior=c.frame
 if hasattr(prior,'_leaflight31'):return
 def action(o,v,t,j,stamp=True):
  return draw(prior,o,v,t,j,stamp)
 action._leaflight31=prior
 c.frame=action
