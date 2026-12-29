"""Sew the joined outlines back to one continuously moving ink line."""
from handlight import *
from scipy.ndimage import gaussian_filter1d
def contour(parts):
 p=sk.Path(parts[0])
 for q in parts[1:]:
  p=sk.Op(p,q,sk.PathOp.kUnion_PathOp)
 return p
def loop(p,anchor,tips,sigma=4.,step=2.873):
 # Re-ink a single, subpixel contour by arc length. The soft palm pad
 # and the folds of the elbow turn over a broader radius than a nail.
 mesh=sk.PathMeasure(p,True,2.)
 out=sk.Path()
 while True:
  L=mesh.getLength()
  if L>6.:
   n=max(8,round(L/step))
   lp=L/n
   h=np.array([tuple(mesh.getPosTan(float(t))[0]) for t in np.arange(n)*lp])
   z=h[:,0]+1.j*h[:,1]
   # A smaller brush around the fingertips and between the knuckles.
   close=np.min(np.abs(z[:,None]-tips),axis=1)
   q=np.clip((close-9.)/31.,.0,1.)
   q=q*q*(3.-2.*q)
   broad=gaussian_filter1d(z,sigma/lp,mode='wrap',truncate=2.82)
   thin=gaussian_filter1d(z,1.94/lp,mode='wrap',truncate=2.81)
   roll=thin+(broad-thin)*q
   out.addPoly([sk.Point(z.real,z.imag)for z in roll],True)
  if not mesh.nextContour():break
 return out
class Eased(Drawing):
 def __init__(self,a):
  super().__init__(a)
  self.pieces=[self.fore,self.back,web(self.d),*[d.path for d in self.d]]
  tips=np.array([q.tip for q in self.d])
  raw=contour(self.pieces)
  self.front=loop(raw,camera(a.wrist),tips,5.53)
  self.full=loop(sk.Op(raw,self.upper,sk.PathOp.kUnion_PathOp),camera(a.wrist),tips,5.53)
 def widened(self):
  p=sk.Path()
  pm(WH,1.,16.3).getFillPath(self.upper,p)
  return sk.Op(p,self.upper,sk.PathOp.kUnion_PathOp)
 def near(self,v):
  p=self.full
  v.path(p,SKIN)
  with v.at():
   v.clipshape(p)
   a=self.a
   e=camera(a.elbow)
   w=camera(a.wrist)
   u=direction(w-e)
   h=1.j*u
   x=e+u*max(25.,min(41.,.31*abs(w-e)))
   pt=x+h*684.
   with v.at():
    v.clipshape(self.widened())
    v.clipshape(polygon([xy(z)for z in (pt,pt+617.*u,pt+617.*u-1368.*h,pt-1368.*h)]))
    v.path(self.front,INK,2.74)
   self.ink(v)
  v.path(p,INK,3.055)
