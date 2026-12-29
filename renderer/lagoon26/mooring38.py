"""An inlet under the old landing. Hinged to the existing Seat projection,
so that the leg, skirt, bent tail and shifting hands keep their occlusion."""
from paper import *
import wharf,jetty,floatlight
from dataclasses import dataclass,replace
from functools import lru_cache
from pathlib import Path
from relay import pool,tint
import hashlib
@dataclass(frozen=True)
class Paint:
 timber:float=.8
 polish:float=.68
 wave:float=.79
 gold:float=.88
 pen:float=.63
 metal:float=.76
 blue:float=.82
 tide:float=.0
 dry:float=.0
 def set(self,**kw):return replace(self,**kw)
spray=Paint()
key='ReefGlass38'
signature='40be9ff6b7948f24227922007537c96e15a968612547b018552617824bb240c9'
@lru_cache(5)
def store(name):
 p=Path(__file__).parent/'blender'/(name+'-indirect.npz')
 if name=='ReefGlass38':assert hashlib.sha256(p.read_bytes()).hexdigest()==signature
 with np.load(p)as z:return z['record'],z['field']
def sample(t,name=None):
 cam,light=store(name or key)
 x=min(float((len(cam)-1)),max(.0,(t*60.-cam[0,0])*4.))
 def get(A,q):
  j=max(0,min(len(A)-2,int(q)))
  return A[j]+(A[j+1]-A[j])*float(q-j)
 return get(cam,x),get(light,x*.5)
def gradient(v,coords,P,Q,colors,stops=None,a=1.):
 if a<=.0001:return
 p=polygon(coords);p.close()
 q=sk.Paint(AntiAlias=True)
 q.setShader(sk.GradientShader.MakeLinear([P,Q],colors,stops))
 q.setAlphaf(sat(a))
 v.c.drawPath(p,q)
def is_night(v):
 return 9767.7<v.t*60.<9972.3
