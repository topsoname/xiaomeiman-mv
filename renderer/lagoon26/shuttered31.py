"""Night Sash. Projection from the camera and twenty-two machined parts
of the Blender rig, illuminated in ink at the time of each exposure."""
from paper import *
from pathlib import Path
import hashlib,json
import rooflight as roof,moonshade31 as varnish,rebate31 as joiner
root=Path(__file__).resolve().parent
home=root/'blender'
name='NightSash01'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
style=11
@lru_cache(1)
def data():
 f=home/(name+'-spec.json')
 d=json.loads(f.read_text('utf8'))
 assert d['model']=='ac54e5e8edbc81bb1432cdb23710fdbb612510a2ba0b16f58ed4d54f4716e6bf'
 assert d['input']==sha(home/(name+'-poses.json'))
 assert d['mode']==style and d['camera']<.003 and d['closed_form']<.003
 motion=home/(name+'-shutters.npz')
 assert d['motion']==sha(motion)=='5b653516079f476b9a973abd005068a93016ef074253b6c47725417ac3d9bac3'
 with np.load(motion)as src:grid=src['film'].astype(float)
 assert grid.shape==(849,2,738,2) and np.isfinite(grid).all()
 return d['first'],grid
@lru_cache(7)
def read(t,side):
 at,x=data()
 f=(t*60.-at)*4.
 i=int(f)
 assert 1<=i<=len(x)-3,t
 a,b,c,d=x[i-1:i+3,int(side==1)]
 u=f-i
 z=b+.5*u*((c-a)+u*((2.*a-5.*b+4.*c-d)+u*(-a+3.*b-3.*c+d)))
 return z[:234].reshape(9,26,2),z[234:258].reshape(6,4,2),z[258:].reshape(2,10,24,2)
def pulls(door,side,theta,k,s):
 return read(door.t,side)[2][int(s==1)]
def install():
 old=roof.Lens.face
 if getattr(old,'_sash31',False):return
 k=joiner.rows[style]
 prev=roof.Lens.door
 def face(self,v,side,theta,front,i):
  old(self,v,side,theta,front,i)
  if i!=3 or self.t<132.991 or self.t>136.449:return
  varnish.louvres(self,v,side,theta,front,k,read(self.t,side)[:2])
 face._sash31=True
 roof.Lens.face=face
 def outside(self,v,side,i):
  prev(self,v,side,i)
  if i==3 and 132.991<=self.t<136.449:
   varnish.decorate(self,v,side,radians(roof.opening(self.t,side)),k,pulls)
 roof.Lens.door=outside
