"""Two-sided topcoat. Project the exact equator of each rigid ellipsoid.
The light edge is visible only when a petal rolls past the eye."""
from flowerturn32 import *
from paper import *
import cut
import flowerturn32 as fold
state=[None]
tests=cases
def use(k):state[0]=k
build=fold.matrix
def appearance(v,m,k,opn):
 # Ortho viewing vector in the unit ball. Intersect the front and back
 # material halves with the visible hemisphere, then project their seam.
 p,d=m[:,:3],m[:,3]
 sight=np.cross(p[0],p[1]);sight/=np.linalg.norm(sight)
 nz=sight[2];rad=sqrt(max(.0,1.-nz*nz))
 if rad>.000001:
  i=np.array([.0,.0,1.])-nz*sight;i/=rad
 else:i=np.array([1.,0.,0.])
 j=np.cross(sight,i)
 x=p[:2]@i;y=p[:2]@j
 mat=sk.Matrix.MakeAll(x[0],y[0],d[0],x[1],y[1],d[1],0.,0.,1.)
 normal=p[:,2]/np.linalg.norm(p[:,2])
 illum=(normal[0]*.724+normal[1]*.69)*opn
 cool=mix(mix(U,N,.268*max(0.,illum)),WH,.216*max(0.,-illum))
 warm=mix(mix(R,0xffb91a1b,.36*max(0.,-illum)),P,.307*max(0.,illum))
 with v.at():
  v.c.concat(mat)
  back=nz>.0
  v.dot(.0,.0,1.,cool if back else warm)
  if abs(nz)>.9997:return
  # X(P) = -nz*sqrt(1-P²) at the material seam.
  path=sk.Path()
  st=-1. if back else 1.
  path.moveTo(0.,-1.)
  path.conicTo(st,-1.,st,0.,.70710678)
  path.conicTo(st,1.,.0,1.,.70710678)
  path.conicTo(-nz,1.,-nz,0.,.70710678)
  path.conicTo(-nz,-1.,0.,-1.,.70710678)
  path.close()
  v.path(path,warm if back else cool)
  if k.metal>.0 and rad>.003:
   curve=sk.Path()
   curve.moveTo(.0,1.)
   curve.conicTo(-nz,1.,-nz,0.,.70710678)
   curve.conicTo(-nz,-1.,.0,-1.,.70710678)
   v.path(curve,0xffffecb8,.076,rad*k.metal)
def design(v,f,k):
 x,y,r,rot,h,g,w,open,tension=gesture(f,k)
 m=build(f,k)
 outlines=axes(m)
 if w>.001 and k.shadow>0.:
  v.c.saveLayerAlpha(sk.Rect.MakeLTRB(x-r*1.65,y-r*1.65,x+r*1.9,y+r*1.9),round(255.*k.shadow*w))
  with v.at(w*r*.11,w*r*.156):
   for cx,cy,a,b,omega in outlines[:5]:
    with v.at(cx,cy,1.,omega):v.oval(.0,.0,a,b,N)
  v.end()
 for j in sorted(range(5),key=lambda u:m[u,2,3]):appearance(v,m[j],k,w)
 cx,cy,a,b,d=outlines[-1]
 with v.at(cx,cy,1.,d):
  if w>.0001:
   v.oval(.0,r*.026*w,a+r*.081*w,b+r*.087*w,0xff8f4211,k.shadow*w)
   v.oval(.0,.0,a+r*.046*w,b+r*.046*w,0xffffbe49,.91*w)
  v.oval(.0,.0,a,b,C)
  if w>.0001:v.oval(-.187*a,-.187*b,.332*a,.332*b,WH,w)
def stage(v,f,k,original):
 t=f/60.;spin=120.+(loom.phase(t)-bed.FOCUS)*37.
 stamp=v.flower;sun=arc.seed
 def leave(x,y,r,*args,**kw):
  if abs(x-443.)<.01 and abs(y)<.01 and len(args)>2 and abs(args[2]-spin)<.002:return
  return stamp(x,y,r,*args,**kw)
 v.flower=leave
 arc.seed=lambda *args,**kw:None
 try:original(v)
 finally:
  arc.seed=sun;v.flower=stamp
 design(v,f,k)
def begin(k):
 use(k)
 original=cut.draw
 def draw(v):
  K=state[0]
  f=v.t*60
  if K and K.begin<f<K.end:return stage(v,f,K,original)
  return original(v)
 cut.draw=draw
def install():begin(tests[2])