class Wood:
 def __init__(self,s,v,lo,hi,d):
  self.s=s;self.v=v
  self.here=v.t*60.
  self.d=d
  self.p=s.uv
  self.lo=lo;self.hi=hi
  self.tide=S(self.here,9767.85,9779.67)*(1.-S(self.here,9964.2,9971.92))
  r,self.light=sample(v.t)
  self.r=r
  self.starglow=S(self.here,9873.,9898.)*(1.-S(self.here,9931.,9947.41))
  self.amber=self.starglow*S(-float(r[7]),.006,.152)*d.gold
  self.rake=sat((.059-float(r[4]))/.072+.446)
  self.rim=self.rake*self.tide*d.polish
 def hue(self,a,b,span):
  return mix(a,b,span*self.tide)
 def pillar(self,x,z):
  s=self.s;v=self.v;p=self.p;d=self.d
  top,end=1004.,1715.;a=self.tide
  back=0xff2e467a;night=0xff18264d
  far=z<0
  near=back if far else U
  s.block(v,x,x+81.,top,end-top,z,z-92.,near,back,night)
  lip=x>s.camera[0]
  r=0 if far else 1
  factor=.57 if far else 1.
  face=[p(x,top,z),p(x+81.,top,z),p(x+81.,end,z),p(x,end,z)]
  pts=[p(x,top,z-92.),p(x,top,z),p(x,end,z),p(x,end,z-92.)]
  y=1106.
  # Underside in shade at the join. The wood on the wet edge is a little bluer.
  low=0xff1d3265 if far else 0xff304c93
  high=0xff263e73 if far else 0xff4268ae
  gradient(v,face,p(x,1097.,z),p(x,1714.,z),[0xff101e47,low,high,low,0xff1c3162],
   [.0,.11,.31,.659,1.],a*d.timber)
  with v.at():
   v.clipshape(polygon(face))
   # Longitudinal planing, a broken thin line and the two eased corners.
   pts2=lambda k:p(x+k,y,z)
   v.line(*pts2(5.),*p(x+5.,1672.,z),0xff6d97e2,5.8,a*d.pen*.67*factor)
   v.line(*pts2(76.),*p(x+76.,1672.,z),0xff0a1e52,8.13,a*d.timber*.421)
   for i,(u,l,b)in enumerate(((21.,1125.,1286.),(53.,1205.,1544.),(25.,1387.,1492.),(39.,1556.,1611.))):
    v.line(*p(x+u,l,z),*p(x+u+.2,b,z),0xff1d3063 if i%2 else 0xff8ea0db,2.18,a*d.pen*.469)
  if not lip or x>0.:return
  # The face angled toward the water sees the moving lunar strip.
  glow=self.amber*a
  band=self.light[r]
  values=np.interp(np.linspace(0.,88.,35),np.arange(89),band)
  side=[mix(0xff172856,0xff749de0,(.067+.793*w)*d.wave*factor)for w in values]
  gradient(v,pts,p(x,y,z-25.),p(x,1702.,z-25.),side,None,a)
  with v.at():
   v.clipshape(polygon(pts))
   p0=p(x,1340.,z-44.)
   pool(v,*p0,62.,470.,0xffffbea9,.263*glow)
   v.line(*p(x,y,z-88.),*p(x,1715.,z-88.),0xffa9d7ff,2.72,self.rim*.535)
  # The round-over of the front arris spreads the return over a narrow ribbon.
  rim=[p(x,y,z),p(x+6.2,y,z),p(x+6.2,1702.,z),p(x,1702.,z)]
  light=[mix(0xff3159a1,0xffb2dbff,(.119+.85*w)*factor*d.wave) for w in values]
  gradient(v,rim,rim[0],rim[3],light,a=a*.829)
 def tie(self,x):
  s=self.s;v=self.v;p=self.p;a=self.tide;d=self.d
  # Cross beam on top of the post and a tiny pearl edge where they meet.
  x0=x-22.;x1=x+102.
  s.block(v,x0,x1,991.,115.,115.,-227.,U,U,0xff18264d)
  left=p(x0,991.,115.);end=p(x0,1106.,115.)
  pts=[left,p(x1,991.,115.),p(x1,1106.,115.),end]
  gradient(v,pts,left,end,[0xff203767,0xff2e4a89,0xff4268bb,0xff253c7a],[.0,.456,.93,1.],a*d.timber)
  with v.at():
   v.clipshape(polygon(pts))
   pool(v,*p(x0+31.,1037.,115.),89.,117.,0xff6495e8,.291*a*d.polish)
   v.line(*p(x0,998.,115.),*p(x1,998.,115.),0xff112553,15.9,.58*a*d.timber)
   v.line(*p(x1,994.,115.),*p(x1,1110.,115.),0xff132950,4.7,.631*a*d.timber)
   v.line(*p(x0+1.,998.,115.),*p(x0+1.,1105.,115.),0xff73a1e8,4.24,.441*a*d.polish)
  v.line(*p(x0,1099.,115.),*p(x1,1099.,115.),0xff6392dc,2.45,a*d.pen*.422)
  if x0>s.camera[0]:
   side=[p(x0,991.,-227.),left,end,p(x0,1106.,-227.)]
   gradient(v,side,left,end,[0xff0c1e48,0xff182957,0xff28569a],[0.,.61,1.],a*d.timber)
   v.line(*p(x0,1103.,-227.),*p(x0,1103.,115.),0xff5e8ac9,2.8,a*d.polish*.55)
   with v.at():
    v.clipshape(polygon(side))
    pool(v,*p(x0,1052.,-164.),142.,130.,0xffffbd8a,self.amber*a*.368)
 def stringer(self):
  p=self.p;v=self.v;d=self.d
  x=self.lo+57.;x2=self.hi-57.;a=self.tide
  self.s.block(v,x,x2,990,64,84,1,U,U,0xff18264d)
  pts=[p(x,990.,84.),p(x2,990.,84.),p(x2,1054.,84.),p(x,1054.,84.)]
  gradient(v,pts,p(x,1000.,84.),pts[3],[0xff192f63,0xff35539b,0xff28417b],[.0,.633,1.],a*d.timber)
  with v.at():
   v.clipshape(polygon(pts))
   v.line(*p(x,1007.,84.),*p(x2,1007.,84.),0xff0e2354,6.8,.57*a*d.timber)
   v.line(*p(x,1047.,84.),*p(x2,1047.,84.),0xff5b85d3,2.93,a*.69*d.polish)
 def planks(self):
  d=self.d;p=self.p;v=self.v;a=self.tide
  x=self.lo;b=self.hi
  self.s.block(v,x,b,955.,44.,136.,-239.,U,J,0xff18264d)
  left=p(x,955.,136.)
  last=p(x,999.,136.)
  gradient(v,[left,p(b,955.,136.),p(b,999.,136.),last],left,last,
      [0xff6492d7,0xff4268b7,0xff2c4987],[.0,.19,1.],a*d.blue)
  if x>self.s.camera[0]:
   area=[left,p(x,955.,-239.),p(x,999.,-239.),last]
   gradient(v,area,area[1],last,[0xff36558c,0xff172a57,0xff142651],[.0,.53,1.],a*d.blue)
   with v.at():
    v.clipshape(polygon(area))
    pool(v,*p(x,957.,-207.),166.,76.,0xffffae71,self.amber*a*.632)
    for z in (-121.,-13.,94.):
     v.line(*p(x,955.,z),*p(x,999.,z),0xff122553,2.69,.88*d.pen*a)
    v.line(*p(x,957.,136.),*p(x,998.,136.),0xff84b1ed,4.8,.78*d.pen*a)
  for z in (-121.,-13.,94.):
   v.line(*p(x,955.,z),*p(b,955.,z),0xff2e467a,3.2)
  v.line(*left,*p(b,955.,136.),C,3.8)
  floatlight.wood(self.s,v,x,b)
  with v.at():
   top=[p(x,955.,-239.),p(b,955.,-239.),p(b,955.,136.),p(x,955.,136.)]
   v.clipshape(polygon(top))
   # A local glint on the end grain only while the star is still above the lip.
   wet=self.amber*a*S(-self.r[8],-.062,.18)
   if wet>0.:
    pool(v,*p(x+51.,955.,-131.),196.,45.,0xfffabc74,.526*wet)
   hx,hy=p(x+73.,955.,76.)
   center=float(self.r[10])
   strength=exp(-((x-center)/401.)**2)*self.rim
   pool(v,hx,hy,216.,69.,0xffd3e8ff,.66*strength)
  v.line(*p(x,998.,136.),*p(b,998.,136.),0xff182b55,2.51,a*.536*d.pen)
 def studs(self):
  v=self.v;p=self.p;d=self.d;a=self.tide
  for row in (self.lo+143.,self.hi-163.):
   for j in (-1.,1.):
    # The domed head sits on the front tie, 2 units proud.
    x,y=p(row+j*23.,1027.,117.)
    v.dot(x+1.21,y+1.68,9.3,0xff132952,a*d.metal*.863)
    v.dot(x,y,7.,mix(L,0xff6093cc,.859*a))
    v.dot(x,y,6.81,0xff4773b5,a*d.metal)
    v.arc(x,y,5.93,213.,82.,0xffb4d9ff,1.85,a*d.metal)
    # A glancing copper stroke. The local relief of the first head
    # catches the moving source a shade before it vanishes below the eave.
    angle=atan2(self.r[8],self.r[7])*180./pi
    amount=self.amber*a*d.metal*(1. if j<0. else .14)
    if amount>.001:
     x1=x+6.*cos(radians(angle))
     y1=y+6.*sin(radians(angle))
     pool(v,x1,y1,14.,14.,0xfffccc98,.389*amount)
     v.arc(x,y,6.,angle-42.,82.,0xffffe598,2.8,amount)
     v.dot(x1,y1,2.4,0xfffffbdd,.841*amount)
 def apply(self):
  for x in (self.lo+103.,self.hi-203.):
   self.pillar(x,-125.)
   self.pillar(x,88.)
  self.stringer()
  for x in (self.lo+103.,self.hi-203.):self.tie(x)
  self.planks()
  self.studs()
def install():
 if getattr(wharf.Seat,'_hawser',False):return
 old=wharf.Seat.bench
 def apply(s,v,lo=-558,hi=1428):
  if not s.night or not is_night(v) or not spray:return old(s,v,lo,hi)
  dock=Wood(s,v,lo,hi,spray)
  dock.apply()
 wharf.Seat.bench=apply
 wharf.Seat._hawser=True
