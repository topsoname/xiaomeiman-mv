"""A measured pull away from the last gesture.
Each foreground point is reprojected on the travelling lens.
The sky plate takes its horizon and projected sun from the infinity gate.
The inverse neutral drawing and all attachment locations keep their
3570 reference distance. Never zoom an assembled frame.
"""
from paper import *
from dataclasses import dataclass,replace
from copy import copy
from contextlib import contextmanager
from pathlib import Path
import hashlib
import homebay as bay,embrace
import handlight,suncurve,kindwind,nautical,palmrim,endface,longing
import cress29,whitesail,pinfall,clasp6_cut,finish6_stroke
styles=[suncurve,kindwind,nautical,palmrim,endface,handlight,longing,cress29,whitesail,pinfall,clasp6_cut,finish6_stroke]
root=Path(__file__).resolve().parent
work=root/'blender'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
@lru_cache(1)
def read():
 f=work/'LastFerry01-lens.npz'
 assert sha(f)=='8e04d5914f9d2f3a778d3f15dfe2ec84aaad96bf8c47e074c53ff1d92109090e'
 with np.load(f,allow_pickle=False)as data:
  assert sha(work/'HomePort02-block.npz')==data['layout'].item()
  assert np.max(data['errors'])<.003
  points=np.column_stack([data['actor'],data['water'],data['zoom']])
  return int(data['stamp'][0]),points
def locate(t):
 first,r=read();mark=float(t*240.-first)
 i=min(len(r)-2,max(0,int(mark)))
 return r[i]+sat(mark-i)*(r[i+1]-r[i])
class Shore(bay.Shore):
 def __init__(self,t,p):
  super().__init__(t,p)
  if t<=205.8:return
  h,sy,r,f,zoom=locate(t)[4:]
  weight=S(t,205.8,205.91)
  h=lerp(self.h,h,weight);sy=lerp(self.sy,sy,weight);r=lerp(self.r,r,weight)
  f=lerp(self.f,f,weight);pitch=atan((h-540.)/f)
  for k,v in [('f',f),('pitch',pitch),('h',h),('hor',h),('sy',sy),('r',r),
    ('s',sin(pitch)),('c',cos(pitch)),('p',replace(p,cloud=p.cloud+21.*zoom/.061))]:
   object.__setattr__(self,k,v)
@dataclass(frozen=True)
class Rail:
 # Registration at the shoulder line, camera distance and film scale.
 x:float;y:float;s:float;z:float
 def cast(self,p):
  k=self.z/(self.z-p[...,2])
  return p[...,0]*k+1.j*(447.+(p[...,1]-447.)*k)

def dolly(g):
 x,y,s,z=locate(g.t)[:4];k=S(g.t,205.8,205.91)
 return Rail(lerp(g.pos.real,x,k),lerp(g.pos.imag,y,k),lerp(g.scale,s,k),lerp(3570.,z,k))
@contextmanager
def cast(g):
 pos=dolly(g)
 if g.t<=205.8:
  yield g;return
 keep=[m.camera for m in styles]
 fk=handlight.FOCUS
 actor=copy(g)
 actor.scale=pos.s;actor.pos=complex(pos.x,pos.y)
 try:
  for m in styles:m.camera=pos.cast
  handlight.FOCUS=pos.z
  yield actor
 finally:
  # inverse() and the neutral head stay calibrated at 3570 throughout.
  handlight.FOCUS=fk
  for m,old in zip(styles,keep):m.camera=old
def attach(name):
 basefn=getattr(embrace,name)
 def frame(v,g,*a,**kw):
  if g.t<=205.8:return basefn(v,g,*a,**kw)
  with cast(g)as real:return basefn(v,real,*a,**kw)
 setattr(embrace,name,frame)
def install():
 if getattr(embrace,'_quietlens34',False):return
 embrace._quietlens34=True
 bay.Shore=Shore
 attach('figure');attach('flower')
