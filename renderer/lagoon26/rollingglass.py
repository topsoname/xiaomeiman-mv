"""The little streetcar window. Registered 3D camera positions and mounts
from Blender; the ship and the birds ride on the 2D horizon outside.
"""
from paper import *
from pathlib import Path
from math import floor
import hashlib,json
import rail,coastline as sea,shutter
from relay import tint,ray,pool
from nightquay import wall
from softstop26 import e
from moonwake import blend
import numpy as np

def transform(points,w=780.,h=371.):
 frame=sk.Matrix()
 if not frame.setPolyToPoly([sk.Point(*p) for p in [(-w,-h),(w,-h),(w,h),(-w,h)]],[sk.Point(*p) for p in points]):raise ValueError('Cannot map pane')
 return frame
class Assembly:
 def __init__(self,take,check):
  p=Path(__file__).parent/'blender'/(take+'-projected.json')
  data=p.read_bytes();signature=hashlib.sha256(data).hexdigest()
  if signature!=check:raise ValueError('Unregistered 3D source '+take)
  records=json.loads(data)
  self.first=records[0]['f']
  assert [row['f']for row in records]==list(range(self.first,self.first+len(records)))
  self.points={k:np.array([row[k]for row in records])for k in records[0]if k!='f'}
 def sample(self,t):
  w=t*60.-self.first
  i=min(max(1,floor(w)),len(self.points['register'])-3);k=w-i
  assert -.01<=k<=1.01
  def at(k,v):
   a,b,c,d=v[i-1:i+3]
   return b+.5*k*((c-a)+k*((2.*a-5.*b+4.*c-d)+k*(3.*(b-c)+d-a)))
  return {name:at(k,src)for name,src in self.points.items()}
first=Assembly('Horizons01','ddcb5967aa0f86806f2f832fda42dcd44f12782ac0464ec9f4325fe1432fc03c')
rig=first
exposure=shutter.samples
berth=sea.berth
arrive=sea.arrive_at_sea
def width(points):
 return np.mean(np.linalg.norm(points[1:3]-points[[0,3]],axis=1))
def layers(t,q,s):
 locations=rig.sample(t)
 # Lock to the two-dimensional camera after it passes the gasket.
 settle=S(t,48.877,49.266)
 if settle>0.:
  for z in ('back','rubber','frame','bead'):locations[z]=lerp(locations[z],locations['glass'],settle)
 return locations
def aperture(data,q,s):
 x,y=data['register']
 w=width(data['glass'])
 z=w/(1560.*q.z)
 ease=S(s,.017,.69)
 freedom=.764*(1.-S(s,.0,.497))
 mag=z*(1.+freedom)
 ax,ay,r=sea.sun(q)
 sx=x+(ax-960.-q.drift)*mag*ease
 sy=y+(ay-472.-q.bounce)*mag*ease
 return sx,sy,mag,x,y,w
def shell(v,pl,s):
 # Cream painted reveal, a narrow rubber gasket and a bright rolled
 # rim. The bevels move relative to one another during the push.
 with v.at():
  v.c.concat(transform(pl['frame']))
  v.sq(.0,.0,1671.,848.,N,135.)
  v.sq(.0,.0,1642.,825.,C,124.,.72)
  v.sq(.0,.0,1621.,807.,N,118.)
def aperture_path(pl,s):
 win=sk.Path()
 win.addRoundRect(xywh(.0,.0,1560.,742.),85.,85.)
 if s>.7:
  add=S(s,.71,.973)
  for j in (-1,1):
   win.addRoundRect(xywh((1670.+251.*(1.-add))*j,.0,1560.,742.),85.,85.)
 win.transform(transform(pl['glass']))
 return win
def finish(v,pl,q,s,d):
 with v.at():
  v.c.concat(transform(pl['bead']))
  v.sq(.0,.0,1595.,777.,C,102.,1.,3.)
  if s>.71:
   add=S(s,.71,.973)
   for j in (-1.,1.):
    v.sq(j*(1670.+251.*(1.-add)),.0,1595.,777.,C,102.,1.,3.)
  v.sq(.0,.0,1582.,767.,0xff6e94c8,97.,.64*d,2.63)
