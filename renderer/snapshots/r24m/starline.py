"""Set out the stars directly on the animated contour in sky coordinates.
The simplifier adds a node at the point where the chord bows furthest
from the drawing, with extra protection for the ears and rolled tail."""
from polaris import *
from functools import cached_property
from nightcoat import TOP,CHIN
from pupseat import SIT,POST,FLAG,TURNBACK

def outline(path,scale,spacing=.875,close=True):
 pm=sk.PathMeasure(path,close,2.72)
 n=ceil(pm.getLength()/spacing)
 return np.array([scale(complex(*pm.getPosTan(k)[0]))for k in np.linspace(.0,pm.getLength(),n+1)])
def simplify(v,d,maxlen,mandatory=()):
 cut=set([0,len(v)-1,*mandatory])
 def split(i,j):
  if j-i<2:return
  z=v[i];w=v[j]-z
  if abs(w)<.0001:k=(i+j)//2
  else:
   q=v[i+1:j]
   diff=np.abs((q-z)-w*np.clip(((q-z)/w).real,.0,1.))
   k=i+1+diff.argmax()
   if diff.max()<=d:
    if abs(w)<=maxlen:return
    k=(i+j)//2
  cut.add(k)
  split(i,k);split(k,j)
 row=sorted(cut)
 for i,j in zip(row,row[1:]):split(i,j)
 return np.array(sorted(cut))

def distance(v,z):
 a=z[:-1];d=z[1:]-a
 w=v[:,None]-a
 e=w-np.clip((w/(d+1e-12)).real,.0,1.)*d
 return abs(e).min(axis=1)

def inscribed(points,raw):
 return {n:int(np.argmin(abs(points-z))) for n,z in raw.items()}

def perimeter(m):
 x=outline(m.edge,m.view)
 origin=np.argmin(abs(x-m.guide['rump']))
 order=np.roll(x[:-1],-origin)
 return np.r_[order,order[0]]
def landmarks(m,contour,delta):
 raw=m.guide
 stamps=['rump','base','toe','ear','tip','muzzle','tail']
 protect=inscribed(contour,{name:raw[name]for name in stamps})
 i=simplify(contour,delta,126.,list(protect.values()))
 return i

def internal(m):
 s=m.dog
 f=s.face
 p=m.foot
 tr=m.view
 eye=f.eye
 tilt=(f.plane(1216.,265.)-f.plane(1153.,286.))/66.4
 g=s.g
 # Lay a light exactly over the nearer catchlight and another over
 # the nose. The spark in the collar is precisely at its inky centre.
 bright=eye+tilt*complex(.837*(g.eye.real-4.+7.94),.834*(g.eye.imag-29.-14.29))
 nose=f.nose
 side=tr(s.body(990.,571.))
 shapes={
  'curl':[s.flag(884.,557.),s.flag(900.,601.),s.flag(923.,611.),s.flag(956.,605.),s.flag(989.,569.)],
  'leg':[s.leg(1105.,914.),s.leg(1084.,813.),s.leg(1072.,730.),s.leg(1072.,655.)],
  'shoulder':[s.hip(954.,674.),s.hip(1011.,676.),s.hip(1058.,708.),s.hip(1072.,759.)],
  'collar':[f.skull(1055.,451.),s.throat(1159.,504.),s.star+26.j],
  'bib':[s.star+26.j,s.throat(1257.,471.),f.skull(1285.,444.)],
  'tail':[s.body(851.,668.),s.body(895.,622.),s.body(949.,588.),s.body(993.,558.)]}
 v=(f.nip-f.plane(1257.,282.))/64.
 h=g.voice
 shots=[complex(-69.,-4.-5.*h),complex(-38.,5.),0j,
          complex(-9.,52.*h),complex(-51.+9.*h,9.+84.*h),complex(-74.,48.*h),
          complex(-69.,-4.-5.*h)]
 shapes['sing']=[f.nip+v*i for i in shots]
 shapes['collar']=[f.skull(1053.,454.),f.skull(1132.,480.),f.skull(1223.,477.),f.skull(1286.,432.)]
 shapes['bib']=[f.skull(1223.,477.),s.star+37.j]
 shapes['near']=[f.near(1021.,285.),f.near(1044.,225.),f.near(1081.,194.)]
 return {k:[tr(a)for a in pts]for k,pts in shapes.items()},tr(bright),tr(nose)
@dataclass(frozen=True)
class Pattern:
 model:Setup
 tol:float=5.05
 @cached_property
 def raw(self):return perimeter(self.model)
 @cached_property
 def ids(self):return landmarks(self.model,self.raw,self.tol)
 @cached_property
 def points(self):return self.raw[self.ids]
 @cached_property
 def curves(self):return internal(self.model)
 def metrics(self):
  z=self.points
  p=distance(self.raw,z)
  a=shape(*[xy(x)for x in z],())
  b=sk.Path(self.model.edge)
  b.transform(sk.Matrix.MakeAll(self.model.size*SCALE,.0,self.model.view(0j).real,.0,
     self.model.size*SCALE,self.model.view(0j).imag,.0,.0,1.))
  def area(path):
   # Raster coverage, 2x integer supersampling. Compare only the
   # external silhouette, ignoring all interior work and starlight.
   q=sk.Surface(2010,2116)
   cv=q.getCanvas();cv.clear(0);cv.scale(2.,2.);cv.drawPath(path,pm(C))
   return np.asarray(q.makeImageSnapshot())[:,:,3].astype('int16')
  u,v=area(a),area(b)
  iou=np.minimum(u,v).sum()/np.maximum(u,v).sum()
  return [round(float(x),5)for x in (self.tol,len(z)-1,np.mean(p),np.max(p),np.quantile(p,.95),iou,
        min(abs(np.diff(z))),max(abs(np.diff(z))),sum(abs(np.diff(z))<18.))]