def strap(v,data,q,i,d):
 t=v.t
 # The straps are nearer to the lens than the view through the glass.
 # Blend their projection back as the iris glint starts to take over.
 L=sea.GRIPS[i][0]*584.
 fade=S(t,48.877,49.266)
 pts=data['pend'+str(i)]
 if fade>0.:
  a=(q.left,q.right)[i]
  uv=np.array([[-76.,-312.],[76.,-312.],[76.,312.],[-76.,312.]])
  rest=uv@np.array([[cos(a),sin(a)],[-sin(a),cos(a)]])
  rest+=(618.*(2*i-1),-453.)
  pts=lerp(pts,rest*q.z+np.array([960.+q.drift,472.+q.bounce]),fade)
 with v.at():
  v.c.concat(transform(pts,76.,312.))
  v.box(-8,-17,16,L-30,N)
  v.sq(0,L-45,25,41,N,6)
  v.dot(0,L,46,N,1,13)
  v.dot(0,L-47,4,LIGHT)
  v.line(-2.5,.0,-2.5,L-65.,0xff5173a2,2.3,.742*d)
  v.arc(.0,L,46.,189.,58.,0xff81a2c7,2.41,.628*d)
  v.arc(.0,L,46.,35.,69.,0xffe4c48c,2.3,.646*d)
  v.dot(-.87,L-48.,1.69,C,.775*d)
LIGHT=L
def straps(v,pl,q,d):
 strap(v,pl,q,0,d)
 strap(v,pl,q,1,d)

def before(v,s,start,span):
 # Hold the composition of the near car until its last letters leave.
 fade=S(s,.161,.632)
 if fade<1.:
  rail.express(v,span-.345+sea.catchup(s),span,reflected=False)
 if fade>.0:v.all(mix(0xff385073,N,S(s,.25,.68)),fade)

def glass(v,q,s,pl,d):
 x,y,z,bx,by,w=aperture(pl,q,s)
 if s<.947:shell(v,pl,s)
 with v.at():
  v.clipshape(aperture_path(pl,s))
  with v.at(x,y,z,q.cant):
   v.c.translate(-q.disc[0],-q.disc[1])
   sea.pane(v,q)
  with v.at():
   v.c.concat(transform(pl['glass']))
   v.c.translate(-960.,-472.)
   sea.varnish(v,q)
   if s<.41:
    k=1.-S(s,.0,.41)
    v.poly([(285.+731.*k,-24.),(396.+812.*k,-24.),(776.+374.*k,958.),(716.+331.*k,951.)],C,0.,.287*k)
 finish(v,pl,q,s,d)
 if s>.489:blend(v,S(s,.491,.726),straps,pl,q,d)
 v.sing('view',960,966,101,[C,C,C,C,C,F,F],'m700',1.304,how='rise',lead=.167,amplitude=.437)
def through(v,u,s,start,span):
 q=sea.ride(u)
 pl=layers(v.t,q,s)
 before(v,s,start,span)
 glass(v,q,s,pl,1.)
def carry(v,q,options=0,fold=0.):
 if not 47.118<=v.t<49.266 or options or fold:return berth(v,q,options,fold)
 v.all(N)
 glass(v,q,1.,layers(v.t,q,1.),1.-S(v.t,48.877,49.266))
def angle(t):
 if 46.341<t<47.168:
  k=S(t,46.341,46.529)*(1.-S(t,46.957,47.168))
  n,a=exposure(t)
  return max(n,9 if k>.64 else 5),lerp(a,.339,k)
 return exposure(t)
def install():
 if getattr(sea,'_horizon26',False):return
 sea._horizon26=True
 sea.arrive_at_sea=through
 sea.berth=carry
 shutter.samples=angle
